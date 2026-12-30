variable "location" {
  description = "Azure region for all resources"
  type        = string
  default     = "eastus"
}

variable "resource_group_name" {
  description = "Resource group that contains the whole project"
  type        = string
  default     = "rg-inventory-dev"
}

variable "acr_name" {
  description = "Globally unique name of the container registry"
  type        = string
  default     = "acrinventorybastawesy22"
}

variable "aks_name" {
  description = "Name of the AKS cluster"
  type        = string
  default     = "aks-inventory"
}

variable "node_count" {
  description = "Number of nodes in the default node pool"
  type        = number
  default     = 1
}

variable "node_vm_size" {
  description = "VM size for AKS nodes"
  type        = string
  default     = "Standard_D2als_v7"
}