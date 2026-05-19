variable "name" {
  description = "The name of the RDS instance"
  type        = string
}

variable "subnet_ids" {
  description = "The list of subnet IDs"
  type        = list(string)
}

variable "instance_class" {
  description = "The instance class for the RDS database"
  type        = string
}

variable "allocated_storage" {
  description = "The allocated storage for the RDS database"
  type        = number
}

variable "engine" {
  description = "The engine type for the RDS database"
  type        = string
}

variable "engine_version" {
  description = "The engine version for the RDS database"
  type        = string
}

variable "username" {
  description = "The username for the RDS database"
  type        = string
}

variable "password" {
  description = "The password for the RDS database"
  type        = string
}