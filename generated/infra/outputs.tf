output "vpc_id" {
  description = "The ID of the VPC"
  value       = module.vpc.vpc_id
}

output "rds_endpoint" {
  description = "The endpoint of the RDS database"
  value       = module.rds.db_endpoint
}

output "fargate_service_name" {
  description = "The name of the Fargate service"
  value       = module.fargate.service_name
}

output "load_balancer_dns_name" {
  description = "The DNS name of the load balancer"
  value       = module.load_balancer.lb_dns_name
}

output "route53_record_id" {
  description = "The ID of the Route 53 record"
  value       = module.route53.record_id
}