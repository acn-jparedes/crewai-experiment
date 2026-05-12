resource "aws_ecs_cluster" "main" {
  name = local.cluster_name

  tags = {
    Name = "fastapi-ecs-cluster"
  }
}

resource "aws_ecs_task_definition" "main" {
  family                   = "fastapi-task"
  network_mode             = "awsvpc"
  requires_compatibilities = ["FARGATE"]
  cpu                      = "256"
  memory                   = "512"
  execution_role_arn       = aws_iam_role.ecs_execution_role.arn
  task_role_arn            = aws_iam_role.ecs_task_role.arn
  container_definitions   = jsonencode([
    {
      name      = "fastapi-container"
      image     = "public.ecr.aws/aws-containers/amazon-ecs-agent:latest"
      cpu       = 256
      memory    = 512
      essential = true
      portMappings = [
        {
          containerPort = 80
          hostPort      = 80
        }
      ]
      environment = [
        {
          name  = "ENV"
          value = "production"
        }
      ]
    }
  ])

  tags = {
    Name = "fastapi-task-definition"
  }
}

resource "aws_ecs_service" "main" {
  name            = local.service_name
  cluster         = aws_ecs_cluster.main.id
  task_definition = aws_ecs_task_definition.main.arn
  desired_count   = local.desired_count
  launch_type     = "FARGATE"

  network_configuration {
    subnets         = [aws_subnet.public.id]
    security_groups = [aws_security_group.app.id]
    assign_public_ip = true
  }

  tags = {
    Name = "fastapi-ecs-service"
  }
}

output "target_group_name" {
  value = aws_ecs_service.main.load_balancer[0].target_group_arn
}