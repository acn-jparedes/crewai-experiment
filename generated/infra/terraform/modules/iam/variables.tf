variable "eks_cluster_arn" {
  description = "The ARN of the EKS cluster"
  type        = string
}

variable "eks_cluster_id" {
  description = "The ID of the EKS cluster"
  type        = string
}

variable "eks_cluster_name" {
  description = "The name of the EKS cluster"
  type        = string
}

variable "eks_oidc_issuer_url" {
  description = "The OIDC issuer URL for the EKS cluster"
  type        = string
}

variable "vpc_id" {
  description = "The ID of the VPC"
  type        = string
}