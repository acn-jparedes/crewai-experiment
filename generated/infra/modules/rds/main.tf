resource "aws_db_subnet_group" "main" {
  name       = "fastapi-db-subnet-group"
  subnet_ids = [aws_subnet.private.id]

  tags = {
    Name = "fastapi-db-subnet-group"
  }
}

resource "aws_db_instance" "main" {
  allocated_storage    = 20
  engine               = "postgres"
  instance_class       = local.db_instance_class
  name                 = local.db_name
  username             = local.db_username
  password             = local.db_password
  parameter_group_name = "default.postgres11"
  db_subnet_group_name = aws_db_subnet_group.main.name
  vpc_security_group_ids = local.db_sg_ids

  multi_az = true

  tags = {
    Name = "fastapi-db"
  }
}

output "db_endpoint" {
  value = aws_db_instance.main.address
}