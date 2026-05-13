variable "aws_region" {
  description = "The AWS region to deploy resources"
  type        = string
}

variable "vpc_cidr" {
  description = "The CIDR block for the VPC"
  type        = string
}

variable "public_subnets" {
  description = "List of public subnets"
  type        = list(string)
}

variable "private_subnets" {
  description = "List of private subnets"
  type        = list(string)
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

variable "rds_db_name" {
  description = "The database name for the RDS database"
  type        = string
}

variable "rds_username" {
  description = "The username for the RDS database"
  type        = string
}

variable "rds_password" {
  description = "The password for the RDS database"
  type        = string
  sensitive   = true
}

variable "rds_parameter_group_name" {
  description = "The parameter group name for the RDS database"
  type        = string
}

variable "rds_skip_final_snapshot" {
  description = "Whether to skip the final snapshot of the RDS database"
  type        = bool
}

variable "ecr_repository_name" {
  description = "The name of the ECR repository"
  type        = string
}

variable "ecs_cluster_name" {
  description = "The name of the ECS cluster"
  type        = string
}

variable "task_definition_json" {
  description = "The JSON definition of the task"
  type        = string
}

variable "fargate_service_name" {
  description = "The name of the Fargate service"
  type        = string
}

variable "fargate_desired_count" {
  description = "The desired count of Fargate tasks"
  type        = number
}

variable "network_configuration" {
  description = "The network configuration for the Fargate service"
  type        = any
}

variable "cloudwatch_metric_namespace" {
  description = "The CloudWatch metric namespace"
  type        = string
}

variable "cloudwatch_metric_name" {
  description = "The CloudWatch metric name"
  type        = string
}