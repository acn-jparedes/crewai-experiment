provider "aws" {
  region = var.region
}

module "vpc" {
  source = "./modules/vpc"
  name   = var.vpc_name
  cidr   = var.vpc_cidr
}

module "eks" {
  source = "./modules/eks"
  vpc_id = module.vpc.vpc_id
  subnet_ids = module.vpc.private_subnet_ids
  worker_groups = var.worker_groups
}

module "rds" {
  source = "./modules/rds"
  vpc_id      = module.vpc.vpc_id
  subnet_ids  = module.vpc.private_subnet_ids
  instance_class = var.rds_instance_class
  allocated_storage = var.rds_allocated_storage
  engine = var.rds_engine
  engine_version = var.rds_engine_version
  username = var.rds_username
  password = var.rds_password
}

module "ecr" {
  source = "./modules/ecr"
  repository_name = var.ecr_repository_name
}

module "iam" {
  source = "./modules/iam"
  eks_cluster_arn = module.eks.cluster_arn
  eks_cluster_id = module.eks.cluster_id
  eks_cluster_name = module.eks.cluster_name
  eks_oidc_issuer_url = module.eks.oidc_issuer_url
  vpc_id = module.vpc.vpc_id
}