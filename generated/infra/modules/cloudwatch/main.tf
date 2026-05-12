resource "aws_cloudwatch_log_group" "main" {
  name = "/ecs/fastapi-service"

  tags = {
    Name = "fastapi-log-group"
  }
}