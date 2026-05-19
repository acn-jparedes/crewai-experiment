# Architecture Scope Documentation

## Overview

This document outlines the architecture scope for deploying a Python FastAPI application to AWS Elastic Kubernetes Service (EKS) in the us-east-2 region. The application will serve as a REST API with JWT authentication and CRUD operations for a user management system. PostgreSQL will be used as the database, hosted on Amazon RDS. Infrastructure as Code (IaC) will be managed using Terraform, and the CI/CD pipeline will be orchestrated via GitHub Actions. This design will ensure scalability, security, and high availability.

## System Boundaries

### In-Scope Items

1. **Python FastAPI Application:**
   - Development and deployment of the REST API.
   - Implementation of JWT authentication and CRUD operations.

2. **Amazon RDS (PostgreSQL):**
   - Provisioning and management of the PostgreSQL database.
   - Ensuring high availability and durability of data.

3. **AWS Elastic Kubernetes Service (EKS):**
   - Management of Kubernetes clusters.
   - Hosting and running containerized applications.

4. **Amazon Elastic Container Registry (ECR):**
   - Storage and management of Docker container images.
   - Ensuring secure and private image storage.

5. **Infrastructure as Code (IaC):**
   - Provisioning and management of AWS infrastructure using Terraform.
   - Ensuring infrastructure consistency and reproducibility.

6. **CI/CD Pipeline:**
   - Automation of build, test, and deployment processes using GitHub Actions.
   - Scanning Docker images for vulnerabilities using Trivy.

7. **Security and Networking:**
   - Configuration of IAM roles and policies.
   - Implementation of security groups and network policies.
   - Use of OIDC for secure authentication and authorization.

8. **High Availability and Scalability:**
   - Configuration of EKS auto-scaling.
   - Use of RDS read replicas.
   - Deployment of an Application Load Balancer (ALB).

### Out-of-Scope Items

1. **Application Code:**
   - Development of the FastAPI application code is not included in this scope. This document focuses on the architecture and deployment aspects.

2. **Monitoring and Logging:**
   - Implementation of monitoring and logging solutions (e.g., Prometheus, Grafana, ELK stack) is not included in this scope.

3. **User Interface:**
   - Development of a user interface for the application is not included in this scope.

4. **Third-Party Integrations:**
   - Integration with third-party services (e.g., payment gateways, third-party APIs) is not included in this scope.

5. **Disaster Recovery:**
   - Detailed disaster recovery plans and strategies are not included in this scope.

## Major Components and Their Responsibilities

### 1. GitHub Repositories

**Responsibilities:**
- Store source code for the FastAPI application.
- Store CI/CD pipeline definitions (GitHub Actions workflows).

**Interactions:**
- Triggers GitHub Actions workflows on code changes.
- Acts as the source for Docker image builds.

### 2. GitHub Actions

**Responsibilities:**
- Automate build, test, and deployment processes.
- Scan Docker images for vulnerabilities using Trivy.

**Interactions:**
- Interacts with GitHub Repositories to pull the latest code.
- Communicates with AWS services using secrets stored in GitHub.
- Triggers Terraform scripts for IaC.

### 3. Terraform

**Responsibilities:**
- Provision and manage AWS infrastructure.
- Ensure infrastructure consistency and reproducibility.

**Interactions:**
- Configures VPC, EKS cluster, RDS, and ECR.
- Uses GitHub Actions secrets for AWS credentials.
- Orchestrates deployment of Kubernetes resources.

### 4. AWS Elastic Kubernetes Service (EKS)

**Responsibilities:**
- Manage Kubernetes clusters.
- Host and run containerized applications.

**Interactions:**
- Communicates with Amazon ECR for Docker image pulls.
- Interacts with Amazon RDS for database access.
- Uses IAM roles for service authentication.

### 5. Amazon Elastic Container Registry (ECR)

**Responsibilities:**
- Store and manage Docker container images.
- Ensure secure and private image storage.

**Interactions:**
- Receives Docker images from GitHub Actions.
- Provides images to EKS for deployment.

### 6. Amazon RDS (PostgreSQL)

**Responsibilities:**
- Host the PostgreSQL database.
- Ensure high availability and durability of data.

**Interactions:**
- Interacts with EKS pods to handle database connections.
- Uses security groups for network isolation.

### 7. AWS Identity and Access Management (IAM)

**Responsibilities:**
- Manage access to AWS services.
- Enforce least privilege access.

**Interactions:**
- Provides roles and policies for EKS, ECR, and RDS.
- Manages OIDC authentication for GitHub Actions.

### 8. AWS Security Groups and Network Policies

**Responsibilities:**
- Control inbound and outbound traffic.
- Ensure secure communication between components.

**Interactions:**
- Restricts access to RDS and EKS clusters.
- Defines network rules for VPC.

### 9. AWS Route 53 (Optional for DNS)

