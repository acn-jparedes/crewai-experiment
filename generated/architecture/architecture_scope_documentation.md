## Detailed Architecture Scope Documentation

### Introduction

This document provides a comprehensive scope definition for the architecture design of deploying a Python FastAPI application to Amazon Elastic Kubernetes Service (EKS) in the `us-east-2` region. The architecture leverages user-selected technology preferences, including GitHub Actions for CI/CD, Terraform for Infrastructure as Code (IaC), and AWS-native services wherever applicable. The application is a REST API with JWT authentication and CRUD operations for a user management system, utilizing PostgreSQL on Amazon RDS as the database.

### System Boundaries

#### In-Scope Items
- **CI/CD Pipeline**:
  - Automated build, test, and deployment processes.
  - Docker image vulnerability scanning.
  - Deployment to EKS using kubectl.
- **Infrastructure as Code (IaC)**:
  - Provisioning and management of AWS infrastructure.
  - Creation of VPC, EKS cluster, RDS instance, and ECR repository.
- **Container Orchestration**:
  - Management of containerized applications.
  - Scheduling and running Docker containers.
- **Database Management**:
  - Managed relational database service.
  - Handling CRUD operations for the user management system.
- **Security and Access Management**:
  - Managing access to AWS services.
  - Defining roles and policies for different components.
  - OIDC authentication for EKS.
- **Networking**:
  - Providing a logically isolated network environment.
  - Ensuring secure communication between components.

#### Out-of-Scope Items
- **Application Code**:
  - Implementation of the FastAPI application.
  - Business logic for user management.
- **Terraform Scripts and GitHub Actions Workflows**:
  - Specific configuration files and scripts.
- **User Interface (UI)**:
  - Frontend components and user interfaces.
- **Monitoring and Logging**:
  - Detailed setup of monitoring and logging solutions.
- **Third-Party Services**:
  - Integration with external services not managed by AWS.

### Major Components and Their Responsibilities

#### 1. **GitHub Actions**
- **Responsibilities**:
  - Automate the build, test, and deployment processes.
  - Scan Docker images for vulnerabilities using Trivy.
  - Deploy applications to EKS clusters using kubectl.
- **Interactions**:
  - Triggers Terraform scripts for infrastructure provisioning.
  - Pushes Docker images to ECR.
  - Uses OIDC for authenticating with EKS.

#### 2. **Terraform**
- **Responsibilities**:
  - Provision and manage AWS infrastructure.
  - Create VPC, EKS cluster, RDS instance, and ECR repository.
- **Interactions**:
  - Called by GitHub Actions workflows.
  - Manages networking components, security groups, and IAM roles.

#### 3. **Amazon Elastic Kubernetes Service (EKS)**
- **Responsibilities**:
  - Orchestrate and manage containerized applications.
  - Schedule and run Docker containers.
- **Interactions**:
  - Communicates with ECR to pull Docker images.
  - Uses IAM roles for authentication.
  - Deploys applications using manifests defined in GitHub Actions.

#### 4. **Amazon Elastic Container Registry (ECR)**
- **Responsibilities**:
  - Store and manage Docker container images.
- **Interactions**:
  - Receives Docker images from GitHub Actions.
  - Provides images to EKS for deployment.

#### 5. **Amazon RDS (PostgreSQL)**
- **Responsibilities**:
  - Provide a managed relational database service.
  - Handle CRUD operations for the user management system.
- **Interactions**:
  - Communicates with the FastAPI application over the VPC network.
  - Managed and provisioned by Terraform.

#### 6. **AWS Identity and Access Management (IAM)**
- **Responsibilities**:
  - Manage access to AWS services.
  - Define roles and policies for different components.
- **Interactions**:
  - Provides roles for GitHub Actions to interact with other AWS services.
  - Assigns necessary permissions to EKS and RDS.

#### 7. **Amazon Virtual Private Cloud (VPC)**
- **Responsibilities**:
  - Provide a logically isolated network environment.
  - Ensure secure communication between components.
