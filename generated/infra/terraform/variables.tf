variable "region" {
  description = "The AWS region to deploy the infrastructure"
  type        = string
  default     = "us-west-2"
}

variable "vpc_name" {
  description = "The name of the VPC"
  type        = string
}

variable "vpc_cidr" {
  description = "The CIDR block for the VPC"
  type        = string
}

variable "worker_groups" {
  description = "List of worker groups for EKS"
  type        = list(object({
    name       = string
    instance_type = string
    min_size    = number
    max_size    = number
    desired_size = number
  }))
}

variable "rds_instance_class" {
  description = "The instance class for the RDS database"
  type        = string
}

variable "rds_allocated_storage" {
  description = "The allocated storage for the RDS database"
  type        = number
}

variable "rds_engine" {
  description = "The engine type for the RDS database"
  type        = string
}

variable "rds_engine_version" {
  description = "The engine version for the RDS database"
  type        = string
}

variable "rds_username" {
  description = "The username for the RDS database"
  type        = string
}

variable "rds_password" {
  description = "The password for the RDS database"
  type        = string
}

variable "ecr_repository_name" {
  description = "The name of the ECR repository"
  type        = string
}