**Responsibilities:**
- Manage DNS records.
- Provide reliable domain name resolution.

**Interactions:**
- Integrates with EKS ingress controllers for domain mapping.

### 10. OIDC Authentication

**Responsibilities:**
- Authenticate users and services.
- Provide secure token exchange.

**Interactions:**
- Integrates with GitHub Actions for OIDC token issuance.
- Used by EKS to authenticate service accounts.

## Integration Points and Dependencies

1. **GitHub Repositories and GitHub Actions:**
   - GitHub repositories trigger GitHub Actions workflows on code changes.
   - GitHub Actions pull the latest code from GitHub repositories.

2. **GitHub Actions and Terraform:**
   - GitHub Actions trigger Terraform scripts for IaC.
   - Terraform uses GitHub Actions secrets for AWS credentials.

3. **Terraform and AWS Services:**
   - Terraform provisions AWS resources (VPC, EKS, RDS, ECR).
   - Terraform orchestrates deployment of Kubernetes resources.

4. **EKS and ECR:**
   - EKS pulls Docker images from ECR for deployment.
   - ECR receives Docker images from GitHub Actions.

5. **EKS and RDS:**
   - EKS pods interact with RDS for database operations.
   - RDS uses security groups for network isolation.

6. **IAM and AWS Services:**
   - IAM provides roles and policies for EKS, ECR, and RDS.
   - IAM manages OIDC authentication for GitHub Actions.

7. **Security Groups and Network Policies:**
   - Restrict access to RDS and EKS clusters.
   - Define network rules for VPC.

8. **OIDC Authentication and GitHub Actions:**
   - GitHub Actions use OIDC for token issuance.
   - OIDC is used by EKS to authenticate service accounts.

## Performance, Availability, and Security Constraints

### Performance

1. **Horizontal Pod Autoscaling (HPA):**
   - Configure HPA for the FastAPI application to automatically scale the number of pods based on CPU and memory usage.

2. **Caching:**
   - Implement caching strategies (e.g., Redis) to reduce database load and improve response times.

3. **Database Optimization:**
   - Optimize database queries and indexes to ensure fast data retrieval.

### Availability

1. **EKS Auto-Scaling:**
   - Configure EKS to automatically scale the number of worker nodes based on the application's load.

2. **RDS Read Replicas:**
   - Use Amazon RDS read replicas to distribute read traffic and improve database performance.

3. **Load Balancers:**
   - Use AWS Application Load Balancer (ALB) to distribute incoming traffic across multiple pods in the EKS cluster.

4. **Multi-AZ Deployment:**
   - Use Multi-AZ deployment for RDS to ensure high availability and automatic failover.

### Security

1. **IAM Roles and Policies:**
   - Use IAM roles and policies to enforce the principle of least privilege. Ensure that each service has only the permissions it needs.

2. **Network Isolation:**
   - Use security groups and network policies to restrict access to the EKS cluster and RDS database.

3. **Encryption:**
   - Enable encryption at rest for RDS databases.
   - Use HTTPS for all communications between services.

4. **OIDC Authentication:**
   - Use OIDC for secure authentication and authorization.

5. **VPC Configuration:**
   - Configure VPCs to isolate network traffic and ensure secure communication between components.

### Scaling Limits and Assumptions

1. **EKS Scaling Limits:**
   - Assume that the EKS cluster can scale up to the maximum number of worker nodes supported by AWS.

2. **RDS Scaling Limits:**
   - Assume that the RDS database can scale up to the maximum number of read replicas supported by AWS.

3. **Load Balancer Limits:**
   - Assume that the ALB can handle the maximum number of requests per second based on the application's load.

4. **ECR Limits:**
   - Assume that the ECR repository can store the maximum number of Docker images supported by AWS.

5. **GitHub Actions Limits:**
   - Assume that the GitHub Actions workflows can handle the maximum number of concurrent builds and deployments.

### Assumptions

1. **Network Latency:**
   - Assume that network latency between components is within acceptable limits.

2. **Resource Availability:**
   - Assume that all required AWS resources are available in the us-east-2 region.

3. **Compliance Requirements:**
   - Assume that the application complies with all relevant regulatory and compliance requirements.

4. **User Load:**
   - Assume that the application will experience a moderate to high user load, requiring auto-scaling capabilities.

5. **Data Volume:**
   - Assume that the database will handle a moderate to high volume of data, requiring read replicas and optimization.

## Conclusion

This architecture scope document provides a comprehensive overview of the system components, their responsibilities, interactions, technologies, constraints, and boundaries for deploying a Python FastAPI application to AWS EKS. By leveraging GitHub Actions for CI/CD, Terraform for IaC, and AWS services for infrastructure, we ensure that the application is secure, performant, and highly available. The use of OIDC for authentication and encryption for data protection further enhances the security posture of the solution. The design adheres to best practices for scalability, security, and performance, ensuring that the application can meet the demands of modern enterprise applications.