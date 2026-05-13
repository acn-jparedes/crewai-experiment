resource "aws_cloudwatch_metric" "main" {
  namespace = local.cloudwatch_metric_namespace
  name      = local.cloudwatch_metric_name
}