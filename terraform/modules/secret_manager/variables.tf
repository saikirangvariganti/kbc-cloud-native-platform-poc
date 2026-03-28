variable "project_id" {
  description = "GCP project ID"
  type        = string
}

variable "prefix" {
  description = "Resource name prefix"
  type        = string
  default     = "kbc"
}

variable "primary_region" {
  description = "Primary region for secret replication"
  type        = string
  default     = "europe-west2"
}

variable "secondary_region" {
  description = "Secondary region for secret replication"
  type        = string
  default     = "europe-west1"
}

variable "environment" {
  description = "Deployment environment"
  type        = string
  default     = "dev"
}

variable "db_password" {
  description = "Database password to store as secret"
  type        = string
  sensitive   = true
}

variable "api_key" {
  description = "API key to store as secret"
  type        = string
  sensitive   = true
}

variable "app_sa_email" {
  description = "Application service account email"
  type        = string
}

variable "next_rotation_time" {
  description = "Next rotation time in RFC3339 format"
  type        = string
  default     = "2025-06-01T00:00:00Z"
}
