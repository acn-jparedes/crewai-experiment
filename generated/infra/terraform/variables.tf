variable "aws_region" {
  description = "The AWS region to deploy resources"
  default     = "us-east-2"
}

variable "vpc_cidr" {
  description = "The CIDR block for the VPC"
  default     = "10.0.0.0/16"
}

variable "eks_cluster_name" {
  description = "The name of the EKS cluster"
  default     = "eks-cluster"
}

variable "rds_db_name" {
  description = "The name of the RDS database"
  default     = "user_management_db"
}

variable "rds_db_username" {
  description = "The username for the RDS database"
  default     = "admin"
}

variable "rds_db_password" {
  description = "The password for the RDS database"
  default     = "password"
}