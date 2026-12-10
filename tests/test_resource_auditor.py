from unittest.mock import MagicMock
from src.resource_auditor import ResourceAuditor


def create_auditor():
    client = MagicMock()
    return ResourceAuditor(ec2_client=client), client


def test_unattached_volume():
    auditor, client = create_auditor()

    client.get_paginator.return_value.paginate.return_value = [
        {
            "Volumes": [
                {
                    "VolumeId": "vol-test123",
                    "Size": 20,
                    "VolumeType": "gp3"
                }
            ]
        }
    ]

    findings = auditor.find_unattached_volumes()

    assert len(findings) == 1
    assert findings[0]["size_gb"] == 20
    assert findings[0]["estimated_monthly_savings_usd"] == 1.60


def test_unused_elastic_ip():
    auditor, client = create_auditor()

    client.describe_addresses.return_value = {
        "Addresses": [
            {
                "AllocationId": "eipalloc-test123",
                "PublicIp": "192.0.2.10"
            }
        ]
    }

    findings = auditor.find_unused_elastic_ips()

    assert len(findings) == 1
    assert findings[0]["estimated_monthly_savings_usd"] == 3.65


def test_associated_elastic_ip():
    auditor, client = create_auditor()

    client.describe_addresses.return_value = {
        "Addresses": [
            {
                "AllocationId": "eipalloc-test456",
                "PublicIp": "192.0.2.11",
                "AssociationId": "eipassoc-test456"
            }
        ]
    }

    assert auditor.find_unused_elastic_ips() == []


def test_stopped_instance():
    auditor, client = create_auditor()

    client.get_paginator.return_value.paginate.return_value = [
        {
            "Reservations": [
                {
                    "Instances": [
                        {
                            "InstanceId": "i-test123",
                            "InstanceType": "t3.micro"
                        }
                    ]
                }
            ]
        }
    ]

    findings = auditor.find_stopped_instances()

    assert len(findings) == 1
    assert findings[0]["resource_type"] == "EC2"


def test_missing_tags():
    auditor, client = create_auditor()

    client.get_paginator.return_value.paginate.return_value = [
        {
            "Reservations": [
                {
                    "Instances": [
                        {
                            "InstanceId": "i-test456",
                            "Tags": [
                                {"Key": "Name", "Value": "web"}
                            ]
                        }
                    ]
                }
            ]
        }
    ]

    findings = auditor.check_tagging_compliance()

    assert len(findings) == 1
    assert findings[0]["missing_tags"] == [
        "Environment", "Project"
    ]


def test_no_unattached_volumes():
    auditor, client = create_auditor()

    client.get_paginator.return_value.paginate.return_value = [
        {"Volumes": []}
    ]

    assert auditor.find_unattached_volumes() == []


def test_multiple_pages():
    auditor, client = create_auditor()

    client.get_paginator.return_value.paginate.return_value = [
        {
            "Volumes": [
                {
                    "VolumeId": "vol-page1",
                    "Size": 10,
                    "VolumeType": "gp3"
                }
            ]
        },
        {
            "Volumes": [
                {
                    "VolumeId": "vol-page2",
                    "Size": 5,
                    "VolumeType": "gp3"
                }
            ]
        }
    ]

    assert len(auditor.find_unattached_volumes()) == 2


def test_unknown_volume_pricing():
    auditor, client = create_auditor()

    client.get_paginator.return_value.paginate.return_value = [
        {
            "Volumes": [
                {
                    "VolumeId": "vol-test789",
                    "Size": 10,
                    "VolumeType": "io2"
                }
            ]
        }
    ]

    findings = auditor.find_unattached_volumes()

    assert findings[0]["estimated_monthly_savings_usd"] is None
