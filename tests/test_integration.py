from unittest.mock import MagicMock, patch

from src.cost_analyzer import CostAnalyzer
from src.report_generator import generate_report
from src.handler import lambda_handler


def test_cost_explorer_pagination():

    client = MagicMock()

    def page(amount, token=None):
        result = {
            "ResultsByTime": [
                {
                    "Estimated": True,
                    "Groups": [
                        {
                            "Keys": ["Amazon EC2"],
                            "Metrics": {
                                "UnblendedCost": {
                                    "Amount": amount,
                                    "Unit": "USD"
                                }
                            }
                        }
                    ]
                }
            ]
        }

        if token:
            result["NextPageToken"] = token

        return result

    client.get_cost_and_usage.side_effect = [
        page("2.50", "page2"),
        page("1.50")
    ]

    result = CostAnalyzer(client).get_service_costs()

    assert result["total_cost"] == 4.0
    assert result["estimated"] is True
    assert client.get_cost_and_usage.call_count == 2


def test_report_savings():

    findings = [
        {
            "resource_type": "EBS",
            "severity": "MEDIUM",
            "estimated_monthly_savings_usd": 2.0
        },
        {
            "resource_type": "EC2",
            "severity": "LOW",
            "estimated_monthly_savings_usd": None
        }
    ]

    report = generate_report(
        findings, {}, "us-east-1"
    )

    assert report["summary"]["total_findings"] == 2

    assert (
        report["summary"]["estimated_annual_savings_usd"]
        == 24.0
    )


def test_lambda_handler(monkeypatch):

    monkeypatch.setenv("REPORT_BUCKET", "test-bucket")
    monkeypatch.setenv("SNS_TOPIC_ARN", "test-topic")
    monkeypatch.setenv("AWS_REGION", "us-east-1")
    monkeypatch.setenv("ENABLE_COST_EXPLORER", "false")

    report = {
        "generated_at": "2026-12-08T00:00:00+00:00",
        "summary": {
            "total_findings": 1,
            "estimated_monthly_savings_usd": 2.0,
            "estimated_annual_savings_usd": 24.0
        }
    }

    context = MagicMock()
    context.aws_request_id = "test-request"

    with patch("src.handler.run_finops", return_value=report):
        with patch("src.handler.boto3.client") as client:

            result = lambda_handler({}, context)

            assert result["statusCode"] == 200
            assert client.return_value.put_object.called
            assert client.return_value.publish.called
