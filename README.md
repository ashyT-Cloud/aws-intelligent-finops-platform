# AWS Intelligent FinOps Platform

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)
[![Release](https://img.shields.io/github/v/release/ashyT-Cloud/aws-intelligent-finops-platform?style=for-the-badge)](https://github.com/ashyT-Cloud/aws-intelligent-finops-platform/releases)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

[![FinOps CI Pipeline](https://github.com/ashyT-Cloud/aws-intelligent-finops-platform/actions/workflows/ci.yml/badge.svg)](https://github.com/ashyT-Cloud/aws-intelligent-finops-platform/actions/workflows/ci.yml)

![AWS](https://img.shields.io/badge/AWS-Cloud-FF9900?style=for-the-badge&logo=amazonwebservices&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Terraform](https://img.shields.io/badge/Terraform-IaC-844FBA?style=for-the-badge&logo=terraform&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-CI-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)
![Serverless](https://img.shields.io/badge/Architecture-Serverless-orange?style=for-the-badge)
![Tests](https://img.shields.io/badge/Local_Tests-11_Passed-success?style=for-the-badge)

## Project Overview

The AWS Intelligent FinOps Platform is a serverless cloud cost optimization and resource governance solution designed to automatically identify inefficient AWS resource utilization, detect governance violations, estimate potential cost savings, and deliver actionable audit reports.

The platform integrates AWS Lambda, Amazon EventBridge, Amazon CloudWatch, Amazon S3, Amazon SNS, AWS Cost Explorer, Python, Boto3, Terraform, and GitHub Actions into a unified cloud financial operations workflow.

The project was implemented, deployed, and validated against a live AWS development environment rather than relying exclusively on simulated infrastructure.

The primary objective is to demonstrate practical Cloud Engineering, DevOps, Infrastructure as Code, Serverless Architecture, Cloud Governance, Observability, Automation, and FinOps capabilities.

---

## Business Problem

Organizations operating cloud infrastructure frequently encounter unnecessary operational expenditure caused by:

- Unattached EBS volumes.
- Unassociated Elastic IP addresses.
- Underutilized EC2 instances.
- Stopped instances requiring administrative review.
- Missing resource ownership and environment tags.
- Limited visibility into cloud expenditure.
- Manual and inconsistent infrastructure auditing.
- Lack of centralized optimization reports.

These issues can increase operational costs and create resource governance challenges.

This platform addresses these problems through automated resource discovery, utilization analysis, cost estimation, centralized reporting, and notification workflows.

---

## Project Objectives

- Automate AWS infrastructure auditing.
- Identify potential cloud cost-saving opportunities.
- Detect resource tagging and governance violations.
- Analyze EC2 CPU utilization using CloudWatch metrics.
- Integrate AWS Cost Explorer for expenditure visibility.
- Generate structured and actionable FinOps reports.
- Deliver automated notifications using Amazon SNS.
- Enable scheduled audits through Amazon EventBridge.
- Provision infrastructure using Terraform.
- Implement automated testing and continuous integration.
- Maintain security-conscious and cost-aware infrastructure.
- Prevent unauthorized or automatic resource deletion.

---

## Architecture

```mermaid
flowchart TD
    A[Amazon EventBridge] -->|Scheduled Invocation| B[AWS Lambda]
    M[Manual Invocation] --> B

    B --> C[Python FinOps Engine]

    C --> D[EC2 and EBS Resource Auditor]
    C --> E[CloudWatch Utilization Analyzer]
    C --> F[AWS Cost Explorer Analyzer]

    D --> G[Resource Findings]
    E --> G
    F --> H[Billing Analysis]

    G --> I[Report Generator]
    H --> I

    I --> J[Amazon S3]
    I --> K[Amazon SNS]

    K --> L[Email Notifications]

    B --> N[CloudWatch Logs and Metrics]

    O[Terraform] -. Infrastructure Provisioning .-> B
    O -. Infrastructure Provisioning .-> A
    O -. Infrastructure Provisioning .-> J
    O -. Infrastructure Provisioning .-> K

    P[GitHub Actions] --> Q[Python Tests]
    P --> R[Terraform Validation]
```

### Architecture Workflow

1. Amazon EventBridge invokes the Lambda function according to the configured schedule.
2. AWS Lambda initializes the Python-based FinOps engine.
3. Boto3 retrieves AWS resource information through service APIs.
4. The resource auditor identifies inefficient or non-compliant resources.
5. CloudWatch metrics are evaluated for running EC2 instances.
6. AWS Cost Explorer optionally retrieves service-level expenditure.
7. The report generator consolidates audit findings and billing information.
8. Structured JSON reports are uploaded to Amazon S3.
9. Amazon SNS publishes notifications when findings are detected.
10. CloudWatch records execution logs and performance metrics.
11. Terraform manages the supporting AWS infrastructure.
12. GitHub Actions provides automated application and infrastructure validation.

---

## Technology Stack

| Category | Technology |
|---|---|
| Cloud Provider | Amazon Web Services |
| Programming Language | Python 3.12 |
| AWS SDK | Boto3 |
| Infrastructure as Code | Terraform |
| Serverless Compute | AWS Lambda |
| Object Storage | Amazon S3 |
| Event Automation | Amazon EventBridge |
| Notifications | Amazon SNS |
| Monitoring | Amazon CloudWatch |
| Financial Analysis | AWS Cost Explorer |
| Identity and Security | AWS IAM |
| Testing Framework | Pytest |
| Continuous Integration | GitHub Actions |
| Version Control | Git and GitHub |
| Development Environment | Ubuntu WSL |
| Deployment Region | us-east-1 |

---

## Core Features

### 1. Unattached EBS Volume Detection

Automatically discovers EBS volumes that are not attached to EC2 instances.

The auditor evaluates:

- Volume identifier.
- Volume type.
- Storage capacity.
- Attachment status.
- Estimated monthly storage expenditure.
- Recommended optimization action.

Unattached volumes can continue generating storage charges even when they are not actively used.

The platform reports potential savings without deleting any volume.

### 2. Unassociated Elastic IP Detection

Identifies Elastic IP addresses that are not associated with active AWS resources.

The platform generates recommendations for reviewing and releasing unnecessary addresses.

Estimated savings are calculated using configured hourly pricing assumptions.

Associated public IPv4 addresses may also incur charges, but auditing their necessity is outside the current implementation.

### 3. Stopped EC2 Instance Auditing

Discovers EC2 instances in the stopped state and identifies resources requiring administrative review.

Stopped EC2 instances generally do not incur standard instance compute charges, but associated EBS volumes and other resources may continue generating costs.

The platform does not incorrectly treat the entire instance compute price as an immediate saving.

### 4. Resource Tagging Compliance

Evaluates EC2 resources against mandatory governance tags:

- Name
- Environment
- Project

Missing or empty tags generate compliance findings.

Consistent resource tagging improves ownership visibility, cost allocation, operational management, and cloud governance.

### 5. CloudWatch Utilization Analysis

Retrieves historical CPU utilization metrics for running EC2 instances.

The analyzer evaluates:

- Average CPU utilization.
- Maximum CPU utilization.
- Historical utilization patterns.
- Metric coverage.
- Potential underutilization.

Current analysis configuration:

| Parameter | Configuration |
|---|---|
| Analysis Period | 7 days |
| Metric | CPUUtilization |
| Aggregation Period | 1 hour |
| Statistics | Average and Maximum |
| Underutilization Threshold | Average CPU below 10% |
| Minimum Metric Coverage | 80% |

CPU utilization findings are recommendations for further investigation rather than automatic rightsizing decisions.

Memory, network throughput, storage performance, application requirements, and workload characteristics should also be considered before changing instance types.

### 6. AWS Cost Explorer Integration

Provides optional AWS expenditure analysis grouped by AWS service.

The implementation supports:

- Historical cost retrieval.
- Service-level cost aggregation.
- API pagination.
- Unblended cost analysis.
- Estimated billing indicators.
- Decimal-based financial calculations.

Cost Explorer integration was successfully exercised locally against the AWS development account.

Cloud-side Cost Explorer execution remains an additional validation task.

The feature is disabled by default to avoid unnecessary API charges.

### 7. Intelligent Report Generation

Consolidates infrastructure findings and financial information into structured JSON reports.

Reports include:

- Report generation timestamp.
- AWS region.
- Total findings.
- Findings grouped by severity.
- Findings grouped by resource type.
- Estimated monthly savings.
- Estimated annual savings.
- Billing analysis status.
- Resource-specific recommendations.

### 8. Centralized S3 Report Storage

Every successful cloud audit generates a timestamped JSON report stored in Amazon S3.

Storage controls include:

- Blocked public access.
- Server-side encryption.
- Unique report object keys.
- Automatic expiration after 30 days.

### 9. Automated SNS Notifications

Amazon SNS publishes an audit summary when optimization or governance findings are detected.

Notifications include:

- Total audit findings.
- Estimated monthly savings.
- Estimated annual savings.
- Audit report location.

The email subscription was confirmed during deployment.

### 10. EventBridge Scheduled Automation

Amazon EventBridge provides scheduled Lambda execution without requiring a continuously running server or local computer.

The platform supports configurable schedule expressions.

The default schedule is:

    rate(1 day)

During live automation testing, the schedule was temporarily changed to:

    rate(1 minute)

After successful validation, the daily schedule was restored and disabled to minimize unnecessary cloud expenditure.

### 11. Infrastructure as Code

All supporting project infrastructure is provisioned using Terraform.

Terraform provides:

- Repeatable infrastructure provisioning.
- Explicit resource dependencies.
- Infrastructure configuration validation.
- Resource lifecycle management.
- Drift detection.
- Controlled infrastructure destruction.

### 12. Continuous Integration

GitHub Actions provides an automated CI workflow for application and infrastructure validation.

The workflow is configured to execute on:

- Pushes to the main branch.
- Pull requests targeting the main branch.
- Manual workflow dispatch.

Pipeline checks include:

- Python environment configuration.
- Dependency installation.
- Python syntax validation.
- Automated Pytest execution.
- Terraform formatting validation.
- Terraform initialization.
- Terraform configuration validation.

Lambda packaging was also verified locally.

The CI workflow intentionally does not automatically deploy AWS infrastructure or require AWS credentials.

---

## Project Structure

```text
aws-intelligent-finops-platform/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── src/
│   ├── __init__.py
│   ├── handler.py
│   ├── resource_auditor.py
│   ├── cost_analyzer.py
│   ├── utilization_analyzer.py
│   └── report_generator.py
│
├── tests/
│   ├── test_resource_auditor.py
│   └── test_integration.py
│
├── infrastructure/
│   ├── bootstrap/
│   ├── modules/
│   └── environments/
│       └── dev/
│           ├── versions.tf
│           ├── providers.tf
│           ├── variables.tf
│           ├── main.tf
│           ├── iam.tf
│           ├── lambda.tf
│           ├── sns.tf
│           ├── eventbridge.tf
│           ├── outputs.tf
│           └── .terraform.lock.hcl
│
├── docs/
│   └── screenshots/
│
├── reports/
├── scripts/
├── build/
├── .gitignore
├── requirements.txt
└── README.md
```

Generated reports, build artifacts, local Terraform state, and virtual environments are excluded from version control.

Empty directories may not appear in the GitHub repository because Git tracks files rather than empty directories.

---

## Application Components

| Component | Responsibility |
|---|---|
| handler.py | Application orchestration and Lambda entry point |
| resource_auditor.py | EC2, EBS, Elastic IP and tagging audits |
| cost_analyzer.py | AWS Cost Explorer expenditure analysis |
| utilization_analyzer.py | CloudWatch CPU utilization analysis |
| report_generator.py | Structured report generation and savings aggregation |
| test_resource_auditor.py | Resource discovery and auditing tests |
| test_integration.py | Cost aggregation, reporting and Lambda integration tests |
| ci.yml | Automated continuous integration workflow |

---

## Terraform Infrastructure

The platform provisions 13 managed AWS infrastructure resources.

| AWS Service | Resource | Quantity |
|---|---|---:|
| Amazon S3 | Report Bucket | 1 |
| Amazon S3 | Public Access Block | 1 |
| Amazon S3 | Encryption Configuration | 1 |
| Amazon S3 | Lifecycle Configuration | 1 |
| AWS IAM | Lambda Execution Role | 1 |
| AWS IAM | Lambda Execution Policy | 1 |
| Amazon SNS | Notification Topic | 1 |
| Amazon SNS | Email Subscription | 1 |
| AWS Lambda | FinOps Function | 1 |
| Amazon CloudWatch | Lambda Log Group | 1 |
| Amazon EventBridge | Scheduled Rule | 1 |
| Amazon EventBridge | Lambda Target | 1 |
| AWS Lambda | EventBridge Invocation Permission | 1 |
| **Total** | **Managed Resources** | **13** |

Terraform also uses data sources for AWS account identity and Lambda deployment package generation.

---

## Lambda Configuration

| Parameter | Configuration |
|---|---|
| Function Name | intelligent-finops |
| Runtime | Python 3.12 |
| Handler | src.handler.lambda_handler |
| Memory | 128 MB |
| Timeout | 120 seconds |
| Reserved Concurrency | Not configured |
| Execution Role | intelligent-finops-lambda-role |
| Log Retention | 7 days |
| Report Retention | 30 days |
| Default Scheduling | Disabled |
| Default Cost Explorer Integration | Disabled |

---

## Real-World Deployment Results

The platform was deployed and tested against a live AWS development account in the us-east-1 region.

### Infrastructure Audit Results

| Metric | Observed Result |
|---|---:|
| Total Audit Findings | 8 |
| Unique Affected Resources | 6 |
| Unattached EBS Volumes | 4 |
| Total Unattached Storage | 25 GB |
| Stopped EC2 Instances | 2 |
| Tagging Compliance Findings | 2 |
| Medium Severity Findings | 4 |
| Low Severity Findings | 4 |
| Estimated Monthly Savings | $2.00 |
| Estimated Annual Savings | $24.00 |

The estimated savings were derived from 25 GB of unattached gp3 EBS storage using an assumed price of $0.08 per GB-month.

These values represent potential optimization opportunities, not realized financial savings.

No existing infrastructure resources were automatically deleted.

### Automation Results

| Metric | Observed Result |
|---|---:|
| Manual Audit Executions | 1 |
| Scheduled Audit Reports | 16 |
| Total Generated Reports | 17 |
| Automation Test Frequency | 1 minute |
| Approximate Report Size | 3.7 KiB |
| Total Report Storage | Approximately 63 KiB |
| Infrastructure Drift | Zero |

The scheduled audit reports were generated at approximately one-minute intervals on December 9, 2026.

This demonstrated autonomous cloud execution without dependence on the local development environment.

### Lambda Performance Results

| Metric | Observed Result |
|---|---:|
| Initial Execution Duration | 6976.63 ms |
| Initial Billed Duration | 7289 ms |
| Initialization Duration | 312.32 ms |
| Subsequent Observed Execution | 1821.42–2840.70 ms |
| Configured Memory | 128 MB |
| Peak Observed Memory Usage | 112 MB |
| Peak Memory Utilization | 87.5% |

Subsequent observed executions completed faster than the initial execution.

The relatively high peak memory utilization suggests that benchmarking a larger memory configuration would be useful before production adoption.

---

## Example Audit Summary

```json
{
  "total_findings": 8,
  "estimated_monthly_savings_usd": 2.0,
  "estimated_annual_savings_usd": 24.0,
  "findings_by_severity": {
    "MEDIUM": 4,
    "LOW": 4
  },
  "findings_by_resource": {
    "EBS": 4,
    "EC2": 4
  }
}
```

This example represents the observed audit summary without exposing private AWS resource identifiers.

---

## Implementation Screenshots

The following screenshots document the actual AWS implementation, infrastructure deployment, monitoring, automation, testing, and FinOps analysis.

### 01. AWS Lambda Function Overview

Serverless application deployed with EventBridge integration.

![AWS Lambda Function Overview](docs/screenshots/01-lambda-overview.png)

### 02. AWS Lambda Configuration

Lambda runtime, memory allocation, timeout, and execution configuration.

![AWS Lambda Configuration](docs/screenshots/02-lambda-configuration.png)

### 03. AWS Lambda Monitoring

CloudWatch-backed Lambda invocation and performance metrics.

![AWS Lambda Monitoring](docs/screenshots/03-lambda-monitoring.png)

### 04. Amazon S3 Audit Reports

Centralized storage of timestamped manual and scheduled FinOps reports.

![Amazon S3 Audit Reports](docs/screenshots/04-s3-audit-reports.png)

### 05. CloudWatch Execution Logs

Successful Lambda executions, resource findings, estimated savings, execution duration, and memory utilization.

![CloudWatch Execution Logs](docs/screenshots/05-cloudwatch-logs.png)

### 06. Amazon EventBridge Automation

Scheduled Lambda execution configuration with cost-conscious scheduling controls.

![Amazon EventBridge Automation](docs/screenshots/06-eventbridge-automation.png)

### 07. Amazon SNS Subscription

Email-based notification subscription configuration.

![Amazon SNS Subscription](docs/screenshots/07-sns-subscription.png)

### 08. AWS IAM Security

Dedicated Lambda execution role and scoped infrastructure access permissions.

![AWS IAM Security](docs/screenshots/08-iam-security.png)

### 09. FinOps Email Notification

Audit notification containing resource findings and estimated optimization opportunities.

![FinOps Email Notification](docs/screenshots/09-finops-email-alert.png)

### 10. Automated Python Testing

Application validation using Pytest.

![Python Automated Tests](docs/screenshots/10-pytest-results.png)

### 11. Terraform Infrastructure Resources

Infrastructure resources managed through Terraform state.

![Terraform Infrastructure Resources](docs/screenshots/11-terraform-infrastructure.png)

### 12. Terraform Zero Drift Validation

Verification that deployed AWS infrastructure matches the Terraform configuration.

![Terraform Zero Drift](docs/screenshots/12-terraform-zero-drift.png)

### 13. FinOps Audit Results

Actual infrastructure findings and estimated cloud cost-saving opportunities.

![FinOps Audit Results](docs/screenshots/13-finops-audit-results.png)

---

### 14. GitHub Actions CI Pipeline

Successful remote application testing and Terraform infrastructure validation.

| CI Metric | Result |
|---|---|
| Pipeline Status | Success |
| Python Application Tests | 11 seconds |
| Terraform Validation | 15 seconds |
| Total Workflow Duration | 20 seconds |
| Successful Jobs | 2/2 |

![GitHub Actions CI Pipeline](docs/screenshots/14-github-actions-ci.png)

---

## Security Architecture

Security controls were incorporated throughout the platform.

| Security Control | Implementation |
|---|---|
| IAM Access | Dedicated Lambda execution role |
| IAM Permissions | Scoped service actions and resource access where supported |
| S3 Public Access | Blocked |
| S3 Encryption | Server-side encryption using AES256 |
| Lambda Invocation | Restricted EventBridge permission |
| Account Protection | Terraform allowed account ID validation |
| Credentials | AWS CLI credential configuration |
| Sensitive Files | Excluded from Git |
| Report Retention | Automatic expiration |
| Log Retention | Seven days |
| Resource Remediation | Manual approval required |
| CI Permissions | Read-only repository permissions |

The Lambda execution role does not include permissions to terminate EC2 instances, delete EBS volumes, or release Elastic IP addresses.

Resource discovery APIs that require wildcard resource permissions are separated from resource-specific write permissions.

The platform is designed to identify optimization opportunities rather than perform destructive remediation automatically.

---

## Cost Optimization Strategy

The platform follows a cost-conscious serverless architecture.

### Implemented Cost Controls

- AWS Lambda instead of continuously running compute.
- Event-driven execution.
- Disabled scheduling by default.
- Optional Cost Explorer integration.
- Configurable audit frequency.
- Limited CloudWatch log retention.
- Automatic S3 report expiration.
- No dedicated database infrastructure.
- No NAT Gateway requirement.
- No load balancer requirement.
- No continuously running monitoring server.
- No automatic resource deletion.

The development objective was to keep incremental platform costs minimal.

Actual AWS charges depend on account eligibility, service pricing, execution frequency, API requests, storage, and notification usage.

The project does not implement a hard spending cap or guarantee zero AWS charges.

---

## Prerequisites

Before deploying the platform, install and configure:

- Python 3.12
- Terraform 1.10 or later
- AWS CLI v2
- Git
- ZIP and Unzip utilities
- An AWS account
- Appropriate IAM deployment permissions
- An email address for SNS notifications

The development environment used Python 3.12.3 and Terraform 1.15.7.

Avoid using AWS root account access keys.

---

## Installation and Local Development

Clone the repository:

```bash
git clone https://github.com/ashyT-Cloud/aws-intelligent-finops-platform.git

cd aws-intelligent-finops-platform
```

Create a Python virtual environment:

```bash
python3 -m venv .venv

source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip

pip install -r requirements.txt
```

Configure AWS credentials using an appropriate named profile:

```bash
aws configure --profile finops-dev
```

Configure environment variables:

```bash
export AWS_PROFILE=finops-dev
export AWS_DEFAULT_REGION=us-east-1
export AWS_REGION=us-east-1
export AWS_PAGER=""
```

Verify AWS account identity:

```bash
aws sts get-caller-identity
```

Confirm that the returned account is the intended development account before proceeding.

---

## Running the FinOps Engine Locally

Create the local report directory:

```bash
mkdir -p reports
```

Execute the application:

```bash
python -m src.handler
```

Inspect the generated report:

```bash
python -m json.tool reports/latest-audit.json
```

The default local execution performs resource auditing without enabling optional Cost Explorer analysis.

---

## Automated Testing

Execute the complete application test suite:

```bash
python -m pytest tests/ -v
```

Run Python syntax validation:

```bash
python -m compileall -q src tests
```

### Test Coverage Areas

| Test Area | Validation |
|---|---|
| EBS Auditing | Unattached volume detection |
| Elastic IP Auditing | Unassociated address detection |
| Elastic IP Filtering | Associated address exclusion |
| EC2 Auditing | Stopped instance detection |
| Governance | Missing tag detection |
| Empty Results | No unattached volume handling |
| Pagination | Multiple resource discovery pages |
| Pricing | Unknown volume pricing handling |
| Cost Explorer | Paginated cost aggregation |
| Reporting | Monthly and annual savings aggregation |
| Lambda Integration | Mocked report storage and notification workflow |

### Verified Test Results

```text
11 passed
```

The application test suite passed successfully during local project validation.

Dedicated utilization analyzer tests remain a future enhancement.

---

## Terraform Deployment

Create the Lambda build directory:

```bash
mkdir -p build

cd infrastructure/environments/dev
```

Initialize Terraform:

```bash
terraform init
```

Format and validate the infrastructure:

```bash
terraform fmt -recursive

terraform validate
```

Create a local Terraform variable file:

```hcl
aws_account_id       = "YOUR_AWS_ACCOUNT_ID"
alert_email          = "YOUR_EMAIL_ADDRESS"
aws_region           = "us-east-1"
enable_schedule      = false
enable_cost_explorer = false
schedule_expression  = "rate(1 day)"
```

Save the configuration as:

    terraform.tfvars

This file must remain excluded from Git.

Generate an infrastructure deployment plan:

```bash
terraform plan -input=false -out=finops.tfplan
```

Review the plan before applying:

```bash
terraform show finops.tfplan
```

Deploy the infrastructure:

```bash
terraform apply finops.tfplan
```

Inspect deployment outputs:

```bash
terraform output
```

Confirm the Amazon SNS email subscription using the confirmation email sent to the configured address.

---

## Manual Lambda Invocation

Invoke the deployed FinOps Lambda function:

```bash
aws lambda invoke \
  --function-name intelligent-finops \
  --cli-binary-format raw-in-base64-out \
  --payload '{}' \
  /tmp/finops-response.json
```

Inspect the response:

```bash
python -m json.tool /tmp/finops-response.json
```

List generated S3 audit reports:

```bash
aws s3 ls \
  "s3://$(terraform output -raw report_bucket)/audits/" \
  --recursive \
  --human-readable
```

Retrieve CloudWatch execution logs:

```bash
aws logs tail /aws/lambda/intelligent-finops \
  --since 1h \
  --format short
```

---

## Scheduled Automation Testing

The EventBridge rule supports configurable execution schedules.

For a short development test, generate a Terraform plan using a one-minute schedule:

```bash
terraform plan -input=false \
  -var="enable_schedule=true" \
  -var="schedule_expression=rate(1 minute)" \
  -out=automation-test.tfplan
```

Review the proposed changes before applying:

```bash
terraform show automation-test.tfplan

terraform apply automation-test.tfplan
```

Allow sufficient time for scheduled invocations:

```bash
sleep 120
```

Verify generated reports:

```bash
aws s3 ls \
  "s3://$(terraform output -raw report_bucket)/audits/" \
  --recursive \
  --human-readable
```

Immediately restore the cost-conscious configuration:

```bash
terraform plan -input=false \
  -var="enable_schedule=false" \
  -var="schedule_expression=rate(1 day)" \
  -out=automation-restore.tfplan
```

Review and apply:

```bash
terraform show automation-restore.tfplan

terraform apply automation-restore.tfplan
```

Verify the final EventBridge configuration:

```bash
aws events describe-rule \
  --name intelligent-finops-daily \
  --query '{Name:Name,State:State,Schedule:ScheduleExpression}' \
  --output table
```

Expected final configuration:

```text
Name: intelligent-finops-daily
State: DISABLED
Schedule: rate(1 day)
```

Do not leave the one-minute schedule enabled after testing.

If Terraform restoration fails, disable the rule immediately:

```bash
aws events disable-rule \
  --name intelligent-finops-daily
```

Reconcile the Terraform configuration and state afterward.

---

## Continuous Integration Architecture

```mermaid
flowchart LR
    A[Developer] --> B[GitHub Repository]
    B --> C[GitHub Actions]

    C --> D[Python CI]
    C --> E[Terraform CI]

    D --> F[Install Dependencies]
    F --> G[Syntax Validation]
    G --> H[Pytest]

    E --> I[Terraform Formatting]
    I --> J[Terraform Init]
    J --> K[Terraform Validate]

    H --> L[Validation Result]
    K --> L
```

The workflow is defined in:

    .github/workflows/ci.yml

### CI Pipeline Responsibilities

| Stage | Purpose |
|---|---|
| Checkout | Retrieve repository source code |
| Python Setup | Configure Python 3.12 |
| Dependency Installation | Install required Python packages |
| Syntax Validation | Detect Python syntax errors |
| Pytest | Execute automated application tests |
| Terraform Setup | Install the configured Terraform version |
| Formatting | Enforce consistent Terraform formatting |
| Initialization | Initialize Terraform providers |
| Validation | Validate infrastructure configuration |

The pipeline does not execute Terraform apply or automatically modify AWS infrastructure.

Local and remote GitHub Actions validation completed successfully. Both Python Application Tests and Terraform Infrastructure Validation passed in a total workflow duration of 20 seconds.

---

## Engineering Challenges and Troubleshooting

### Challenge 1: Lambda Reserved Concurrency Restriction

During the initial infrastructure deployment, AWS rejected the Lambda reserved concurrency configuration.

The AWS development account had a Lambda concurrency quota of 10.

Configuring reserved concurrency reduced the available unreserved concurrency below the account's required minimum.

The deployment returned an InvalidParameterValueException.

### Resolution

1. Inspected the AWS Lambda account concurrency quota.
2. Reviewed the partially deployed Terraform infrastructure.
3. Identified the affected Lambda resource in Terraform state.
4. Removed the reserved concurrency configuration.
5. Executed Terraform formatting and validation.
6. Reviewed the recovery plan.
7. Replaced the affected tainted Lambda resource.
8. Completed the remaining infrastructure deployment.
9. Verified the Lambda function status.
10. Confirmed zero infrastructure drift.

### Engineering Outcome

The infrastructure was recovered without unnecessarily recreating unrelated resources.

This demonstrated practical understanding of AWS service quotas, Terraform state management, partial deployment recovery, resource replacement, and infrastructure troubleshooting.

### Challenge 2: AWS API Connectivity

Intermittent connectivity issues occurred while communicating with the AWS Lambda service endpoint.

The connection subsequently recovered, allowing infrastructure deployment to continue.

The exact underlying network cause was not conclusively established.

### Challenge 3: Automation Cost Control

The scheduled audit frequency was temporarily increased to one invocation per minute for validation.

After successful autonomous execution, the original daily schedule was restored and disabled.

This prevented unnecessary recurring Lambda invocations, report generation, and notification activity.

---

## Infrastructure Drift Detection

Terraform was used to compare the deployed infrastructure against the declared configuration.

```bash
terraform plan -input=false
```

Verified result:

```text
No changes. Your infrastructure matches the configuration.
```

This confirmed that the deployed infrastructure matched the Terraform configuration at the time of validation.

---

## Infrastructure Cleanup

The platform uses temporary development infrastructure.

Before cleanup:

1. Capture implementation screenshots.
2. Preserve required audit evidence.
3. Confirm that scheduled execution is disabled.
4. Confirm that the intended AWS account is selected.
5. Inspect Terraform-managed resources.
6. Back up any required S3 audit reports.
7. Review the infrastructure destruction plan.

The S3 bucket has force_destroy disabled to prevent accidental removal of stored reports.

Inspect the report bucket before cleanup:

```bash
aws s3 ls \
  "s3://$(terraform output -raw report_bucket)/" \
  --recursive
```

Back up audit reports locally:

```bash
mkdir -p ../../../reports/backup

aws s3 sync \
  "s3://$(terraform output -raw report_bucket)/audits/" \
  ../../../reports/backup/
```

After confirming that the backup is complete, remove only the project-owned audit objects if they are no longer required.

Generate the destruction plan:

```bash
terraform plan -destroy -out=finops-destroy.tfplan
```

Review the destruction plan carefully:

```bash
terraform show finops-destroy.tfplan
```

Only after confirming that the plan contains the intended project infrastructure:

```bash
terraform apply finops-destroy.tfplan
```

Verify the remaining Terraform state:

```bash
terraform state list
```

Existing EC2 instances, EBS volumes, and other audited resources are not managed by this project's Terraform configuration and must not be deleted as part of project cleanup.

---

## Final Infrastructure Decommissioning

Following successful implementation, live AWS validation,
and remote CI verification, the project infrastructure
was decommissioned using Terraform.

- All 13 project-managed AWS resources destroyed.
- All 17 audit reports backed up locally.
- Existing audited EC2 and EBS resources excluded from destruction.
- Source code, documentation and CI workflow preserved.
- Final Terraform state verified empty.

This demonstrates complete cloud infrastructure lifecycle
management and cost-conscious engineering.

![Terraform Cleanup](docs/screenshots/15-terraform-cleanup.png)

---

## Current Limitations

- The resource auditor currently operates within a configured AWS region.
- Savings calculations use configured pricing assumptions.
- Estimated savings are not equivalent to realized financial savings.
- CPU utilization alone cannot establish complete rightsizing recommendations.
- Live running-instance utilization analysis requires further validation.
- Dedicated utilization analyzer unit tests remain future work.
- Cloud-side Cost Explorer execution requires additional validation.
- Resource remediation requires manual review and approval.
- Terraform state is stored locally for the development implementation.
- Historical trend dashboards are not currently implemented.
- Multi-account AWS Organizations integration is not currently implemented.
- Automatic infrastructure deployment is intentionally excluded from CI.
- Production-grade notification deduplication is not currently implemented.

---

## Future Roadmap

### Phase 1: Advanced FinOps Intelligence

- Dynamic AWS pricing retrieval.
- Historical expenditure analysis.
- Cost anomaly detection.
- Resource optimization scoring.
- Improved rightsizing recommendations.
- AWS Compute Optimizer integration.

### Phase 2: Enterprise Governance

- AWS Organizations integration.
- Multi-account resource discovery.
- Cross-account IAM role assumption.
- Multi-region auditing.
- Configurable governance policies.
- Centralized compliance reporting.

### Phase 3: Advanced Reporting

- Amazon Athena integration.
- Historical cost analysis.
- Interactive FinOps dashboards.
- Resource ownership reports.
- Department-level cost allocation.
- Executive financial reporting.

### Phase 4: Controlled Remediation

- Human approval workflows.
- AWS Step Functions orchestration.
- Automated remediation eligibility checks.
- Resource protection policies.
- Remediation audit trails.
- Rollback mechanisms.

### Phase 5: Production DevOps Enhancements

- Remote Terraform state management.
- GitHub OIDC authentication.
- Environment-specific deployment workflows.
- Infrastructure security scanning.
- Automated deployment approval gates.
- Expanded test coverage.
- Production observability and alerting.

---

## Skills Demonstrated

### AWS Cloud Engineering

- AWS Lambda
- Amazon EC2
- Amazon EBS
- Amazon S3
- Amazon SNS
- Amazon EventBridge
- Amazon CloudWatch
- AWS IAM
- AWS Cost Explorer

### DevOps Engineering

- Infrastructure as Code
- Terraform state management
- Infrastructure drift detection
- Continuous integration
- GitHub Actions
- Automated testing
- Deployment troubleshooting
- Infrastructure lifecycle management

### Python Development

- Object-oriented programming
- Modular application architecture
- AWS SDK integration
- API pagination
- Exception handling
- JSON report generation
- Financial calculations
- Unit testing
- Mock-based integration testing

### Cloud FinOps

- Cloud expenditure visibility
- Resource waste identification
- Cost optimization recommendations
- Resource utilization analysis
- Governance compliance
- Resource tagging
- Estimated savings analysis
- Cost-conscious architecture

### Security and Reliability

- Scoped IAM permissions
- Secure object storage
- Encryption at rest
- Controlled resource access
- Non-destructive auditing
- AWS service quota troubleshooting
- Infrastructure recovery
- Sensitive configuration management

---

## Key Project Achievements

- Designed and implemented a modular serverless AWS FinOps platform.
- Provisioned 13 AWS infrastructure resources using Terraform.
- Identified eight infrastructure optimization and governance findings.
- Discovered 25 GB of unattached EBS storage.
- Identified $24 in estimated annual cloud cost-saving opportunities.
- Generated 17 audit reports across manual and scheduled execution.
- Demonstrated autonomous EventBridge-driven Lambda execution.
- Implemented encrypted and lifecycle-managed S3 report storage.
- Configured SNS-based notification delivery.
- Implemented CloudWatch logging and performance monitoring.
- Successfully executed 11 automated application tests.
- Developed a GitHub Actions continuous integration workflow.
- Resolved AWS Lambda concurrency quota restrictions.
- Recovered a partially deployed Terraform infrastructure.
- Verified zero infrastructure drift.
- Implemented cost-conscious and non-destructive auditing controls.

---

## Author

### Ashish Thakur

AWS Cloud and DevOps Engineering Portfolio

GitHub: [ashyT-Cloud](https://github.com/ashyT-Cloud)

Areas of Focus:

- AWS Cloud Engineering
- DevOps Engineering
- Infrastructure Automation
- Serverless Architecture
- Cloud Security
- Cloud FinOps
- Continuous Integration and Delivery
- Observability and Reliability Engineering

---

## Project Status

| Component | Status |
|---|---|
| Resource Auditing Engine | Implemented and Tested |
| Cost Explorer Integration | Implemented and Locally Validated |
| CloudWatch Utilization Analysis | Implemented |
| Report Generation | Implemented and Tested |
| Terraform Infrastructure | Successfully Deployed |
| AWS Lambda | Live Execution Verified |
| S3 Report Storage | Verified |
| SNS Integration | Subscription Confirmed |
| EventBridge Automation | Successfully Validated |
| CloudWatch Observability | Verified |
| Automated Application Tests | 11 Passed |
| GitHub Actions CI | Successfully Validated |
| Infrastructure Drift | Zero at Final Validation |
| Documentation | Completed |
| Production Enhancements | Planned |

---

## Disclaimer

This project was developed as a hands-on Cloud Engineering and DevOps portfolio implementation.

All reported infrastructure findings and execution metrics were obtained from a development AWS environment.

Estimated financial savings are based on configured pricing assumptions and should not be interpreted as guaranteed or realized savings.

The platform provides optimization recommendations and does not automatically delete, terminate, or modify audited resources.

AWS service usage may incur charges. Review all infrastructure plans, service pricing, permissions, and execution schedules before deploying the platform.

---

**Built with AWS, Python, Terraform, Automation, and FinOps principles.**

**Discover. Analyze. Optimize. Automate.**



---

## License

This project is licensed under the MIT License.

See the [LICENSE](LICENSE) file for details.
