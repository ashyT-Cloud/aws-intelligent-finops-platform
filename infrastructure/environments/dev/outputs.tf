output "lambda_function_name" {
  value = aws_lambda_function.finops.function_name
}

output "report_bucket" {
  value = aws_s3_bucket.reports.bucket
}

output "sns_topic_arn" {
  value = aws_sns_topic.alerts.arn
}

output "lambda_role_arn" {
  value = aws_iam_role.lambda.arn
}

output "eventbridge_rule" {
  value = aws_cloudwatch_event_rule.daily_audit.name
}

output "schedule_enabled" {
  value = var.enable_schedule
}

output "cost_explorer_enabled" {
  value = var.enable_cost_explorer
}
