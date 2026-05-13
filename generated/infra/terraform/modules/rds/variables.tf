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

variable "private_subnets" {
  description = "List of private subnets"
  type        = list(string)
}