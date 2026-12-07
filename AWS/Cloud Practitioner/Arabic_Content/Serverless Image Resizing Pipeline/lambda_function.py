import PIL
import os
import io
import time
import json
import logging

from datetime import datetime, timezone
from decimal import Decimal
from urllib.parse import unquote_plus

import boto3

from PIL import Image, ImageOps



# --------------------------------------------------
# test pillow 
# --------------------------------------------------
logger = logging.getLogger()
logger.setLevel(logging.INFO)
logger.info(f"Pillow version: {PIL.__version__}")


# --------------------------------------------------
# Configuration
# --------------------------------------------------

logger = logging.getLogger()
logger.setLevel(logging.INFO)

s3 = boto3.client("s3")
dynamodb = boto3.resource("dynamodb")

SOURCE_BUCKET = os.environ["SOURCE_BUCKET"]
DESTINATION_BUCKET = os.environ["DESTINATION_BUCKET"]
DYNAMODB_TABLE = os.environ["DYNAMODB_TABLE"]

MAX_IMAGE_SIZE = int(os.environ.get("MAX_IMAGE_SIZE", 51200))

table = dynamodb.Table(DYNAMODB_TABLE)


# --------------------------------------------------
# Helper Functions
# --------------------------------------------------

def get_utc_timestamp():
    return datetime.now(timezone.utc).isoformat()


def get_size_kb(size_bytes):
    return round(size_bytes / 1024, 2)


def compress_image(image, max_size):
    """
    Compress and resize an image until its size
    is less than or equal to max_size.

    Output format: WebP
    """

    image = ImageOps.exif_transpose(image)

    has_alpha = (
        "A" in image.getbands()
        or "transparency" in image.info
    )

    if has_alpha:
        image = image.convert("RGBA")
    else:
        image = image.convert("RGB")

    original_width, original_height = image.size

    current_image = image.copy()

    while True:

        for quality in [85, 75, 65, 55, 45, 35, 25]:

            output = io.BytesIO()

            current_image.save(
                output,
                format="WEBP",
                quality=quality,
                method=6
            )

            compressed_data = output.getvalue()

            if len(compressed_data) <= max_size:

                return {
                    "data": compressed_data,
                    "width": current_image.width,
                    "height": current_image.height,
                    "size": len(compressed_data),
                    "quality": quality,
                    "original_width": original_width,
                    "original_height": original_height
                }

        # Reduce dimensions by 15% and try again.

        new_width = max(1, int(current_image.width * 0.85))
        new_height = max(1, int(current_image.height * 0.85))

        if (
            new_width == current_image.width
            and new_height == current_image.height
        ):
            raise ValueError(
                "Unable to compress image below 50 KB"
            )

        current_image = current_image.resize(
            (new_width, new_height),
            Image.Resampling.LANCZOS
        )


# --------------------------------------------------
# Lambda Handler
# --------------------------------------------------

def lambda_handler(event, context):

    results = []

    for record in event["Records"]:

        start_time = time.perf_counter()
        processing_started_at = get_utc_timestamp()

        source_bucket = record["s3"]["bucket"]["name"]

        source_key = unquote_plus(
            record["s3"]["object"]["key"]
        )

        try:

            # Only process objects from the original bucket.

            if source_bucket != SOURCE_BUCKET:
                continue

            logger.info(
                f"Processing image: s3://{source_bucket}/{source_key}"
            )

            # --------------------------------------------------
            # 1. Download Original Image
            # --------------------------------------------------

            response = s3.get_object(
                Bucket=source_bucket,
                Key=source_key
            )

            original_data = response["Body"].read()

            source_size = len(original_data)
            source_etag = response["ETag"].strip('"')
            source_content_type = response.get(
                "ContentType",
                "application/octet-stream"
            )

            with Image.open(io.BytesIO(original_data)) as image:

                source_format = image.format
                source_width, source_height = image.size

                # --------------------------------------------------
                # 2. Compress Image
                # --------------------------------------------------

                compressed = compress_image(
                    image,
                    MAX_IMAGE_SIZE
                )

            # --------------------------------------------------
            # 3. Prepare Destination Key
            # --------------------------------------------------

            filename_without_extension = os.path.splitext(
                source_key
            )[0]

            destination_key = (
                filename_without_extension + ".webp"
            )

            # --------------------------------------------------
            # 4. Upload Resized Image
            # --------------------------------------------------

            s3.put_object(
                Bucket=DESTINATION_BUCKET,
                Key=destination_key,
                Body=compressed["data"],
                ContentType="image/webp",
                Metadata={
                    "source-bucket": source_bucket,
                    "source-etag": source_etag,
                    "compression-quality": str(
                        compressed["quality"]
                    )
                }
            )

            # --------------------------------------------------
            # 5. Calculate Processing Metrics
            # --------------------------------------------------

            destination_size = compressed["size"]

            compression_ratio = (
                (source_size - destination_size) / source_size
                if source_size > 0
                else 0
            )

            processing_completed_at = get_utc_timestamp()

            duration_ms = int(
                (time.perf_counter() - start_time) * 1000
            )

            # --------------------------------------------------
            # 6. Save Metadata in DynamoDB
            # --------------------------------------------------

            source_object_id = (
                f"{source_bucket}/{source_key}"
            )

            # Stable ID for idempotency of the same S3 object version.
            event_id = response.get("VersionId") or source_etag

            item = {

                "source_object_id": source_object_id,
                "event_id": str(event_id),

                "status": "SUCCESS",

                # Original Image Metadata

                "source_bucket": source_bucket,
                "source_key": source_key,
                "source_size_bytes": source_size,
                "source_size_kb": Decimal(
                    str(get_size_kb(source_size))
                ),
                "source_width": compressed["original_width"],
                "source_height": compressed["original_height"],
                "source_format": source_format,
                "source_content_type": source_content_type,
                "source_etag": source_etag,

                # Resized Image Metadata

                "destination_bucket": DESTINATION_BUCKET,
                "destination_key": destination_key,
                "destination_size_bytes": destination_size,
                "destination_size_kb": Decimal(
                    str(get_size_kb(destination_size))
                ),
                "destination_width": compressed["width"],
                "destination_height": compressed["height"],
                "destination_format": "WEBP",

                # Processing Information

                "compression_ratio": Decimal(
                    str(round(compression_ratio, 4))
                ),
                "compression_quality": compressed["quality"],
                "max_allowed_size_bytes": MAX_IMAGE_SIZE,

                "processing_started_at": processing_started_at,
                "processing_completed_at": processing_completed_at,
                "processing_duration_ms": duration_ms,

                "lambda_request_id": context.aws_request_id

            }

            table.put_item(Item=item)

            logger.info(
                f"Successfully processed {source_key}: "
                f"{source_size} -> {destination_size} bytes"
            )

            results.append({
                "source_key": source_key,
                "destination_key": destination_key,
                "status": "SUCCESS",
                "destination_size_bytes": destination_size
            })

        except Exception as error:

            logger.exception(
                f"Failed to process {source_key}"
            )

            results.append({
                "source_key": source_key,
                "status": "FAILED",
                "error": str(error)
            })

            # Re-raise the exception so Lambda can report
            # the failed invocation to its configured retry mechanism.
            raise

    return {
        "statusCode": 200,
        "body": json.dumps(results)
    }
