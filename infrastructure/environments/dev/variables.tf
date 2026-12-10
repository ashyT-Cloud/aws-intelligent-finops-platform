variable "aws_region" {
  type    = string
  default = "us-east-1"
}

variable "aws_account_id" {
  type        = string
  description = "Authorized AWS deployment account"
}

variable "project_name" {
  type    = string
  default = "intelligent-finops"
}

variable "enable_schedule" {
  type    = bool
  default = false
}

variable "enable_cost_explorer" {
  type    = bool
  default = false
}

variable "alert_email" {
  type        = string
  description = "Email address for FinOps notifications"
}

variable "schedule_expression" {
  description = "EventBridge schedule expression for FinOps audits"
  type        = string
  default     = "rate(1 day)"
}
