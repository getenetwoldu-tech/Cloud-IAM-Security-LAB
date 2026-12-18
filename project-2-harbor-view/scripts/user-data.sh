
#!/bin/bash
# Project: Harbor View AWS Cloud Infrastructure
# Author: Getenet Woldu
# Operating System: Amazon Linux 2023
# Purpose: Automated EC2 web server provisioning

set -e

# Install the Apache HTTP server
dnf install -y httpd

# Deploy the Harbor View webpage
cat > /var/www/html/index.html <<EOF
<!DOCTYPE html>
<html>
<head>
    <title>Harbor View AWS Project</title>
</head>
<body>
    <h1>Harbor View Cloud Infrastructure</h1>
    <p>AWS Cloud Engineering Portfolio Project</p>
    <p>Engineered by Getenet Woldu</p>
    <p>Server: $(hostname)</p>
</body>
</html>
EOF

# Create the Application Load Balancer health check endpoint
echo "OK" > /var/www/html/health

# Enable Apache at startup and start the service
systemctl enable --now httpd
