# Harbor View — AWS Cloud Migration, Network Security & High Availability

**Author:** Getenet Woldu  
**Project Type:** Hands-on AWS Cloud Infrastructure and Security Lab  
**AWS Region:** us-east-1 (Northern Virginia)  
**Implementation Date:** December 15–16, 2026

---

## 1. Project Overview

Harbor View is a hands-on AWS cloud infrastructure project designed to simulate the deployment of a secure, resilient, and scalable web application environment.

The project demonstrates cloud migration architecture, network segmentation, identity and access management, load balancing, automated infrastructure recovery, database isolation, and operational monitoring.

The environment was implemented and validated using actual AWS resources.

## 2. Project Objectives

- Design a segmented AWS Virtual Private Cloud (VPC).
- Deploy infrastructure across two Availability Zones.
- Implement security group-based access restrictions.
- Deploy Amazon RDS PostgreSQL within private subnets.
- Configure IAM roles for secure EC2 administration.
- Deploy an internet-facing Application Load Balancer.
- Implement EC2 Auto Scaling and automatic instance replacement.
- Validate application health and database network connectivity.
- Simulate a web server failure and observe automated recovery.
- Monitor infrastructure availability and performance using Amazon CloudWatch.

## 3. Architecture

```mermaid
flowchart TD
    U[Internet Users]

    subgraph AWS["AWS Region: us-east-1"]
        subgraph VPC["Harbor VPC — 10.0.0.0/16"]
            IGW[Internet Gateway]
            ALB[Application Load Balancer]
            ASG[EC2 Auto Scaling Group]

            subgraph AZ1["Availability Zone us-east-1a"]
                subgraph PUB1["Public Subnet — 10.0.0.0/20"]
                    EC1[EC2 Apache Web Server]
                end
                subgraph PRIV1["Private Subnet — 10.0.128.0/20"]
                    DB1[DB Subnet Group Member]
                end
            end

            subgraph AZ2["Availability Zone us-east-1b"]
                subgraph PUB2["Public Subnet — 10.0.16.0/20"]
                    EC2[EC2 Apache Web Server]
                end
                subgraph PRIV2["Private Subnet — 10.0.144.0/20"]
                    RDS[Amazon RDS PostgreSQL]
                end
            end

            EP[S3 Gateway VPC Endpoint]
        end

        CW[Amazon CloudWatch]
        SSM[AWS Systems Manager]
        IAM[EC2 IAM Role]
    end

    U --> IGW --> ALB
    ALB -->|HTTP 80| EC1
    ALB -->|HTTP 80| EC2
    ASG -. Manages .-> EC1
    ASG -. Manages .-> EC2
    EC1 -->|TCP 5432| RDS
    EC2 -->|Permitted TCP 5432| RDS
    IAM -.-> EC1
    IAM -.-> EC2
    SSM -.-> EC1
    SSM -.-> EC2
    ALB -. Metrics .-> CW
    ASG -. Metrics .-> CW
```

The web servers are deployed across two public subnets with restricted inbound access. The PostgreSQL database resides within a private subnet. A database subnet group spans both Availability Zones.

The database uses a Single-AZ deployment for lab cost optimization. High availability and automatic recovery were implemented and tested at the web infrastructure layer.

## 4. AWS Services Used

| AWS Service | Purpose |
|---|---|
| Amazon VPC | Network isolation and segmentation |
| Amazon EC2 | Apache web server hosting |
| Elastic Load Balancing | Application traffic distribution |
| EC2 Auto Scaling | Capacity management and automatic recovery |
| Amazon RDS | Managed PostgreSQL database |
| AWS IAM | Role-based instance permissions |
| AWS Systems Manager | Remote administration without inbound SSH |
| Amazon CloudWatch | Infrastructure monitoring |
| AWS Secrets Manager | RDS-managed master credentials |
| Amazon S3 Gateway Endpoint | Private subnet access path to Amazon S3 |
| EC2 Launch Templates | Repeatable web server provisioning |
| Amazon EBS | Encrypted EC2 storage |

