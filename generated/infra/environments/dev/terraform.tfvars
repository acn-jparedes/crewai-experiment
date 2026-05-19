region = "us-west-2"
vpc_name = "dev-vpc"
vpc_cidr = "10.0.0.0/16"
worker_groups = [
  {
    name       = "worker-group-1"
    instance_type = "t2.micro"
    min_size    = 1
    max_size    = 3
    desired_size = 1
  }
]

rds_instance_class = "db.t2.micro"
rds_allocated_storage = 20
rds_engine = "postgres"
rds_engine_version = "13"
rds_username = "admin"
rds_password = "password"

ecr_repository_name = "fastapi-ecr-repo"