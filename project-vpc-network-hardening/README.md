
# AWS VPC Security & Network Hardening Lab

**Supporting AWS Lab | Cloud Support | Network Security | IAM Troubleshooting**

**Status:** Partially implemented in an AWS sandbox environment.

## Project Overview

This lab explores AWS network security, EC2 instance deployment, security groups, and organizational permission restrictions.

The objective was to configure a cloud networking environment while investigating AWS Service Control Policy (SCP) restrictions and adapting the implementation to the permissions available in the sandbox.

## Technologies Used

- Amazon Virtual Private Cloud (VPC)
- Amazon EC2
- Amazon Linux
- AWS Security Groups
- AWS Identity and Access Management (IAM)
- AWS Organizations Service Control Policies (SCPs)

## Implementation and Validation Results

| Objective | Result |
|---|---|
| Create a custom VPC | Denied by organizational SCP |
| Identify restricted API action | Identified ec2:CreateVpc |
| Utilize the existing default VPC | Implemented |
| Launch an EC2 instance | Successfully implemented |
| Explore security group restrictions | Partially documented |
| Validate custom subnet isolation | Not verified |
| Perform end-to-end network security testing | Future improvement |

## Troubleshooting Case Study

### Situation

During the initial network configuration, I attempted to create a custom VPC in an AWS sandbox environment.

The operation was denied by an organizational Service Control Policy.

### Investigation

- Reviewed the AWS authorization error.
- Identified the restricted ec2:CreateVpc action.
- Recognized the organizational permission restriction.
- Determined that an alternative implementation using the available default VPC was appropriate.

### Action

- Respected the organizational security restriction.
- Used the existing default VPC rather than attempting to bypass the policy.
- Successfully launched an Amazon Linux EC2 instance within the permitted environment.

### Result

The custom VPC creation remained restricted, but EC2 deployment was successfully completed using the existing network infrastructure.

This exercise demonstrated cloud troubleshooting, authorization error analysis, and adaptation to organizational security guardrails.

## EC2 Deployment

| Configuration | Details |
|---|---|
| Service | Amazon EC2 |
| Instance Type | t3.micro |
| Operating System | Amazon Linux |
| Region | us-east-1 |
| Network | Existing default VPC |
| Deployment Result | Successful instance launch |

The original instance identifier has been omitted from this README for privacy.

## Implementation Evidence

### 1. SCP Restriction

![SCP VPC Creation Denial](./scp-vpc-denial_aws.png)

*Figure 1: AWS authorization error during the attempted custom VPC creation.*

### 2. Successful EC2 Deployment

![Successful EC2 Instance Launch](./ec2-success-launch_aws.png)

*Figure 2: Successful EC2 instance launch within the permitted AWS environment.*

## Security and Operational Lessons

- Understand the purpose of organizational permission guardrails.
- Investigate authorization errors before requesting additional permissions.
- Apply least-privilege networking principles.
- Review security group rules and restrict unnecessary inbound access.
- Distinguish successful resource deployment from validated security hardening.
- Document implementation limitations and troubleshooting results.

## Skills Demonstrated

| Category | Skills |
|---|---|
| Cloud Infrastructure | EC2 deployment and VPC fundamentals |
| Networking | Subnet and security group concepts |
| IAM | SCP restrictions and authorization error analysis |
| Cloud Support | Troubleshooting and alternative implementation planning |
| Documentation | Implementation evidence and technical limitations |

## Validation Limitations

This lab verifies the SCP-related VPC creation denial and successful EC2 launch.

Custom VPC segmentation, private subnet isolation, comprehensive security group testing, and operating system hardening were not fully validated.

A more extensive VPC and high-availability implementation is documented in [Project 2 — Harbor View](../project-2-harbor-view/).

## Future Improvements

- Create a custom VPC in an authorized environment.
- Configure public and private subnets.
- Review route tables and network access controls.
- Validate permitted and denied network traffic.
- Configure VPC Flow Logs for network monitoring.
- Document resource cleanup and cost management.

## Author

**Getenet Woldu**

Cloud Support | Identity & Access Management | AWS Cloud Security

[Return to AWS Portfolio](../README.md)