## 5. Network Configuration

### Virtual Private Cloud

| Configuration | Value |
|---|---|
| VPC Name | harbor-vpc |
| IPv4 CIDR | 10.0.0.0/16 |
| Region | us-east-1 |
| Availability Zones | us-east-1a and us-east-1b |
| DNS Resolution | Enabled |
| DNS Hostnames | Enabled |

### Subnet Segmentation

| Subnet | Availability Zone | CIDR |
|---|---|---|
| Public Subnet 1 | us-east-1a | 10.0.0.0/20 |
| Public Subnet 2 | us-east-1b | 10.0.16.0/20 |
| Private Subnet 1 | us-east-1a | 10.0.128.0/20 |
| Private Subnet 2 | us-east-1b | 10.0.144.0/20 |

### Routing

- Internet Gateway associated with the public route table.
- Two public subnets configured for internet connectivity.
- Two private subnets without a direct internet route.
- S3 Gateway VPC Endpoint associated with private route tables.
- No NAT Gateway deployed to minimize lab operating costs.

## 6. Network Security

Three dedicated security groups were implemented to restrict communication between infrastructure layers.

| Security Group | Protocol | Port | Allowed Inbound Source |
|---|---|---|---|
| harbor-alb-sg | HTTP | 80 | 0.0.0.0/0 |
| harbor-web-sg | HTTP | 80 | harbor-alb-sg |
| harbor-db-sg | PostgreSQL | 5432 | harbor-web-sg |

### Security Controls Implemented

- Security group-based network access restrictions.
- No public inbound SSH access to EC2.
- Web application ingress restricted to the load balancer.
- PostgreSQL ingress restricted to the web server security group.
- Private database subnet placement.
- IAM role-based EC2 administration.
- IMDSv2 required for EC2 instance metadata access.
- Encrypted EBS storage.
- RDS-managed database credentials.

## 7. Identity and Access Management

A dedicated IAM role was used for the EC2 web servers.

| Configuration | Value |
|---|---|
| IAM Role | HarborWebServerRole |
| Trusted Service | Amazon EC2 |
| Managed Policy | AmazonSSMManagedInstanceCore |
| Administrative Access | AWS Systems Manager Session Manager |

Session Manager access was successfully validated without configuring inbound SSH or an EC2 key pair.

This demonstrates the use of role-based permissions rather than embedding long-term AWS access credentials within server configurations.

## 8. Database Deployment

Amazon RDS PostgreSQL was deployed within the private database subnet group.

| Configuration | Value |
|---|---|
| Database Identifier | harbor-postgres-db |
| Database Engine | PostgreSQL |
| Instance Class | db.t3.micro |
| DB Subnet Group | harbor-db-subnet-group |
| Deployment | Single-AZ |
| Public Accessibility | No |
| Database Port | 5432 |
| Credential Management | AWS Secrets Manager |

Database connectivity was validated from an EC2 web server using DNS resolution and a TCP connection test.

Result:

`SUCCESS: PostgreSQL port 5432 is reachable`

This validated network-level connectivity. Authenticated SQL queries and application-to-database integration were outside the completed test scope.

## 9. Automated EC2 Provisioning

### Launch Template Configuration

| Configuration | Value |
|---|---|
| Launch Template | harbor-web-template |
| Version | 1 |
| Operating System | Amazon Linux 2023 |
| Instance Type | t3.micro |
| Web Server | Apache HTTP Server |
| Storage | Encrypted gp3 EBS |
| IAM Role | HarborWebServerRole |
| Instance Metadata | IMDSv2 Required |
| Health Check Endpoint | /health |

The EC2 launch template uses a Bash user-data script to automatically configure Amazon Linux 2023 web servers.

The script performs the following operations:

- Installs the Apache HTTP server.
- Deploys the Harbor View HTML webpage.
- Displays the instance hostname for server identification.
- Creates the `/health` endpoint for ALB health checks.
- Enables and starts the Apache service.
- Supports consistent provisioning of replacement EC2 instances.

