## Detailed Architecture Design for Deploying a Python FastAPI Application on AWS EKS

### Introduction

This document provides a comprehensive architecture design for deploying a Python FastAPI application to Amazon Elastic Kubernetes Service (EKS) in the `us-east-2` region. The architecture leverages user-selected technology preferences, including GitHub Actions for CI/CD, Terraform for Infrastructure as Code (IaC), and AWS-native services wherever applicable. The application is a REST API with JWT authentication and CRUD operations for a user management system, utilizing PostgreSQL on Amazon RDS as the database.

### Major System Components

1. **GitHub Actions**: For CI/CD pipelines.
2. **Terraform**: For Infrastructure as Code.
3. **Amazon Elastic Kubernetes Service (EKS)**: For container orchestration.
4. **Amazon Elastic Container Registry (ECR)**: For storing Docker images.
5. **Amazon RDS (PostgreSQL)**: For the database.
6. **AWS Identity and Access Management (IAM)**: For managing access and security.
7. **Amazon Virtual Private Cloud (VPC)**: For network isolation and security.
8. **AWS Security Token Service (STS)**: For OIDC authentication.

### Component Responsibilities and Interactions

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

#### 3. **Amazon EKS**
- **Responsibilities**:
  - Orchestrate and manage containerized applications.
  - Schedule and run Docker containers.
- **Interactions**:
  - Communicates with ECR to pull Docker images.
  - Uses IAM roles for authentication.
  - Deploys applications using manifests defined in GitHub Actions.

#### 4. **Amazon ECR**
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

#### 6. **AWS IAM**
- **Responsibilities**:
  - Manage access to AWS services.
  - Define roles and policies for different components.
- **Interactions**:
  - Provides roles for GitHub Actions to interact with other AWS services.
  - Assigns necessary permissions to EKS and RDS.

#### 7. **Amazon VPC**
- **Responsibilities**:
  - Provide a logically isolated network environment.
  - Ensure secure communication between components.
- **Interactions**:
  - Hosts EKS clusters, RDS instances, and other AWS resources.
  - Configured by Terraform to include subnets, security groups, and route tables.

#### 8. **AWS STS**
- **Responsibilities**:
  - Facilitate OIDC authentication for EKS.
- **Interactions**:
  - Used by GitHub Actions to assume roles for deploying to EKS.

### Technology Stack Recommendations and Justifications

- **GitHub Actions**: Chosen for its robust CI/CD capabilities and seamless integration with GitHub repositories. It allows for automation of build, test, and deployment processes.
  
- **Terraform**: Selected for its declarative approach to managing infrastructure. Terraform ensures that infrastructure provisioning is consistent and repeatable, reducing the risk of configuration drift.

- **Amazon EKS**: Preferred for its managed Kubernetes service, which simplifies the operational complexity of running Kubernetes clusters. EKS integrates well with other AWS services, providing a seamless experience.

- **Amazon ECR**: Chosen for its managed Docker container registry, which simplifies the process of storing and retrieving Docker images. ECR integrates well with EKS, ensuring smooth image pulling during deployments.

- **Amazon RDS (PostgreSQL)**: Selected for its managed database service, which reduces the operational burden of managing a relational database. RDS provides scalability, high availability, and automated backups.

- **AWS IAM**: Utilized for managing access and permissions to AWS resources. IAM ensures that each component has the minimum necessary permissions, adhering to the principle of least privilege.

- **Amazon VPC**: Chosen for its network isolation and security features. VPC allows for the creation of a logically isolated environment, ensuring secure communication between components.

- **AWS STS**: Used for enabling OIDC authentication with EKS. STS provides a secure way to assume roles, which is essential for integrating GitHub Actions with EKS.

### Scalability, Security, and Performance Strategies

#### Scalability
- **EKS**: EKS clusters can be auto-scaled based on the number of running pods. This ensures that the application can handle varying loads without manual intervention.
- **RDS**: Amazon RDS supports read replicas and automated scaling. This allows the database to handle increased read traffic and ensure high availability.
- **ECR**: ECR is a globally available service, ensuring that Docker images are always accessible.
- **VPC**: The VPC is designed with multiple subnets across availability zones to ensure network redundancy.

