# Security

## 04 — Security group alb
Public inbound HTTP on port 80 to the ALB.

![Public inbound HTTP on port 80 to the ALB.](04-security-group-alb.webp)

## 05 — Security group web
Web-tier inbound HTTP on port 80 restricted to the ALB security group.

![Web-tier inbound HTTP on port 80 restricted to the ALB security group.](05-security-group-web.webp)

## 06 — Security group db
PostgreSQL port 5432 restricted to the web-tier security group.

![PostgreSQL port 5432 restricted to the web-tier security group.](06-security-group-db.webp)
