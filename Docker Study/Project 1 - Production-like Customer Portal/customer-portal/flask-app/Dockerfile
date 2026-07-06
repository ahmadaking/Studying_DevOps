# syntax=docker/dockerfile:1

# ═══════════════════════════════════════════════
# STAGE 1: Builder
# ═══════════════════════════════════════════════
FROM python:3.11-slim AS builder

ARG APP_ENV=development
WORKDIR /app

RUN --mount=type=cache,target=/var/cache/apt,sharing=locked \
    --mount=type=cache,target=/var/lib/apt,sharing=locked \
    if [ "$APP_ENV" = "production" ]; then \
        apt-get update && \
        apt-get install -y gcc libpq-dev; \
    fi

COPY requirements.txt .

# Install psycopg2/psycopg2-binary based on APP_ENV
RUN --mount=type=cache,target=/root/.cache/pip \
    if [ "$APP_ENV" = "production" ]; then \
        pip install --no-cache-dir --user psycopg2; \
    else \
        pip install --no-cache-dir --user psycopg2-binary; \
    fi

# Install remaining requirements
RUN --mount=type=cache,target=/root/.cache/pip \
    pip install --no-cache-dir --user -r requirements.txt

# ═══════════════════════════════════════════════
# STAGE 2: Runtime (Hardened)
# ═══════════════════════════════════════════════
FROM python:3.11-slim AS runtime

# 9.1: Create non-root user
RUN groupadd -r appgroup && useradd -r -g appgroup appuser

WORKDIR /app

# Copy packages from builder
COPY --from=builder /root/.local /home/appuser/.local
RUN chown -R appuser:appgroup /home/appuser/.local

# 9.2: Copy app with correct ownership
COPY --chown=appuser:appgroup app.py .

# 9.3: Set environment for non-root user
ENV PATH="/home/appuser/.local/bin:$PATH"
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 9.4: Switch to non-root user
USER appuser

EXPOSE 5000

HEALTHCHECK --interval=10s --timeout=5s --start-period=5s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')" || exit 1

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "app:app"]