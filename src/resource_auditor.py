import boto3


class ResourceAuditor:

    GP3_MONTHLY_RATE = 0.08
    PUBLIC_IP_HOURLY_RATE = 0.005

    def __init__(self, region="us-east-1", ec2_client=None):
        self.region = region
        self.ec2 = (
            ec2_client if ec2_client is not None
            else boto3.client("ec2", region_name=region)
        )

    def find_unattached_volumes(self):
        findings = []

        paginator = self.ec2.get_paginator("describe_volumes")

        for page in paginator.paginate(
            Filters=[
                {"Name": "status", "Values": ["available"]}
            ]
        ):
            for volume in page["Volumes"]:

                savings = None

                if (
                    volume["VolumeType"] == "gp3"
                    and self.region == "us-east-1"
                ):
                    savings = round(
                        volume["Size"] * self.GP3_MONTHLY_RATE, 2
                    )

                findings.append({
                    "resource_type": "EBS",
                    "resource_id": volume["VolumeId"],
                    "region": self.region,
                    "size_gb": volume["Size"],
                    "volume_type": volume["VolumeType"],
                    "severity": "MEDIUM",
                    "issue": "Unattached EBS volume",
                    "estimated_monthly_savings_usd": savings,
                    "recommendation": (
                        "Review data retention before deletion"
                    )
                })

        return findings

    def find_unused_elastic_ips(self):
        findings = []

        response = self.ec2.describe_addresses()

        for address in response["Addresses"]:
            if not address.get("AssociationId"):

                savings = round(
                    self.PUBLIC_IP_HOURLY_RATE * 730, 2
                )

                findings.append({
                    "resource_type": "Elastic IP",
                    "resource_id": address["AllocationId"],
                    "region": self.region,
                    "public_ip": address["PublicIp"],
                    "severity": "MEDIUM",
                    "issue": "Unassociated Elastic IP",
                    "estimated_monthly_savings_usd": savings,
                    "recommendation": (
                        "Release if no longer required"
                    )
                })

        return findings

    def find_stopped_instances(self):
        findings = []

        paginator = self.ec2.get_paginator("describe_instances")

        for page in paginator.paginate(
            Filters=[
                {
                    "Name": "instance-state-name",
                    "Values": ["stopped"]
                }
            ]
        ):
            for reservation in page["Reservations"]:
                for instance in reservation["Instances"]:
                    findings.append({
                        "resource_type": "EC2",
                        "resource_id": instance["InstanceId"],
                        "region": self.region,
                        "instance_type": instance["InstanceType"],
                        "severity": "LOW",
                        "issue": "Stopped EC2 instance",
                        "estimated_monthly_savings_usd": None,
                        "recommendation": (
                            "Review attached storage costs"
                        )
                    })

        return findings

    def check_tagging_compliance(self):
        findings = []
        required_tags = {"Name", "Environment", "Project"}

        paginator = self.ec2.get_paginator("describe_instances")

        for page in paginator.paginate(
            Filters=[
                {
                    "Name": "instance-state-name",
                    "Values": ["running", "stopped"]
                }
            ]
        ):
            for reservation in page["Reservations"]:
                for instance in reservation["Instances"]:

                    existing_tags = {
                        tag["Key"]
                        for tag in instance.get("Tags", [])
                        if tag.get("Value", "").strip()
                    }

                    missing_tags = required_tags - existing_tags

                    if missing_tags:
                        findings.append({
                            "resource_type": "EC2",
                            "resource_id": instance["InstanceId"],
                            "region": self.region,
                            "severity": "LOW",
                            "issue": "Missing required tags",
                            "missing_tags": sorted(missing_tags),
                            "estimated_monthly_savings_usd": None,
                            "recommendation": (
                                "Apply mandatory resource tags"
                            )
                        })

        return findings

    def run_audit(self):
        return (
            self.find_unattached_volumes()
            + self.find_unused_elastic_ips()
            + self.find_stopped_instances()
            + self.check_tagging_compliance()
        )
