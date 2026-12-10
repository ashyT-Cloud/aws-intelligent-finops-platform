import os
import json
import boto3
from botocore.exceptions import ClientError

from src.resource_auditor import ResourceAuditor
from src.cost_analyzer import CostAnalyzer
from src.utilization_analyzer import UtilizationAnalyzer
from src.report_generator import generate_report


def run_finops(region="us-east-1", include_cost=False):

    auditor = ResourceAuditor(region)
    findings = auditor.run_audit()

    utilization = UtilizationAnalyzer(region)

    findings.extend(
        utilization.find_underutilized_instances()
    )

    cost_data = {
        "status": "skipped",
        "reason": "Cost Explorer query not enabled"
    }

    if include_cost:
        try:
            cost_data = CostAnalyzer().get_service_costs()

        except ClientError as error:
            cost_data = {
                "status": "unavailable",
                "error_code": error.response[
                    "Error"
                ]["Code"]
            }

    return generate_report(
        findings, cost_data, region
    )


if __name__ == "__main__":

    region = os.getenv(
        "AWS_DEFAULT_REGION", "us-east-1"
    )

    include_cost = (
        os.getenv("ENABLE_COST_EXPLORER", "false")
        .lower() == "true"
    )

    report = run_finops(region, include_cost)

    os.makedirs("reports", exist_ok=True)

    with open("reports/latest-audit.json", "w") as file:
        json.dump(report, file, indent=4)

    print(json.dumps(report["summary"], indent=4))
    print("\nBilling:")
    print(json.dumps(report["billing"], indent=4))
    print("\nReport saved: reports/latest-audit.json")


def lambda_handler(event, context):

    region = os.getenv(
        "AWS_REGION", "us-east-1"
    )

    include_cost = (
        os.getenv("ENABLE_COST_EXPLORER", "false")
        .lower() == "true"
    )

    report = run_finops(region, include_cost)

    bucket = os.environ["REPORT_BUCKET"]

    timestamp = report["generated_at"].replace(":", "-")

    report_key = (
        f"audits/{timestamp}-{context.aws_request_id}.json"
    )

    s3 = boto3.client("s3", region_name=region)

    s3.put_object(
        Bucket=bucket,
        Key=report_key,
        Body=json.dumps(report, indent=4),
        ContentType="application/json"
    )

    summary = report["summary"]

    topic_arn = os.getenv("SNS_TOPIC_ARN")

    if topic_arn and summary["total_findings"] > 0:

        sns = boto3.client("sns", region_name=region)

        message = (
            "AWS Intelligent FinOps Platform\n\n"
            f"Region: {region}\n"
            f"Total findings: {summary['total_findings']}\n"
            f"Estimated monthly savings: "
            f"${summary['estimated_monthly_savings_usd']:.2f}\n"
            f"Estimated annual savings: "
            f"${summary['estimated_annual_savings_usd']:.2f}\n\n"
            f"Report: s3://{bucket}/{report_key}\n"
        )

        sns.publish(
            TopicArn=topic_arn,
            Subject="AWS FinOps Audit Alert",
            Message=message
        )

    print(json.dumps(summary))

    return {
        "statusCode": 200,
        "report_key": report_key,
        "summary": summary
    }
