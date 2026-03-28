output "network_name" {
  description = "Name of the VPC network"
  value       = google_compute_network.vpc.name
}

output "network_id" {
  description = "ID of the VPC network"
  value       = google_compute_network.vpc.id
}

output "subnetwork_name" {
  description = "Name of the primary subnetwork"
  value       = google_compute_subnetwork.primary.name
}

output "subnetwork_id" {
  description = "ID of the primary subnetwork"
  value       = google_compute_subnetwork.primary.id
}

output "nat_ip" {
  description = "NAT gateway IP"
  value       = google_compute_router_nat.nat.name
}
