resource "aws_secretsmanager_secret" "main" {
  name = local.secret_name

  tags = {
    Name = "fastapi-secret"
  }
}

resource "aws_secretsmanager_secret_version" "main" {
  secret_id     = aws_secretsmanager_secret.main.id
  secret_string = local.secret_value
}