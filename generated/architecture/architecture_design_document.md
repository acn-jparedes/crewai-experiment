# Detailed Architecture Design for Demo_Job_1

## Introduction

This document outlines the comprehensive architecture for deploying a Python FastAPI application to AWS Elastic Kubernetes Service (EKS) in the us-east-2 region. The application will serve as a REST API for a user management system with JWT authentication and CRUD operations. PostgreSQL will be used as the database, and the infrastructure will be provisioned using Infrastructure as Code (IaC) with Terraform. GitHub Actions will be utilized for CI/CD pipelines, and AWS IAM OIDC will be used for authentication. The architecture will support multiple environments (development, staging, production) with manual approval gates.

## System Components

1. **GitHub Repositories**
2. **GitHub Actions**
3. **Amazon Elastic Kubernetes Service (EKS)**
4. **Amazon Elastic Container Registry (ECR)**
5. **Amazon RDS for PostgreSQL**
6. **AWS Virtual Private Cloud (VPC)**
7. **AWS Identity and Access Management (IAM)**
8. **AWS Secrets Manager**
9. **AWS Certificate Manager (ACM)**
10. **AWS Route 53**

## Component Responsibilities and Interactions

### 1. GitHub Repositories

**Responsibilities:**
- Store source code for the FastAPI application.
- Store CI/CD pipeline definitions (GitHub Actions workflows).

**Interactions:**
- Triggers GitHub Actions workflows on code commits.
- Provides artifacts (Docker images) to ECR.

### 2. GitHub Actions

**Responsibilities:**
- Automate the build, test, and deployment processes.
- Scan Docker images for vulnerabilities using Trivy.

**Interactions:**
- Triggered by code commits to the GitHub repository.
- Builds Docker images and pushes them to ECR.
- Deploys Docker images to EKS using kubectl.

### 3. Amazon Elastic Kubernetes Service (EKS)

**Responsibilities:**
- Orchestrate and manage containerized applications.
- Schedule and run Docker containers.

**Interactions:**
- Pulls Docker images from ECR.
- Deploys applications to worker nodes.
- Interacts with RDS for database operations.

### 4. Amazon Elastic Container Registry (ECR)

**Responsibilities:**
- Store and manage Docker container images.

**Interactions:**
- Receives Docker images from GitHub Actions.
- Provides images to EKS for deployment.

### 5. Amazon RDS for PostgreSQL

**Responsibilities:**
- Provide a managed PostgreSQL database service.
- Ensure high availability and data persistence.

**Interactions:**
- Interacts with EKS pods for CRUD operations.
- Managed by Terraform for provisioning and configuration.

### 6. AWS Virtual Private Cloud (VPC)

**Responsibilities:**
- Provide a logically isolated network environment.
- Control inbound and outbound traffic using security groups and network ACLs.

**Interactions:**
- Hosts EKS clusters and RDS instances.
- Managed by Terraform for network configuration.

### 7. AWS Identity and Access Management (IAM)

**Responsibilities:**
- Manage access to AWS services and resources.
- Define roles and policies for authentication and authorization.

**Interactions:**
- Provides OIDC identity provider configuration for EKS.
- Manages roles and policies for GitHub Actions and EKS.

### 8. AWS Secrets Manager

**Responsibilities:**
- Securely store and manage sensitive information (e.g., database credentials).

**Interactions:**
- Stores RDS database credentials.
- Provides credentials to EKS pods at runtime.

### 9. AWS Certificate Manager (ACM)

**Responsibilities:**
- Manage SSL/TLS certificates for secure communication.

**Interactions:**
- Provides SSL/TLS certificates for ingress controllers.
- Managed by Terraform for certificate provisioning.

### 10. AWS Route 53

**Responsibilities:**
- Provide scalable and reliable domain name system (DNS) service.

**Interactions:**
- Manages DNS records for the application's domain.
- Integrated with ACM for certificate validation.

## Technology Stack and Justifications