- **Interactions**:
  - Hosts EKS clusters, RDS instances, and other AWS resources.
  - Configured by Terraform to include subnets, security groups, and route tables.

#### 8. **AWS Security Token Service (STS)**
- **Responsibilities**:
  - Facilitate OIDC authentication for EKS.
- **Interactions**:
  - Used by GitHub Actions to assume roles for deploying to EKS.

### Integration Points and Dependencies

- **GitHub Actions and Terraform**:
  - GitHub Actions workflows trigger Terraform scripts to provision infrastructure.
- **Terraform and AWS Services**:
  - Terraform manages the creation and configuration of VPC, EKS, RDS, and ECR.
- **GitHub Actions and ECR**:
  - GitHub Actions pushes Docker images to ECR.
- **EKS and ECR**:
  - EKS pulls Docker images from ECR for deployment.
- **FastAPI Application and RDS**:
  - The application communicates with the RDS instance over the VPC network.
- **IAM and AWS Services**:
  - IAM roles and policies are used to manage access to AWS services.

### Performance, Availability, and Security Constraints

#### Performance
- **RDS Performance**:
  - Amazon RDS provides various instance types and storage options to ensure optimal performance for the database.
- **EKS Node Types**:
  - EKS nodes can be selected based on performance requirements. For example, using `m5.large` or `c5.large` instances can provide a good balance of compute and memory resources.
- **Load Balancing**:
  - An Application Load Balancer (ALB) can be used in front of the EKS cluster to distribute incoming traffic evenly across pods.

#### Availability
- **EKS Auto-Scaling**:
  - EKS clusters can be auto-scaled based on the number of running pods. This ensures that the application can handle varying loads without manual intervention.
- **RDS Multi-AZ**:
  - RDS instances can be configured with Multi-AZ deployments to ensure high availability.
- **ECR Global Availability**:
  - ECR is a globally available service, ensuring that Docker images are always accessible.
- **VPC Network Redundancy**:
  - The VPC is designed with multiple subnets across availability zones to ensure network redundancy.

#### Security
- **IAM Roles and Policies**:
  - IAM roles and policies are used to restrict access to AWS resources. Each component is assigned the minimum necessary permissions.
- **VPC Security Groups**:
  - Security groups are configured to allow only necessary traffic between components. For example, only EKS nodes can communicate with the RDS instance.
- **OIDC Authentication**:
  - Using OIDC via GitHub Actions eliminates the need for static keys, enhancing security by reducing the risk of key exposure.
- **Trivy Scans**:
  - Docker images are scanned for vulnerabilities using Trivy during the CI/CD pipeline, ensuring that only secure images are deployed.

### Scaling Limits and Assumptions

#### Scaling Limits
- **EKS Node Limits**:
  - EKS clusters can be scaled up to a maximum of 100 nodes per cluster in the `us-east-2` region.
- **RDS Scaling Limits**:
  - RDS instances can be scaled up to a maximum of 15 read replicas per instance.
- **ECR Limits**:
  - ECR repositories can store up to 1000 images per region.

#### Assumptions
- **Network Latency**:
  - Assumes minimal network latency within the `us-east-2` region.
- **Resource Availability**:
  - Assumes that necessary AWS resources are available and can be provisioned within the specified region.
- **Compliance**:
  - Assumes compliance with relevant data protection and security regulations.

### Conclusion

This architecture scope document provides a comprehensive overview of the system components, their responsibilities, interactions, technologies, constraints, and boundaries for deploying a Python FastAPI application on AWS EKS. By leveraging user-selected technology preferences and AWS-native services, the architecture ensures scalability, security, and performance. The use of GitHub Actions for CI/CD, Terraform for IaC, and Amazon RDS for the database ensures a robust and resilient deployment. The architecture is designed to meet the requirements for a user management system with JWT authentication and CRUD operations, providing a solid foundation for further development and scaling.