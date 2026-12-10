import boto3
from datetime import date, timedelta
from decimal import Decimal


class CostAnalyzer:

    def __init__(self, ce_client=None):
        self.ce = (
            ce_client if ce_client is not None
            else boto3.client("ce", region_name="us-east-1")
        )

    def get_service_costs(self, days=30):

        end = date.today()
        start = end - timedelta(days=days)

        params = {
            "TimePeriod": {
                "Start": start.isoformat(),
                "End": end.isoformat()
            },
            "Granularity": "MONTHLY",
            "Metrics": ["UnblendedCost"],
            "GroupBy": [
                {
                    "Type": "DIMENSION",
                    "Key": "SERVICE"
                }
            ]
        }

        service_costs = {}
        estimated = False

        while True:

            response = self.ce.get_cost_and_usage(**params)

            for period in response["ResultsByTime"]:

                estimated = (
                    estimated or period.get("Estimated", False)
                )

                for group in period["Groups"]:

                    service = group["Keys"][0]

                    amount = Decimal(
                        group["Metrics"]["UnblendedCost"]["Amount"]
                    )

                    service_costs[service] = (
                        service_costs.get(service, Decimal("0"))
                        + amount
                    )

            token = response.get("NextPageToken")

            if not token:
                break

            params["NextPageToken"] = token

        breakdown = sorted(
            service_costs.items(),
            key=lambda item: item[1],
            reverse=True
        )

        return {
            "status": "success",
            "start_date": start.isoformat(),
            "end_date_exclusive": end.isoformat(),
            "currency": "USD",
            "estimated": estimated,
            "total_cost": round(
                float(sum(service_costs.values())), 2
            ),
            "services": [
                {
                    "service": service,
                    "cost": round(float(amount), 2)
                }
                for service, amount in breakdown
            ]
        }
