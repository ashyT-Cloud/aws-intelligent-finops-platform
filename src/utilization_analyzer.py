import boto3
from datetime import datetime, timedelta, timezone


class UtilizationAnalyzer:

    def __init__(
        self,
        region="us-east-1",
        ec2_client=None,
        cw_client=None
    ):

        self.region = region

        self.ec2 = (
            ec2_client if ec2_client is not None
            else boto3.client("ec2", region_name=region)
        )

        self.cw = (
            cw_client if cw_client is not None
            else boto3.client(
                "cloudwatch", region_name=region
            )
        )

    def find_underutilized_instances(
        self, threshold=10, days=7
    ):

        findings = []

        end = datetime.now(timezone.utc)
        start = end - timedelta(days=days)

        paginator = self.ec2.get_paginator(
            "describe_instances"
        )

        for page in paginator.paginate(
            Filters=[
                {
                    "Name": "instance-state-name",
                    "Values": ["running"]
                }
            ]
        ):

            for reservation in page["Reservations"]:
                for instance in reservation["Instances"]:

                    instance_id = instance["InstanceId"]

                    response = self.cw.get_metric_statistics(
                        Namespace="AWS/EC2",
                        MetricName="CPUUtilization",
                        Dimensions=[
                            {
                                "Name": "InstanceId",
                                "Value": instance_id
                            }
                        ],
                        StartTime=start,
                        EndTime=end,
                        Period=3600,
                        Statistics=["Average", "Maximum"]
                    )

                    datapoints = response["Datapoints"]

                    expected = days * 24

                    if len(datapoints) < expected * 0.8:
                        continue

                    average_cpu = sum(
                        point["Average"]
                        for point in datapoints
                    ) / len(datapoints)

                    peak_cpu = max(
                        point["Maximum"]
                        for point in datapoints
                    )

                    if average_cpu < threshold:

                        findings.append({
                            "resource_type": "EC2",
                            "resource_id": instance_id,
                            "region": self.region,
                            "instance_type": instance[
                                "InstanceType"
                            ],
                            "average_cpu_percent": round(
                                average_cpu, 2
                            ),
                            "peak_cpu_percent": round(
                                peak_cpu, 2
                            ),
                            "severity": "MEDIUM",
                            "issue": "Low average CPU utilization",
                            "estimated_monthly_savings_usd": None,
                            "recommendation": (
                                "Review memory, network, peak CPU "
                                "and workload before rightsizing"
                            )
                        })

        return findings
