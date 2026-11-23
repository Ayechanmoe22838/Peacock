# ==============================================================================
# PEACOCK - Smart Wedding Reception Management System
# Frontend Nginx Dockerfile (Optimized for Railway & Production)
# ==============================================================================

FROM nginx:alpine

# Install gettext (envsubst) and curl for healthcheck
RUN apk add --no-cache gettext curl

# Default environment variables
ENV PORT=80 \
    BACKEND_URL=http://backend:8000

# Copy static assets and custom branded error page
COPY static /usr/share/nginx/html/static
COPY 50x.html /usr/share/nginx/html/50x.html

# Copy Nginx template and entrypoint
COPY nginx.conf.template /etc/nginx/templates/default.conf.template
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

# Expose default port
EXPOSE 80

# Container healthcheck using Railway /healthz endpoint
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:${PORT}/healthz || exit 1

ENTRYPOINT ["/entrypoint.sh"]
