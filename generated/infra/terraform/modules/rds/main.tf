resource "aws_rds_cluster" "this" {
  cluster_identifier      = var.cluster_identifier
  engine                  = "aurora-postgresql"
  engine_version          = "12.6"
  database_name           = var.db_name
  master_username         = var.db_username
  master_password         = var.db_password
  backup_retention_period = 7
  preferred_backup_window = "03:00-04:00"
  db_subnet_group_name    = var.db_subnet_group_name
  vpc_security_group_ids  = [var.security_group_id]
}

resource "aws_rds_cluster_instance" "this" {
  count              = var.instance_count
  identifier         = "${aws_rds_cluster.this.cluster_identifier}-instance-${count.index}"
  cluster_identifier = aws_rds_cluster.this.id
  instance_class     = "db.t3.medium"
}