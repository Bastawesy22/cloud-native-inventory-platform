output "resource_group_name" {
  description = "Resource group containing the project"
  value       = azurerm_resource_group.this.name
}

output "acr_login_server" {
  description = "Login server used to push and pull images"
  value       = azurerm_container_registry.this.login_server
}

output "aks_name" {
  description = "Name of the AKS cluster"
  value       = azurerm_kubernetes_cluster.this.name
}

output "get_credentials_command" {
  description = "Command that configures kubectl for this cluster"
  value       = "az aks get-credentials --resource-group ${azurerm_resource_group.this.name} --name ${azurerm_kubernetes_cluster.this.name}"
}