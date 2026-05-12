variable "aws_region" {
  description = "The AWS region to deploy the infrastructure"
  type        = string
  default     = "us-west-2"
}

variable "vpc_cidr_block" {
  description = "The CIDR block for the VPC"
  type        = string
  default     = "10.0.0.0/16"
}

variable "db_instance_class" {
  description = "The instance class for the RDS database"
  type        = string
  default     = "db.t3.micro"
}

variable "db_name" {
  description = "The name of the database"
  type        = string
  default     = "fastapi_db_dev"
}

variable "db_username" {
  description = "The username for the database"
  type        = string
  default     = "devadmin"
}

variable "db_password" {
  description = "The password for the database"
  type        = string
  default     = "devpassword"
}

variable "task_definition_json" {
  description = "The JSON for the ECS task definition"
  type        = string
}

variable "cluster_name" {
  description = "The name of the ECS cluster"
  type        = string
  default     = "fastapi-cluster-dev"
}

variable "service_name" {
  description = "The name of the ECS service"
  type        = string
  default     = "fastapi-service-dev"
}

variable "desired_count" {
  description = "The desired count of ECS tasks"
  type        = number
  default     = 1
}

variable "domain_name" {
  description = "The domain name for Route 53"
  type        = string
  default     = "dev.example.com"
}

variable "secret_name" {
  description = "The name of the secret in Secrets Manager"
  type        = string
  default     = "fastapi-secret-dev"
}

variable "secret_value" {
  description = "The value of the secret"
  type        = string
  default     = "devsupersecret"
}