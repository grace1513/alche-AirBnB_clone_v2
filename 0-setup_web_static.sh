#!/usr/bin/env bash

# Install Nginx if it is not already installed
if ! command -v nginx >/dev/null 2>&1; then
    apt-get update
    apt-get install -y nginx
fi

# Create the required directories
mkdir -p /data/web_static/releases/test
mkdir -p /data/web_static/shared

# Create a fake HTML file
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

if [ -f "$NGINX_SITE" ]; then
    if ! grep -q "BEGIN WEB_STATIC" "$NGINX_SITE"; then
        sed -i '/^}/i\
    # BEGIN WEB_STATIC\
    location /hbnb_static/ {\
        alias /data/web_static/current/;\
    }\
    # END WEB_STATIC\
' "$NGINX_SITE"
    fi
fi

# Test Nginx configuration and restart if valid
if nginx -t; then
    systemctl restart nginx || service nginx restart
fi

exit 0
