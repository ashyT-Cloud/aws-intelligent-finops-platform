data "archive_file" "lambda" {
  type        = "zip"
  output_path = "${path.module}/../../../build/finops.zip"

  source {
    content  = file("${path.module}/../../../src/__init__.py")
    filename = "src/__init__.py"
  }

  source {
    content  = file("${path.module}/../../../src/handler.py")
    filename = "src/handler.py"
  }

  source {
    content  = file("${path.module}/../../../src/resource_auditor.py")
    filename = "src/resource_auditor.py"
  }

  source {
    content  = file("${path.module}/../../../src/cost_analyzer.py")
    filename = "src/cost_analyzer.py"
  }

  source {
    content  = file("${path.module}/../../../src/utilization_analyzer.py")
    filename = "src/utilization_analyzer.py"
  }

  source {
    content  = file("${path.module}/../../../src/report_generator.py")
    filename = "src/report_generator.py"
  }
}

resource "aws_cloudwatch_log_group" "lambda" {
  name              = "/aws/lambda/${var.project_name}"
  retention_in_days = 7
}

resource "aws_lambda_function" "finops" {
  function_name = var.project_name
  description   = "Automated AWS FinOps resource and cost auditor"

  role    = aws_iam_role.lambda.arn
  runtime = "python3.12"
  handler = "src.handler.lambda_handler"

  filename         = data.archive_file.lambda.output_path
  source_code_hash = data.archive_file.lambda.output_base64sha256

  memory_size                    = 128
  timeout                        = 120
  reserved_concurrent_executions = -1

  environment {
    variables = {
      REPORT_BUCKET        = aws_s3_bucket.reports.bucket
      SNS_TOPIC_ARN        = aws_sns_topic.alerts.arn
      ENABLE_COST_EXPLORER = tostring(var.enable_cost_explorer)
    }
  }

  depends_on = [
    aws_iam_role_policy.lambda,
    aws_cloudwatch_log_group.lambda
  ]
}
