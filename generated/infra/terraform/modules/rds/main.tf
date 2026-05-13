resource "aws_db_instance" "main" {
  allocated_storage    = local.rds_allocated_storage
  engine               = local.rds_engine
  engine_version       = local.rds_engine_version
  instance_class       = local.rds_instance_class
  name                 = local.rds_db_name
  username             = local.rds_username
  password             = local.rds_password
  parameter_group_name = local.rds_parameter_group_name
  db_subnet_group_name = aws_db_subnet_group.main.name
  skip_final_snapshot  = local.rds_skip_final_snapshot
}

resource "aws_db_subnet_group" "main" {
  name       = "rds-subnet-group"
  subnet_ids = local.private_subnets
}

output "rds_endpoint" {
  value = aws_db_instance.main.endpoint
}