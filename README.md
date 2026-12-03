# Assignment 6: End-to-End Multi-Stage CI/CD Pipeline

## Project Overview
This capstone demonstrates an automated multi-stage DevOps pipeline using GitHub Actions, Docker, Amazon ECR, AWS CloudFormation, Amazon ECS and AWS CodeDeploy.

## Pipeline Architecture

GitHub Repository
       |
       v
Stage 1: Linting, Compilation and Unit Tests
       |
       v
Stage 2: Docker Image Build and Optional ECR Push
       |
       v
Stage 3: CloudFormation Infrastructure Validation
       |
       v
Stage 4: ECS/CodeDeploy Rolling Deployment Simulation
       |
       v
Audit Logging and Deployment Report

A separate security exercise simulates detection and remediation of a critical base-image vulnerability.

## Stage 1 - Code Quality
- Checkout source code
- Compile Python application and scripts
- Run unit tests
- Validate project configuration

## Stage 2 - Container Build
- Build a Docker image
- Tag the image with the Git commit SHA
- Push to Amazon ECR when AWS OIDC is configured
- Otherwise preserve the Docker image as a GitHub Actions artifact

## Stage 3 - Infrastructure as Code
CloudFormation template defines:
- ECS cluster and Fargate task definition
- ECS service
- Application Load Balancer
- Blue and green target groups
- CodeDeploy application and deployment group
- IAM roles

The template requires an existing VPC and at least two suitable subnets.

## Stage 4 - Deployment
The local deployment simulator progressively moves traffic through 25%, 50%, 75% and 100%.
A failed health check triggers rollback to the previous version.

## Audit Logging
The audit CSV stores:
- Git commit SHA
- Deployer
- UTC timestamp
- Build duration
- Deployment status

## Security Exercise
Run the simulated critical vulnerability detection and remediation steps. See docs/TROUBLESHOOTING.md.

## Local Execution

Run unit tests:
python -m unittest discover -s tests -v

Validate project:
python scripts/validate_project.py

Validate infrastructure structure:
python scripts/validate_infrastructure.py

Run successful deployment simulation:
python scripts/rolling_deploy.py

Test rollback at 50%:
python scripts/rolling_deploy.py --fail-at 50

Generate audit record:
python scripts/audit_logger.py

Simulate critical vulnerability:
python scripts/security_check.py --simulate-vulnerability

Run remediation exercise:
python scripts/security_check.py --remediated

## GitHub Actions
The workflow is located at .github/workflows/pipeline.yml.
It runs automatically on pushes and pull requests to main, and can also be started manually.

## Optional AWS Configuration
To enable ECR push from GitHub Actions:
1. Configure GitHub OIDC as an identity provider in AWS IAM.
2. Create an IAM role with restricted trust for this repository and the required ECR permissions.
3. Add repository variable AWS_ROLE_ARN containing the role ARN.
4. Add repository variable AWS_REGION.
5. Create the ECR repository and set ECR_REPOSITORY.
6. Push to main.

Use temporary OIDC credentials rather than long-lived AWS access keys.

## Deployment Scope
This repository includes AWS deployment configuration and local deployment simulations. No AWS resources are created by the local setup. Live AWS provisioning and deployment require a configured AWS account, IAM permissions, VPC, subnets, ECR repository and approval.
