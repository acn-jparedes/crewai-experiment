region = "us-west-2"
vpc_name = "staging-vpc"
vpc_cidr = "10.1.0.0/16"
worker_groups = [
  {
    name       = "worker-group-1"
    instance_type = "t3.medium"
    min_size    = 2
    max_size    = 5
    desired_size = 2
  }
]

rds_instance_class = "db.t3.medium"
rds_allocated_storage = 50
rds_engine = "postgres"
rds_engine_version = "13"
rds_username = "admin"
rds_password = "password"

ecr_repository_name = "fastapi-ecr-repo"