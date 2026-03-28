terraform {
  required_version = ">= 1.5.0"

  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
    google-beta = {
      source  = "hashicorp/google-beta"
      version = "~> 5.0"
    }
  }

  backend "gcs" {
    bucket = "kbc-terraform-state"
    prefix = "cloud-native-platform"
  }
}

provider "google" {
  project = var.project_id
  region  = var.region
}

provider "google-beta" {
  project = var.project_id
  region  = var.region
}

module "vpc" {
  source       = "./modules/vpc"
  network_name = "${var.prefix}-vpc"
  project_id   = var.project_id
  region       = var.region
  primary_cidr = var.primary_cidr
  pods_cidr    = var.pods_cidr
  services_cidr = var.services_cidr
}

module "iam" {
  source      = "./modules/iam"
  project_id  = var.project_id
  prefix      = var.prefix
  github_repo = var.github_repo
  depends_on  = [module.vpc]
}

module "gke" {
  source          = "./modules/gke"
  cluster_name    = "${var.prefix}-gke-cluster"
  project_id      = var.project_id
  region          = var.region
  network         = module.vpc.network_name
  subnetwork      = module.vpc.subnetwork_name
  environment     = var.environment
  node_count      = var.gke_node_count
  min_node_count  = var.gke_min_nodes
  max_node_count  = var.gke_max_nodes
  machine_type    = var.gke_machine_type
  depends_on      = [module.vpc, module.iam]
}

module "cloud_sql" {
  source          = "./modules/cloud_sql"
  instance_name   = "${var.prefix}-postgres"
  project_id      = var.project_id
  region          = var.region
  vpc_network_id  = module.vpc.network_id
  db_password     = var.db_password
  environment     = var.environment
  depends_on      = [module.vpc]
}

module "secret_manager" {
  source           = "./modules/secret_manager"
  project_id       = var.project_id
  prefix           = var.prefix
  db_password      = var.db_password
  api_key          = var.api_key
  app_sa_email     = module.iam.app_sa_email
  environment      = var.environment
  depends_on       = [module.iam]
}