#### Security
- **IAM Roles and Policies**: IAM roles and policies are used to restrict access to AWS resources. Each component is assigned the minimum necessary permissions.
- **VPC Security Groups**: Security groups are configured to allow only necessary traffic between components. For example, only EKS nodes can communicate with the RDS instance.
- **OIDC Authentication**: Using OIDC via GitHub Actions eliminates the need for static keys, enhancing security by reducing the risk of key exposure.
- **Trivy Scans**: Docker images are scanned for vulnerabilities using Trivy during the CI/CD pipeline, ensuring that only secure images are deployed.

#### Performance
- **RDS Performance**: Amazon RDS provides various instance types and storage options to ensure optimal performance for the database.
- **EKS Node Types**: EKS nodes can be selected based on performance requirements. For example, using `m5.large` or `c5.large` instances can provide a good balance of compute and memory resources.
- **Load Balancing**: An Application Load Balancer (ALB) can be used in front of the EKS cluster to distribute incoming traffic evenly across pods.

### Data Flow and Integration Patterns

1. **CI/CD Pipeline**:
   - **Build**: GitHub Actions triggers a build process that compiles the FastAPI application and creates a Docker image.
   - **Test**: Unit tests and integration tests are run to ensure the application functions correctly.
   - **Scan**: The Docker image is scanned for vulnerabilities using Trivy.
   - **Push**: The Docker image is pushed to ECR.
   - **Deploy**: GitHub Actions uses kubectl to deploy the Docker image to the EKS cluster.

2. **Application Deployment**:
   - The FastAPI application is deployed as a set of Kubernetes pods within the EKS cluster.
   - The application communicates with the PostgreSQL database over the VPC network.
   - JWT authentication is handled by the FastAPI application, which validates tokens and authorizes requests.

3. **Database Interaction**:
   - The FastAPI application makes CRUD operations to the PostgreSQL database.
   - RDS handles data storage, replication, and backups.

### High Availability and Disaster Recovery (HA/DR)

- **EKS**: EKS clusters can be configured with multiple availability zones to ensure high availability. This allows the cluster to continue operating even if one availability zone fails.
- **RDS**: RDS instances can be configured with Multi-AZ deployments to ensure high availability and automated failover.
- **ECR**: ECR is a globally available service, ensuring that Docker images are always accessible.
- **VPC**: The VPC is designed with multiple subnets across availability zones to ensure network redundancy.

### Deployment Topology

1. **GitHub Repository**:
   - Contains the FastAPI application code, Terraform scripts, and GitHub Actions workflows.

2. **CI/CD Pipeline**:
   - **Build/Test/Push**: GitHub Actions workflow that builds the Docker image, runs tests, scans for vulnerabilities, and pushes the image to ECR.
   - **Deployment**: GitHub Actions workflow that deploys the Docker image to the EKS cluster using kubectl.

3. **Infrastructure**:
   - **VPC**: Created using Terraform, including subnets, security groups, and route tables.
   - **EKS Cluster**: Created using Terraform, with nodes distributed across multiple availability zones.
   - **ECR Repository**: Created using Terraform to store Docker images.
   - **RDS Instance**: Created using Terraform, configured for high availability and automated backups.

4. **Application Deployment**:
   - The FastAPI application is deployed as a set of Kubernetes pods within the EKS cluster.
   - An Application Load Balancer (ALB) is used to distribute incoming traffic to the pods.
   - The application communicates with the PostgreSQL database over the VPC network.

### Detailed Architecture Design

#### System Architecture Diagram

graph LR
    subgraph "Frontend Layer"
        A[GitHub_Actions]:::ci_cd
    end
    subgraph "Infrastructure Layer"
        B[Terraform]:::iac
        C[VPC]:::network
        D[EKS]:::container_orchestration
        E[ECR]:::docker_registry
        F[RDS]:::database
        G[IAM]:::access_management
        H[STS]:::authentication
    end
    subgraph "Application Layer"
        I[FastAPI_App]:::application
    end

    A --> B
    B --> C
    B --> D
    B --> E
    B --> F
    B --> G
    A --> E
    D --> F
    I --> F
    A -.-> I
    H --> D

    classDef ci_cd fill:#f9f,stroke:#333,stroke-width:2px;
    classDef iac fill:#bbf,stroke:#333,stroke-width:2px;
    classDef network fill:#ffb,stroke:#333,stroke-width:2px;
    classDef container_orchestration fill:#bfb,stroke:#333,stroke-width:2px;
    classDef docker_registry fill:#fbb,stroke:#333,stroke-width:2px;
    classDef database fill:#bfb,stroke:#333,stroke-width:2px;
    classDef access_management fill:#bff,stroke:#333,stroke-width:2px;
    classDef authentication fill:#fbf,stroke:#333,stroke-width:2px;
    classDef application fill:#ffb,stroke:#333,stroke-width:2px;