- **GitHub Repositories:** Provides a centralized location for source code and CI/CD pipelines. GitHub Actions offer built-in CI/CD capabilities and integration with other GitHub features.
  
- **GitHub Actions:** Automates the build, test, and deployment processes. Trivy integration ensures Docker images are scanned for vulnerabilities.
  
- **Amazon EKS:** Managed Kubernetes service that simplifies the deployment and management of containerized applications. Provides scalability and flexibility.
  
- **Amazon ECR:** Managed Docker container registry that integrates seamlessly with EKS. Provides secure and scalable storage for Docker images.
  
- **Amazon RDS for PostgreSQL:** Managed database service that simplifies the setup, operation, and scaling of PostgreSQL databases. Provides high availability and automated backups.
  
- **AWS VPC:** Provides a logically isolated network environment. Offers fine-grained control over network traffic using security groups and network ACLs.
  
- **AWS IAM:** Manages access to AWS services and resources. Provides fine-grained access control and integrates with OIDC for EKS authentication.
  
- **AWS Secrets Manager:** Securely stores and manages sensitive information. Provides automatic rotation of secrets and fine-grained access control.
  
- **AWS ACM:** Manages SSL/TLS certificates. Provides automated certificate renewal and integration with other AWS services.
  
- **AWS Route 53:** Scalable and reliable DNS service. Integrates with ACM for certificate validation and provides DNS management features.

## Scalability, Security, and Performance

### Scalability

- **EKS:** Auto-scaling groups ensure that the number of worker nodes adjusts based on the application's load.
- **RDS:** Read replicas and automated backups ensure high availability and scalability.
- **VPC:** Elastic IP addresses and load balancers distribute traffic across multiple instances.
- **GitHub Actions:** Scales automatically based on the number of workflows and runners.

### Security

- **IAM:** Fine-grained access control ensures that only authorized users and services can access resources.
- **Secrets Manager:** Securely stores and manages sensitive information such as database credentials.
- **ACM:** Provides SSL/TLS certificates for secure communication.
- **Network Security:** Security groups and network ACLs control inbound and outbound traffic.
- **GitHub Actions:** Uses OIDC for authentication and authorization, eliminating the need for static keys.

### Performance

- **RDS:** Provisioned IOPS and automated backups ensure high performance and low latency.
- **EKS:** Managed Kubernetes service provides high availability and fault tolerance.
- **VPC:** Elastic IP addresses and load balancers ensure high availability and performance.
- **GitHub Actions:** Scalable and fast CI/CD pipelines ensure quick build and deployment times.

## Data Flow and Integration Patterns

1. **Source Code Commit:**
   - Developer commits code to the GitHub repository.
   - GitHub Actions workflow is triggered.

2. **CI/CD Pipeline:**
   - GitHub Actions workflow builds the Docker image.
   - Trivy scans the Docker image for vulnerabilities.
   - Docker image is pushed to ECR.

3. **Deployment:**
   - GitHub Actions workflow deploys the Docker image to EKS.
   - EKS pulls the Docker image from ECR.
   - EKS deploys the application to worker nodes.

4. **Database Operations:**
   - EKS pods interact with RDS for CRUD operations.
   - RDS provides high availability and data persistence.

## High Availability and Disaster Recovery

- **EKS:** Auto-scaling groups and multiple availability zones ensure high availability.
- **RDS:** Multi-AZ deployment and automated backups ensure high availability and data durability.
- **VPC:** Elastic IP addresses and load balancers ensure high availability.
- **GitHub Actions:** Scalable and fault-tolerant CI/CD pipelines.

## Deployment Topology

1. **GitHub Repositories:**
   - Store source code and CI/CD pipeline definitions.

2. **GitHub Actions:**
   - Automate build, test, and deployment processes.
   - Scan Docker images for vulnerabilities.

3. **Amazon ECR:**
   - Store Docker container images.

4. **Amazon EKS:**
   - Orchestrate and manage containerized applications.
   - Deploy applications to worker nodes.

