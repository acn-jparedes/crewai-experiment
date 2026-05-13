locals {
  vpc_cidr = var.vpc_cidr
  public_subnets = var.public_subnets
  private_subnets = var.private_subnets
  rds_instance_class = var.rds_instance_class
  rds_allocated_storage = var.rds_allocated_storage
  rds_engine = var.rds_engine
  rds_engine_version = var.rds_engine_version
  rds_db_name = var.rds_db_name
  rds_username = var.rds_username
  rds_password = var.rds_password
  rds_parameter_group_name = var.rds_parameter_group_name
  rds_skip_final_snapshot = var.rds_skip_final_snapshot
  ecr_repository_name = var.ecr_repository_name
  ecs_cluster_name = var.ecs_cluster_name
  task_definition_json = var.task_definition_json
  fargate_service_name = var.fargate_service_name
  fargate_desired_count = var.fargate_desired_count
  network_configuration = var.network_configuration
  cloudwatch_metric_namespace = var.cloudwatch_metric_namespace
  cloudwatch_metric_name = var.cloudwatch_metric_name
}