#### Deployment Architecture Diagram

graph TB
    subgraph "Load Balancer"
        A[ALB]:::load_balancer
    end
    subgraph "Web Tier"
        B[GitHub_Actions]:::ci_cd
        C[ECR]:::docker_registry
    end
    subgraph "App Tier"
        D[EKS]:::container_orchestration
        E[FastAPI_App]:::application
    end
    subgraph "Data Tier"
        F[RDS]:::database
    end

    A --> D
    B --> C
    C --> D
    D --> E
    E --> F

    classDef ci_cd fill:#f9f,stroke:#333,stroke-width:2px;
    classDef docker_registry fill:#ffb,stroke:#333,stroke-width:2px;
    classDef container_orchestration fill:#bfb,stroke:#333,stroke-width:2px;
    classDef application fill:#ffb,stroke:#333,stroke-width:2px;
    classDef database fill:#bfb,stroke:#333,stroke-width:2px;
    classDef load_balancer fill:#f9f,stroke:#333,stroke-width:2px;
#### Service Dependency Graph

graph LR
    subgraph "Microservices"
        A[FastAPI_App]:::application
        B[Terraform]:::iac
        C[GitHub_Actions]:::ci_cd
        D[ECR]:::docker_registry
        E[EKS]:::container_orchestration
        F[RDS]:::database
        G[IAM]:::access_management
        H[STS]:::authentication
    end

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    C --> E
    C --> G
    G --> E
    G --> F
    H --> E

    classDef application fill:#ffb,stroke:#333,stroke-width:2px;
    classDef iac fill:#bbf,stroke:#333,stroke-width:2px;
    classDef ci_cd fill:#f9f,stroke:#333,stroke-width:2px;
    classDef docker_registry fill:#ffb,stroke:#333,stroke-width:2px;
    classDef container_orchestration fill:#bfb,stroke:#333,stroke-width:2px;
    classDef database fill:#bfb,stroke:#333,stroke-width:2px;
    classDef access_management fill:#bff,stroke:#333,stroke-width:2px;
    classDef authentication fill:#fbf,stroke:#333,stroke-width:2px;
#### Data Flow Diagram

flowchart TD
    A[User_Request]:::request
    A --> B[ALB]:::load_balancer
    B --> C[EKS]:::container_orchestration
    C --> D[FastAPI_App]:::application
    D --> E[IAM]:::access_management
    E --> F[RDS]:::database
    F --> G[Data_Transformation]:::transformation
    G --> H[Response]:::response

    classDef request fill:#f9f,stroke:#333,stroke-width:2px;
    classDef load_balancer fill:#f9f,stroke:#333,stroke-width:2px;
    classDef container_orchestration fill:#bfb,stroke:#333,stroke-width:2px;
    classDef application fill:#ffb,stroke:#333,stroke-width:2px;
    classDef access_management fill:#bff,stroke:#333,stroke-width:2px;
    classDef database fill:#bfb,stroke:#333,stroke-width:2px;
    classDef transformation fill:#ffb,stroke:#333,stroke-width:2px;
    classDef response fill:#ffb,stroke:#333,stroke-width:2px;
### Conclusion

This architecture design provides a comprehensive solution for deploying a Python FastAPI application on AWS EKS. By leveraging user-selected technology preferences and AWS-native services, the architecture ensures scalability, security, and performance. The use of GitHub Actions for CI/CD, Terraform for IaC, and Amazon RDS for the database ensures a robust and resilient deployment. The architecture is designed to meet the requirements for a user management system with JWT authentication and CRUD operations, providing a solid foundation for further development and scaling.