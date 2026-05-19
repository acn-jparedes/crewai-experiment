region = "us-west-2"
vpc_name = "prod-vpc"
vpc_cidr = "10.2.0.0/16"
worker_groups = [
  {
    name       = "worker-group-1"
    instance_type = "m5.large"
    min_size    = 3
    max_size    = 10
    desired_size = 3
  }
]

rds_instance_class = "db.m5.large"
rds_allocated_storage = 100
rds_engine = "postgres"
rds_engine_version = "13"
rds_username = "admin"
rds_password = "password"

ecr_repository_name = "fastapi-ecr-repo"