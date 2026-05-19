variable "region" {
  description = "The AWS region to deploy resources"
  default = "us-east-2"
}

variable "vpc_cidr" {
  description = "The CIDR block for the VPC"
  default = "10.0.0.0/16"
}

variable "eks_cluster_name" {
  description = "The name of the EKS cluster"
  default = "demo-eks-cluster"
}

variable "db_name" {
  description = "The name of the RDS database"
  default = "demodb"
}

variable "db_username" {
  description = "The username for the RDS database"
  default = "demouser"
}

variable "db_password" {
  description = "The password for the RDS database"
  default = "demopassword"
}

variable "ecr_repository_name" {
  description = "The name of the ECR repository"
  default = "demo-ecr-repo"
}