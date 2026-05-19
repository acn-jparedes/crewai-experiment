resource "aws_ecr_repository" "this" {
  name = var.name

  tags = {
    Name = var.name
  }
}

output "repository_uri" {
  value = aws_ecr_repository.this.repository_url
}