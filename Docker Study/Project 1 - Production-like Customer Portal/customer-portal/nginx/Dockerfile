# syntax=docker/dockerfile:1
ARG NGINX_VERSION=1.25-alpine
FROM nginx:${NGINX_VERSION}

LABEL maintainer="DevOps Team"
LABEL version="1.0"
LABEL description="Custom Nginx reverse proxy for Customer Portal"

RUN --mount=type=cache,target=/var/cache/apk \
    apk add --no-cache curl

COPY nginx.conf /etc/nginx/nginx.conf

EXPOSE 80

HEALTHCHECK --interval=10s --timeout=5s --start-period=5s --retries=3 \
  CMD curl -f http://localhost/health || exit 1

CMD ["nginx", "-g", "daemon off;"]
