FROM python:3.11-alpine
ARG APP_VERSION=unknown
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
RUN echo "Version: ${APP_VERSION}" > version.txt
CMD ["python", "app.py"]