[View Bash User-Data Script](./scripts/user-data.sh)

The published script was recovered from the original AWS launch template. Documentation comments were added without changing its operational commands.


## 10. Application Load Balancer

| Configuration | Value |
|---|---|
| Load Balancer | harbor-alb |
| Type | Application Load Balancer |
| Scheme | Internet-facing |
| Listener | HTTP:80 |
| Target Group | harbor-web-tg |
| Health Check Path | /health |
| Availability Zones | 2 |

Application accessibility was validated through the load balancer DNS endpoint.

Repeated HTTP requests returned responses from both EC2 web servers, demonstrating traffic distribution across the two Availability Zones.

## 11. EC2 Auto Scaling

| Configuration | Value |
|---|---|
| Auto Scaling Group | harbor-web-asg |
| Launch Template | harbor-web-template |
| Minimum Capacity | 1 |
| Desired Capacity | 2 |
| Maximum Capacity | 2 |
| Health Checks | EC2 and ELB |
| Health Check Grace Period | 300 seconds |
| CloudWatch Group Metrics | Enabled |

The Auto Scaling Group maintained the desired instance capacity and automatically replaced an unhealthy web server during failure testing.

Demand-based dynamic scaling policies were not configured in this lab.

## 12. Troubleshooting and Problem Resolution

### Issue 01 — Auto Scaling Group Tag Validation Error

During Auto Scaling Group creation, AWS returned the following error:

`TagName field cannot have trailing space(s).`

**Root Cause**

Trailing whitespace in an Auto Scaling Group tag name caused the request to fail AWS validation.

**Resolution**

- Reviewed the Auto Scaling Group tag configuration.
- Identified trailing whitespace as the validation issue.
- Reviewed the required tag formatting.
- Retried Auto Scaling Group creation successfully.

**Outcome**

The Auto Scaling Group was successfully created and provisioned two healthy EC2 instances.

**Lesson Learned**

Input validation and consistent resource tagging are important for reliable cloud infrastructure deployment.

## 13. Failure Simulation and Automated Recovery

A controlled failure test was performed to validate the resilience of the web infrastructure.

### Failure Test Procedure

1. Confirmed that both EC2 targets were healthy.
2. Connected to one EC2 instance using Systems Manager.
3. Verified that Apache was running.
4. Confirmed that the local health endpoint returned OK.
5. Intentionally stopped the Apache service.
6. Observed the load balancer health check failure.
7. Reviewed the Auto Scaling Group activity history.
8. Verified automatic replacement of the unhealthy EC2 instance.
9. Confirmed that both registered targets returned to a healthy state.

### Failure Simulation Command

```bash
sudo systemctl stop httpd
systemctl is-active httpd
```

Expected result:

```text
inactive
```

### Recovery Results

| Validation | Observed Result |
|---|---|
| Initial healthy targets | 2 |
| Simulated web server failure | Successful |
| ELB health check failure detected | Yes |
| Unhealthy instance removed | Yes |
| Replacement EC2 instance launched | Yes |
| Manual replacement required | No |
| Final healthy targets | 2 |
| Final unhealthy targets | 0 |
| Multi-AZ web server distribution restored | Yes |

The Auto Scaling Group activity history confirmed that the original instance was removed following an ELB health check failure and that a replacement instance was launched automatically.

The test successfully demonstrated automated infrastructure self-healing. Continuous zero-downtime application availability was not established.

## 14. CloudWatch Monitoring

Amazon CloudWatch was used to monitor application health, request activity, and instance lifecycle behavior.

### Load Balancer and Target Group Metrics

- HealthyHostCount
- UnHealthyHostCount
- TargetResponseTime
- RequestCount
- RequestCountPerTarget
- HTTPCode_Target_2XX_Count
- HTTPCode_Target_4XX_Count
- TargetConnectionErrorCount

### Auto Scaling Group Metrics

- GroupMinSize
- GroupMaxSize
- GroupDesiredCapacity
- GroupInServiceInstances
- GroupPendingInstances
- GroupTerminatingInstances
- GroupStandbyInstances
- GroupTotalInstances

