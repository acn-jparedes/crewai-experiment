provider "aws" {
  region = var.aws_region
}

module "vpc" {
  source = "./modules/vpc"
  cidr_block = var.vpc_cidr_block
}

module "rds" {
  source = "./modules/rds"
  db_instance_class = var.db_instance_class
  db_name           = var.db_name
  db_username       = var.db_username
  db_password       = var.db_password
  vpc_security_group_ids = module.vpc.db_sg_ids
  subnet_ids        = module.vpc.subnet_ids
}

module "fargate" {
  source = "./modules/fargate"
  task_definition_json = var.task_definition_json
  cluster_name        = var.cluster_name
  service_name        = var.service_name
  desired_count       = var.desired_count
  subnet_ids          = module.vpc.subnet_ids
  security_group_ids  = module.vpc.app_sg_ids
}

module "load_balancer" {
  source = "./modules/load_balancer"
  subnet_ids = module.vpc.subnet_ids
  security_group_ids = module.vpc.app_sg_ids
  target_group_name = module.fargate.target_group_name
}

module "route53" {
  source = "./modules/route53"
  domain_name = var.domain_name
  hosted_zone_id = module.load_balancer.hosted_zone_id
  lb_dns_name = module.load_balancer.lb_dns_name
}

module "secrets_manager" {
  source = "./modules/secrets_manager"
  secret_name = var.secret_name
  secret_value = var.secret_value
}

module "cloudwatch" {
  source = "./modules/cloudwatch"
  cluster_name = module.fargate.cluster_name
  service_name = module.fargate.service_name
}