# Assignment 6 - Security and Troubleshooting Runbook

## Scenario
A container image scan reports a critical vulnerability in the base image.

This project includes a training simulation. The finding is deliberately simulated; it is not a real CVE and does not scan a real registry image.

## Response procedure
1. Stop promotion of the affected image.
2. Record the image name, immutable digest, scan time, severity and finding identifier.
3. Identify an approved, maintained base image with a vendor security update.
4. Update the Dockerfile to use the approved image and pin its immutable digest.
5. Rebuild the container image.
6. Run unit tests and an actual image scanner such as Trivy or an approved enterprise scanner.
7. Review the scan report and confirm the critical finding is resolved.
8. Push the newly built image using a unique commit SHA tag.
9. Deploy to a test environment and verify the health endpoint.
10. Promote only after approval and retain the audit record.

## Local exercise
Run:
python scripts/security_check.py --simulate-vulnerability

Then run:
python scripts/security_check.py --remediated

The generated report is stored in audit/security-report.json.

## Deployment troubleshooting
- Unit tests fail: inspect the test output, fix the code, and rerun tests.
- Docker build fails: verify Dockerfile syntax and Docker availability.
- ECR push fails: verify the repository exists, AWS region is correct, and GitHub OIDC role trust and permissions are configured.
- CloudFormation validation fails: check resource names, parameters, VPC and subnet IDs, IAM permissions, and template syntax.
- ECS tasks fail health checks: inspect ECS service events, container logs, security groups and the /health endpoint.
- CodeDeploy deployment fails: inspect target group health, listener configuration, deployment group and ECS service configuration.
- Rollback: retain the last healthy version and stop traffic promotion when health checks fail.

## Audit fields
The audit CSV records commit SHA, deployer, UTC timestamp, duration and deployment status.

## Important
The vulnerability finding and rolling deployment are simulations. A real image scanner and AWS deployment are required for production verification.