### Monitoring Observations

- Healthy target count temporarily decreased from two to one.
- The unhealthy target count increased during the simulated failure.
- Healthy target count returned to two after recovery.
- Temporary connection errors were observed during the failure event.
- Desired capacity remained at two instances.
- The terminating instance metric briefly increased.
- Total instance count temporarily increased to three during replacement before returning to two.

These metrics provided supporting evidence of failure detection, instance replacement, and capacity restoration.

## 15. Validation Summary

| Test | Result |
|---|---|
| VPC and subnet segmentation | PASS |
| Security group configuration | PASS |
| Private RDS deployment | PASS |
| IAM role and Session Manager access | PASS |
| Apache web server deployment | PASS |
| Local health endpoint | PASS |
| Application Load Balancer accessibility | PASS |
| Multi-AZ traffic distribution | PASS |
| PostgreSQL TCP connectivity | PASS |
| Controlled web server failure | PASS |
| Automatic instance replacement | PASS |
| Target health restoration | PASS |
| CloudWatch monitoring | PASS |

## 16. Project Evidence

The following implementation evidence was captured during the actual AWS lab. Screenshots have been organized, cropped, and redacted for public documentation.

| Category | Implementation Evidence |
|---|---|
| 01 — Networking | [View Evidence](./screenshots/01-networking/) |
| 02 — Security | [View Evidence](./screenshots/02-security/) |
| 03 — Database | [View Evidence](./screenshots/03-database/) |
| 04 — Compute | [View Evidence](./screenshots/04-compute/) |
| 05 — Load Balancing | [View Evidence](./screenshots/05-load-balancing/) |
| 06 — Auto Scaling | [View Evidence](./screenshots/06-auto-scaling/) |
| 07 — Validation | [View Evidence](./screenshots/07-validation/) |
| 08 — Failure Recovery | [View Evidence](./screenshots/08-failure-recovery/) |
| 09 — Monitoring | [View Evidence](./screenshots/09-monitoring/) |

**Total documented screenshots:** 33

[View Complete AWS Implementation Evidence](./screenshots/)


## 17. Repository Structure

```text
project-2-harbor-view/
├── README.md
├── scripts/
│   └── user-data.sh
└── screenshots/
    ├── README.md
    ├── 01-networking/
    ├── 02-security/
    ├── 03-database/
    ├── 04-compute/
    ├── 05-load-balancing/
    ├── 06-auto-scaling/
    ├── 07-validation/
    ├── 08-failure-recovery/
    └── 09-monitoring/
```

The repository contains the documented EC2 provisioning script and sanitized AWS implementation evidence.


## 18. Production Improvement Opportunities

- Deploy web servers within private application subnets.
- Implement HTTPS using AWS Certificate Manager.
- Configure an RDS Multi-AZ deployment.
- Implement demand-based Auto Scaling policies.
- Add CloudWatch alarms and SNS notifications.
- Implement AWS WAF for application protection.
- Apply more restrictive outbound security policies.
- Automate deployment using Terraform or AWS CloudFormation.
- Implement authenticated database connectivity testing.
- Establish continuous availability and performance testing.

## 19. Skills Demonstrated

- AWS Cloud Infrastructure
- Cloud Migration Architecture
- Cloud Security Engineering
- Network Segmentation
- Identity and Access Management
- Security Group Configuration
- High Availability
- Infrastructure Self-Healing
- Load Balancing
- EC2 Auto Scaling
- Linux Administration
- Bash Scripting
- Database Network Security
- Infrastructure Monitoring
- Incident Troubleshooting
- Technical Documentation
- Cost Optimization

## 20. Conclusion

The Harbor View project successfully demonstrated the deployment and validation of a segmented AWS web infrastructure with restricted network access, managed database isolation, role-based administration, load balancing, and automated instance recovery.

The controlled failure simulation and CloudWatch monitoring provided practical evidence of infrastructure resilience and operational troubleshooting.

---

**Designed, implemented, tested, and documented by Getenet Woldu.**
