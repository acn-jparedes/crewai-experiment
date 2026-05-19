provider "aws" {
  region = var.region
}

module "vpc" {
  source = "./modules/vpc"
  cidr = var.vpc_cidr
}

module "eks" {
  source = "./modules/eks"
  vpc_id = module.vpc.vpc_id
  subnet_ids = module.vpc.subnet_ids
  cluster_name = var.eks_cluster_name
}

module "rds" {
  source = "./modules/rds"
  vpc_id = module.vpc.vpc_id
  subnet_ids = module.vpc.subnet_ids
  db_name = var.db_name
  db_username = var.db_username
  db_password = var.db_password
}

module "ecr" {
  source = "./modules/ecr"
  repository_name = var.ecr_repository_name
}

module "iam" {
  source = "./modules/iam"
  eks_cluster_name = var.eks_cluster_name
}

output "eks_cluster_endpoint" {
  value = module.eks.cluster_endpoint
}

output "rds_endpoint" {
  value = module.rds.db_endpoint
}