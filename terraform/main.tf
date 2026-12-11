terraform {
  required_version = ">= 1.4"
}
resource "terraform_data" "deployment_config" {
  input = { name = "deployforge", replicas = 2, port = 8080 }
}
output "deployment_config" {
  value = terraform_data.deployment_config.output
}
