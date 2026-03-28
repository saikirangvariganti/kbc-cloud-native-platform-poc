output "db_password_secret_id" {
  description = "Secret ID for database password"
  value       = google_secret_manager_secret.db_password.secret_id
}

output "api_key_secret_id" {
  description = "Secret ID for API key"
  value       = google_secret_manager_secret.api_key.secret_id
}

output "db_password_secret_name" {
  description = "Full resource name for db password secret"
  value       = google_secret_manager_secret.db_password.name
}
