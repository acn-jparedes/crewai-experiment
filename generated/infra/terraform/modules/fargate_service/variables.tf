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