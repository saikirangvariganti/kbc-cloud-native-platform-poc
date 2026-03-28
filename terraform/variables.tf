variable "project_id" {
  description = "GCP project ID"
  type        = string
}

variable "region" {
  description = "GCP region"
  type        = string
  default     = "europe-west2"
}

variable "prefix" {
  description = "Resource name prefix"
  type        = string
  default     = "kbc"
}

variable "environment" {
  description = "Deployment environment"
  type        = string
  default     = "prod"
}

variable "primary_cidr" {
  description = "Primary subnet CIDR"
  type        = string
  default     = "10.0.0.0/20"
}

variable "pods_cidr" {
  description = "GKE pods secondary CIDR"
  type        = string
  default     = "10.16.0.0/16"
}

variable "services_cidr" {
  description = "GKE services secondary CIDR"
  type        = string
  default     = "10.32.0.0/20"
}

variable "gke_node_count" {
  description = "GKE initial node count"
  type        = number
  default     = 2
}

variable "gke_min_nodes" {
  description = "GKE minimum autoscaling nodes"
  type        = number
  default     = 1
}

variable "gke_max_nodes" {
  description = "GKE maximum autoscaling nodes"
  type        = number
  default     = 10
}

variable "gke_machine_type" {
  description = "GKE node machine type"
  type        = string
  default     = "e2-standard-4"
}

variable "db_password" {
  description = "Database password"
  type        = string
  sensitive   = true
}

variable "api_key" {
  description = "External API key"
  type        = string
  sensitive   = true
}

variable "github_repo" {
  description = "GitHub repository for workload identity"
  type        = string
  default     = "saikirangvariganti/kbc-cloud-native-platform-poc"
}
