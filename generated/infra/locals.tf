locals {
  vpc_cidr_block = var.vpc_cidr_block
  db_instance_class = var.db_instance_class
  db_name = var.db_name
  db_username = var.db_username
  db_password = var.db_password
  task_definition_json = var.task_definition_json
  cluster_name = var.cluster_name
  service_name = var.service_name
  desired_count = var.desired_count
  domain_name = var.domain_name
  secret_name = var.secret_name
  secret_value = var.secret_value
}