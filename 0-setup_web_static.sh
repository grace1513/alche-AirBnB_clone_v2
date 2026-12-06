#!/usr/bin/env bash
# Sets up a web server for serving AirBnB static files

set -e

# Install Nginx if it is not already installed
if ! command -v nginx >/dev/null 2>&1; then
    apt-get update
    apt-get install -y nginx
fi

# Create the required directories
mkdir -p /data/web_static/releases/test
mkdir -p /data/web_static/shared

# Create the test HTML file
cat > /data/web_static/releases/test/index.html <<'EOF'
<html>
  <head>
  </head>
  <body>
    Holberton School
  </body>
</html>
EOF

# Remove the existing current link and recreate it
rm -rf /data/web_static/current
ln -s /data/web_static/releases/test /data/web_static/current

# Give ownership of /data to ubuntu
chown -R ubuntu:ubuntu /data/

# Configure Nginx
NGINX_SITE="/etc/nginx/sites-available/default"

if [ -f "$NGINX_SITE" ] && ! grep -q "BEGIN WEB_STATIC" "$NGINX_SITE"; then
    awk '
    /^}/ && !inserted {
        print "    # BEGIN WEB_STATIC"
        print "    location /hbnb_static/ {"
        print "        alias /data/web_static/current/;"
        print "    }"
        print "    # END WEB_STATIC"
        inserted = 1
    }
    { print }
    ' "$NGINX_SITE" > "${NGINX_SITE}.tmp"

    mv "${NGINX_SITE}.tmp" "$NGINX_SITE"
fi

# Test Nginx configuration
nginx -t

# Restart Nginx
service nginx restart

