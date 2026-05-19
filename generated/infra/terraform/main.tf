provider "aws" {
  region = var.aws_region
}

module "vpc" {
  source     = "./modules/vpc"
  cidr_block = var.vpc_cidr
}

module "eks" {
  source       = "./modules/eks"
  vpc_id       = module.vpc.vpc_id
  cluster_name = var.eks_cluster_name
}

module "rds" {
  source      = "./modules/rds"
  vpc_id      = module.vpc.vpc_id
  db_name     = var.rds_db_name
  db_username = var.rds_db_username
  db_password = var.rds_db_password
}