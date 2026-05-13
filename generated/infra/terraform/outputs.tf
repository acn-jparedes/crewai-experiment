output "vpc_id" {
  description = "The ID of the VPC"
  value       = module.vpc.vpc_id
}

output "rds_endpoint" {
  description = "The endpoint of the RDS database"
  value       = module.rds.rds_endpoint
}

output "ecs_cluster_name" {
  description = "The name of the ECS cluster"
  value       = module.ecs_cluster.cluster_name
}

output "fargate_service_name" {
  description = "The name of the Fargate service"
  value       = module.fargate_service.service_name
}