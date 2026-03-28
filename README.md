# KBC Cloud-Native Platform POC

**Author:** Sai Kiran Goud Variganti
**GitHub:** [saikirangvariganti/kbc-cloud-native-platform-poc](https://github.com/saikirangvariganti/kbc-cloud-native-platform-poc)
**Target Role:** Senior Cloud Engineer — KBC Technologies, Sheffield

---

## Overview

This project demonstrates a production-grade cloud-native platform on GCP, showcasing the skills and patterns required for the Senior Cloud Engineer role at KBC Technologies. It covers the full infrastructure lifecycle from Terraform IaC through GitOps deployment to production observability.

## Architecture

```
GitHub Actions CI/CD
  ├── Checkov (IaC Security Scanning)
  ├── Trivy (Container Vulnerability Scanning)
  ├── OPA Policy Gates
  └── Build & Push → Artifact Registry
          ↓
ArgoCD GitOps (automated sync from Git)
          ↓
GKE Cluster (europe-west2, private nodes)
  ├── Istio Service Mesh (mTLS, traffic management)
  ├── kbc-platform-api (Python Flask microservice)
  ├── Prometheus + Grafana (metrics & dashboards)
  └── Datadog Agent (APM, logs, traces)
          ↓
GCP Services
  ├── Cloud SQL (PostgreSQL 15, HA, private IP)
  ├── Secret Manager (rotated secrets, IAM-bound)
  ├── Artifact Registry (container images)
  ├── Workload Identity (keyless auth for pods)
  └── VPC + Cloud NAT (private networking)
```

## Technology Stack

| Category | Technologies |
|---|---|
| Cloud Platform | GCP GKE, Cloud SQL, Secret Manager, Artifact Registry |
| IaC | Terraform 1.5+ with modular design |
| GitOps | ArgoCD with automated sync + self-heal |
| CI/CD | GitHub Actions with OIDC Workload Identity |
| Security | Checkov, Trivy, OPA, Istio mTLS, Network Policies |
| Observability | Prometheus, Grafana, Datadog |
| Service Mesh | Istio (VirtualService, DestinationRule, mTLS) |
| Container Runtime | Docker, GKE with Shielded Nodes |
| Additional Cloud | Azure AKS (multi-cloud capability) |

## Project Structure

```
.
├── terraform/               # Terraform IaC modules
│   ├── modules/
│   │   ├── gke/             # GKE cluster + node pool
│   │   ├── vpc/             # VPC, subnets, NAT, firewall
│   │   ├── cloud_sql/       # PostgreSQL HA instance
│   │   ├── iam/             # Service accounts, Workload Identity
│   │   └── secret_manager/  # Secrets with auto-rotation
│   ├── main.tf
│   ├── variables.tf
│   └── outputs.tf
├── k8s/                     # Kubernetes manifests
│   ├── deployment.yaml      # Deployment with security context
│   ├── service.yaml         # ClusterIP + HPA
│   ├── ingress.yaml         # GCE Ingress + Managed TLS
│   └── network_policy.yaml  # Zero-trust network policies
├── helm/platform/           # Helm chart for platform
├── argocd/                  # ArgoCD Application + AppProject
├── .github/workflows/       # GitHub Actions CI/CD pipeline
├── monitoring/              # Prometheus, Grafana, Datadog
├── istio/                   # Service mesh configuration
├── policies/                # OPA Rego + Checkov config
├── app/                     # Python Flask microservice
└── tests/                   # 85+ pytest tests
```

## Key Engineering Highlights

### Security
- **Zero-trust networking**: Istio mTLS enforced cluster-wide, NetworkPolicies deny by default
- **IaC scanning**: Checkov validates Terraform and Kubernetes manifests against 25+ GCP/K8s CIS benchmarks
- **Container scanning**: Trivy blocks builds with CRITICAL/HIGH CVEs
- **OPA gates**: Policy-as-code enforces security standards (non-root, read-only FS, resource limits)
- **Workload Identity**: Pods authenticate to GCP services without service account keys
- **Secret rotation**: Secret Manager secrets auto-rotate every 30 days

### GitOps & Deployment
- **ArgoCD automated sync**: Every Git push triggers deployment with self-healing
- **Canary deployments**: Istio traffic splitting (90/10) for safe rollouts
- **Deployment windows**: Deny syncs during business hours via ArgoCD sync windows

### Observability
- **Full-stack metrics**: Prometheus scrapes pods via annotations, Grafana dashboards visualize platform health
- **Datadog APM**: Distributed tracing across all microservices
- **Structured logging**: JSON logs enriched with pod/node metadata

## Running Tests

```bash
pip install pytest pyyaml
pytest tests/test_poc.py -v
```

Expected: 85+ tests passing.

## Local Development

```bash
cd app
pip install -r requirements.txt
ENVIRONMENT=development python main.py
# API available at http://localhost:8080
```

## Terraform Deployment

```bash
cd terraform
terraform init
terraform plan -var-file=terraform.tfvars
terraform apply
```
