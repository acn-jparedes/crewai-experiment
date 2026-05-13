provider "aws" {
  region = var.aws_region
}

module "vpc" {
  source = "./modules/vpc"
  vpc_cidr = var.vpc_cidr
  public_subnets = var.public_subnets
  private_subnets = var.private_subnets
}

module "rds" {
  source = "./modules/rds"
  instance_class = var.rds_instance_class
  allocated_storage = var.rds_allocated_storage
  engine = var.rds_engine
  engine_version = var.rds_engine_version
  db_name = var.rds_db_name
  username = var.rds_username
  password = var.rds_password
  parameter_group_name = var.rds_parameter_group_name
  skip_final_snapshot = var.rds_skip_final_snapshot
}

module "ecr" {
  source = "./modules/ecr"
  repository_name = var.ecr_repository_name
}

module "ecs_cluster" {
  source = "./modules/ecs_cluster"
  cluster_name = var.ecs_cluster_name
}

module "fargate_service" {
  source = "./modules/fargate_service"
  cluster_name = module.ecs_cluster.cluster_name
  task_definition_json = var.task_definition_json
  service_name = var.fargate_service_name
  desired_count = var.fargate_desired_count
  launch_type = "FARGATE"
  network_configuration = var.network_configuration
}

module "cloudwatch" {
  source = "./modules/cloudwatch"
  metric_namespace = var.cloudwatch_metric_namespace
  metric_name = var.cloudwatch_metric_name
}