output "vpc_id" {
  description = "The ID of the VPC"
  value       = module.vpc.vpc_id
}

output "eks_cluster_arn" {
  description = "The ARN of the EKS cluster"
  value       = module.eks.cluster_arn
}

output "eks_cluster_id" {
  description = "The ID of the EKS cluster"
  value       = module.eks.cluster_id
}

output "eks_cluster_name" {
  description = "The name of the EKS cluster"
  value       = module.eks.cluster_name
}

output "eks_oidc_issuer_url" {
  description = "The OIDC issuer URL for the EKS cluster"
  value       = module.eks.oidc_issuer_url
}

output "rds_endpoint" {
  description = "The endpoint of the RDS database"
  value       = module.rds.endpoint
}

output "ecr_repository_uri" {
  description = "The URI of the ECR repository"
  value       = module.ecr.repository_uri
}