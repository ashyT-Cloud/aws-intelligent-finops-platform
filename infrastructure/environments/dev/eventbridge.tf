resource "aws_cloudwatch_event_rule" "daily_audit" {
  name                = "${var.project_name}-daily"
  description         = "Run the FinOps audit every 24 hours"
  schedule_expression = var.schedule_expression

  state = var.enable_schedule ? "ENABLED" : "DISABLED"
}

resource "aws_cloudwatch_event_target" "lambda" {
  rule      = aws_cloudwatch_event_rule.daily_audit.name
  target_id = "FinOpsLambda"
  arn       = aws_lambda_function.finops.arn

  retry_policy {
    maximum_retry_attempts       = 0
    maximum_event_age_in_seconds = 3600
  }
}

resource "aws_lambda_permission" "eventbridge" {
  statement_id  = "AllowEventBridgeInvocation"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.finops.function_name
  principal     = "events.amazonaws.com"
  source_arn    = aws_cloudwatch_event_rule.daily_audit.arn
}
