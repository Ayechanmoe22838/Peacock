#!/bin/sh
set -e

# Default PORT to 80 if not injected by Railway
export PORT="${PORT:-80}"
export BACKEND_URL="${BACKEND_URL:-${NEXT_PUBLIC_API_URL:-${NEXT_API_URL:-${NEXTAPIURL:-http://backend:8000}}}}"

# Extract backend host for Host header and SSL SNI
BACKEND_HOST=$(echo "$BACKEND_URL" | sed -e 's|^[^/]*//||' -e 's|/.*$||')
export BACKEND_HOST="${BACKEND_HOST:-backend}"

echo "=========================================================="
echo "🦚 Starting PEACOCK Frontend Nginx Service"
echo "Listening Port: ${PORT}"
echo "Proxying to Backend: ${BACKEND_URL}"
echo "Backend Host: ${BACKEND_HOST}"
echo "=========================================================="

# Substitute dynamic environment variables into Nginx configuration
envsubst '${PORT} ${BACKEND_URL} ${BACKEND_HOST}' < /etc/nginx/templates/default.conf.template > /etc/nginx/conf.d/default.conf

# Test Nginx syntax
nginx -t

# Execute Nginx in foreground
exec nginx -g "daemon off;"