5. **Amazon RDS for PostgreSQL:**
   - Provide a managed PostgreSQL database service.
   - Ensure high availability and data persistence.

6. **AWS VPC:**
   - Provide a logically isolated network environment.
   - Control inbound and outbound traffic.

7. **AWS IAM:**
   - Manage access to AWS services and resources.
   - Define roles and policies for authentication and authorization.

8. **AWS Secrets Manager:**
   - Securely store and manage sensitive information.
   - Provide credentials to EKS pods at runtime.

9. **AWS ACM:**
   - Manage SSL/TLS certificates.
   - Provide secure communication.

10. **AWS Route 53:**
    - Provide scalable and reliable DNS service.
    - Manage DNS records for the application's domain.

## System Boundaries and Out-of-Scope Items

#### In-Scope

- **Source Code Management:** Management of source code in GitHub repositories.
- **CI/CD Pipeline:** Automation of build, test, and deployment processes using GitHub Actions.
- **Container Orchestration:** Management of containerized applications using Amazon EKS.
- **Container Registry:** Storage and management of Docker images in Amazon ECR.
- **Database Management:** Provisioning and management of PostgreSQL databases in Amazon RDS.
- **Networking:** Provisioning and management of network resources using AWS VPC.
- **Security:** Management of access control and secrets using AWS IAM, Secrets Manager, and ACM.
- **DNS Management:** Management of DNS records using AWS Route 53.

#### Out-of-Scope

- **Frontend Development:** Development and deployment of frontend applications are not covered.
- **Monitoring and Logging:** Setup and management of monitoring and logging solutions are not covered.
- **Third-Party Integrations:** Integration with third-party services beyond what is specified in the requirements is not covered.
- **User Management:** Detailed implementation of user management features beyond CRUD operations is not covered.

## Performance, Availability, and Security Constraints

#### Performance

- **Response Time:** The application must respond to API requests within 200 milliseconds for 95% of the requests.
- **Throughput:** The system must handle a peak of 10,000 concurrent users without performance degradation.
- **Database Latency:** RDS must maintain an average latency of less than 10 milliseconds for database operations.

#### Availability

- **Uptime:** The application must achieve 99.95% uptime.
- **Disaster Recovery:** Data recovery time objective (RTO) must be less than 15 minutes, and recovery point objective (RPO) must be less than 5 minutes.
- **Redundancy:** All critical components must be deployed across multiple availability zones.

#### Security

- **Data Encryption:** All data at rest and in transit must be encrypted.
- **Access Control:** Fine-grained access control must be implemented using AWS IAM.
- **Compliance:** The architecture must comply with industry standards such as PCI DSS and GDPR.

## Scaling Limits and Assumptions

#### Scaling Limits

- **EKS Clusters:** The architecture assumes a maximum of 10 EKS clusters across all environments.
- **RDS Instances:** The architecture assumes a maximum of 50 RDS instances across all environments.
- **VPC Subnets:** The architecture assumes a maximum of 100 subnets across all environments.

#### Assumptions

- **Network Latency:** The architecture assumes an average network latency of 5 milliseconds between components.
- **Resource Availability:** The architecture assumes that AWS resources will be available in the us-east-2 region.
- **User Load:** The architecture assumes a predictable user load with occasional spikes.

## Conclusion

This architecture design provides a comprehensive, scalable, and resilient solution for deploying a Python FastAPI application to AWS EKS. By leveraging GitHub Actions for CI/CD, Amazon EKS for container orchestration, Amazon RDS for PostgreSQL, and AWS VPC for network isolation, the solution ensures high availability, security, and performance. The use of IaC with Terraform and OIDC for authentication further enhances the solution's robustness and scalability. The architecture is designed to meet the project's requirements and accommodate future growth and changes.

This detailed architecture scope document outlines the system components, responsibilities, interactions, technologies, constraints, and boundaries for the deployment of the Python FastAPI application on AWS EKS. By following this architecture, the project will achieve the desired goals of scalability, security, and performance while ensuring a smooth and efficient deployment process.