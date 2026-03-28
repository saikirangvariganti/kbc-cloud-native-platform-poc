output "gke_cluster_name" {
  description = "GKE cluster name"
  value       = module.gke.cluster_name
}

output "vpc_network_name" {
  description = "VPC network name"
  value       = module.vpc.network_name
}

output "cloud_sql_connection_name" {
  description = "Cloud SQL connection name"
  value       = module.cloud_sql.instance_connection_name
}

output "app_sa_email" {
  description = "Application service account email"
  value       = module.iam.app_sa_email
}

output "db_password_secret_id" {
  description = "Secret Manager secret ID for DB password"
  value       = module.secret_manager.db_password_secret_id
}
