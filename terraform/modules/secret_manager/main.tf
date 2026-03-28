resource "google_secret_manager_secret" "db_password" {
  secret_id = "${var.prefix}-db-password"
  project   = var.project_id

  replication {
    user_managed {
      replicas {
        location = var.primary_region
      }
      replicas {
        location = var.secondary_region
      }
    }
  }

  labels = {
    environment = var.environment
    managed-by  = "terraform"
    secret-type = "database"
  }

  rotation {
    next_rotation_time = var.next_rotation_time
    rotation_period    = "2592000s"
  }
}

resource "google_secret_manager_secret_version" "db_password" {
  secret      = google_secret_manager_secret.db_password.id
  secret_data = var.db_password
}

resource "google_secret_manager_secret" "api_key" {
  secret_id = "${var.prefix}-api-key"
  project   = var.project_id

  replication {
    user_managed {
      replicas {
        location = var.primary_region
      }
      replicas {
        location = var.secondary_region
      }
    }
  }

  labels = {
    environment = var.environment
    managed-by  = "terraform"
    secret-type = "api-key"
  }
}

resource "google_secret_manager_secret_version" "api_key" {
  secret      = google_secret_manager_secret.api_key.id
  secret_data = var.api_key
}

resource "google_secret_manager_secret_iam_member" "app_sa_db_password" {
  secret_id = google_secret_manager_secret.db_password.id
  role      = "roles/secretmanager.secretAccessor"
  member    = "serviceAccount:${var.app_sa_email}"
  project   = var.project_id
}

resource "google_secret_manager_secret_iam_member" "app_sa_api_key" {
  secret_id = google_secret_manager_secret.api_key.id
  role      = "roles/secretmanager.secretAccessor"
  member    = "serviceAccount:${var.app_sa_email}"
  project   = var.project_id
}
