resource "aws_ecs_service" "main" {
  name            = local.fargate_service_name
  cluster         = local.ecs_cluster_name
  task_definition = local.task_definition_json
  desired_count   = local.fargate_desired_count
  launch_type     = "FARGATE"
  network_configuration = local.network_configuration
}