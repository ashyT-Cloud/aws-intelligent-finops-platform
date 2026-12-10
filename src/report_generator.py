from datetime import datetime, timezone
from collections import Counter


def generate_report(findings, cost_data, region):

    monthly_savings = round(
        sum(
            item.get("estimated_monthly_savings_usd") or 0
            for item in findings
        ), 2
    )

    severity = Counter(
        item["severity"]
        for item in findings
    )

    resource_types = Counter(
        item["resource_type"]
        for item in findings
    )

    return {
        "platform": "AWS Intelligent FinOps Platform",
        "generated_at": datetime.now(
            timezone.utc
        ).isoformat(),
        "region": region,
        "summary": {
            "total_findings": len(findings),
            "estimated_monthly_savings_usd": monthly_savings,
            "estimated_annual_savings_usd": round(
                monthly_savings * 12, 2
            ),
            "findings_by_severity": dict(severity),
            "findings_by_resource": dict(resource_types)
        },
        "billing": cost_data,
        "findings": findings
    }
