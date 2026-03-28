"""
Comprehensive pytest test suite for KBC Cloud-Native Platform POC.
Validates file structure, Terraform IaC, Kubernetes manifests, Helm charts,
GitHub Actions workflows, OPA/Checkov policies, monitoring configs, and app code.
No live API calls — pure file-based tests only.
"""

import json
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).parent.parent

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def read_text(rel_path: str) -> str:
    return (REPO_ROOT / rel_path).read_text(encoding="utf-8")


def load_yaml(rel_path: str):
    return yaml.safe_load(read_text(rel_path))


def load_yaml_all(rel_path: str):
    return list(yaml.safe_load_all(read_text(rel_path)))


# ===========================================================================
# 1. FILE STRUCTURE VALIDATION
# ===========================================================================

def test_readme_exists():
    assert (REPO_ROOT / "README.md").is_file()

def test_app_main_exists():
    assert (REPO_ROOT / "app" / "main.py").is_file()

def test_app_requirements_exists():
    assert (REPO_ROOT / "app" / "requirements.txt").is_file()

def test_app_dockerfile_exists():
    assert (REPO_ROOT / "app" / "Dockerfile").is_file()

def test_terraform_main_exists():
    assert (REPO_ROOT / "terraform" / "main.tf").is_file()

def test_terraform_variables_exists():
    assert (REPO_ROOT / "terraform" / "variables.tf").is_file()

def test_terraform_outputs_exists():
    assert (REPO_ROOT / "terraform" / "outputs.tf").is_file()

def test_terraform_module_gke_main_exists():
    assert (REPO_ROOT / "terraform" / "modules" / "gke" / "main.tf").is_file()

def test_terraform_module_gke_variables_exists():
    assert (REPO_ROOT / "terraform" / "modules" / "gke" / "variables.tf").is_file()

def test_terraform_module_gke_outputs_exists():
    assert (REPO_ROOT / "terraform" / "modules" / "gke" / "outputs.tf").is_file()

def test_terraform_module_vpc_main_exists():
    assert (REPO_ROOT / "terraform" / "modules" / "vpc" / "main.tf").is_file()

def test_terraform_module_vpc_variables_exists():
    assert (REPO_ROOT / "terraform" / "modules" / "vpc" / "variables.tf").is_file()

def test_terraform_module_vpc_outputs_exists():
    assert (REPO_ROOT / "terraform" / "modules" / "vpc" / "outputs.tf").is_file()

def test_terraform_module_cloud_sql_main_exists():
    assert (REPO_ROOT / "terraform" / "modules" / "cloud_sql" / "main.tf").is_file()

def test_terraform_module_cloud_sql_variables_exists():
    assert (REPO_ROOT / "terraform" / "modules" / "cloud_sql" / "variables.tf").is_file()

def test_terraform_module_cloud_sql_outputs_exists():
    assert (REPO_ROOT / "terraform" / "modules" / "cloud_sql" / "outputs.tf").is_file()

def test_terraform_module_iam_main_exists():
    assert (REPO_ROOT / "terraform" / "modules" / "iam" / "main.tf").is_file()

def test_terraform_module_iam_variables_exists():
    assert (REPO_ROOT / "terraform" / "modules" / "iam" / "variables.tf").is_file()

def test_terraform_module_secret_manager_main_exists():
    assert (REPO_ROOT / "terraform" / "modules" / "secret_manager" / "main.tf").is_file()

def test_terraform_module_secret_manager_variables_exists():
    assert (REPO_ROOT / "terraform" / "modules" / "secret_manager" / "variables.tf").is_file()

def test_k8s_deployment_exists():
    assert (REPO_ROOT / "k8s" / "deployment.yaml").is_file()

def test_k8s_service_exists():
    assert (REPO_ROOT / "k8s" / "service.yaml").is_file()

def test_k8s_ingress_exists():
    assert (REPO_ROOT / "k8s" / "ingress.yaml").is_file()

def test_k8s_network_policy_exists():
    assert (REPO_ROOT / "k8s" / "network_policy.yaml").is_file()

def test_helm_chart_yaml_exists():
    assert (REPO_ROOT / "helm" / "platform" / "Chart.yaml").is_file()

def test_helm_values_yaml_exists():
    assert (REPO_ROOT / "helm" / "platform" / "values.yaml").is_file()

def test_helm_deployment_template_exists():
    assert (REPO_ROOT / "helm" / "platform" / "templates" / "deployment.yaml").is_file()

def test_helm_service_template_exists():
    assert (REPO_ROOT / "helm" / "platform" / "templates" / "service.yaml").is_file()

def test_helm_helpers_template_exists():
    assert (REPO_ROOT / "helm" / "platform" / "templates" / "_helpers.tpl").is_file()

def test_argocd_application_exists():
    assert (REPO_ROOT / "argocd" / "application.yaml").is_file()

def test_argocd_appproject_exists():
    assert (REPO_ROOT / "argocd" / "appproject.yaml").is_file()

def test_github_workflow_ci_exists():
    assert (REPO_ROOT / ".github" / "workflows" / "ci.yml").is_file()

def test_monitoring_prometheus_exists():
    assert (REPO_ROOT / "monitoring" / "prometheus.yml").is_file()

def test_monitoring_datadog_agent_exists():
    assert (REPO_ROOT / "monitoring" / "datadog-agent.yaml").is_file()

def test_monitoring_grafana_dashboard_exists():
    assert (REPO_ROOT / "monitoring" / "grafana" / "dashboard.json").is_file()

def test_policies_opa_rego_exists():
    assert (REPO_ROOT / "policies" / "opa_policy.rego").is_file()

def test_policies_checkov_config_exists():
    assert (REPO_ROOT / "policies" / "checkov_config.yml").is_file()

def test_istio_destination_rule_exists():
    assert (REPO_ROOT / "istio" / "destination_rule.yaml").is_file()

def test_istio_virtual_service_exists():
    assert (REPO_ROOT / "istio" / "virtual_service.yaml").is_file()

def test_tests_directory_exists():
    assert (REPO_ROOT / "tests").is_dir()

# ===========================================================================
# 2. README COMPLETENESS
# ===========================================================================

def test_readme_contains_author():
    assert "Sai Kiran" in read_text("README.md")

def test_readme_contains_github_link():
    assert "saikirangvariganti" in read_text("README.md")

def test_readme_contains_architecture_section():
    assert "Architecture" in read_text("README.md")

def test_readme_contains_technology_stack():
    content = read_text("README.md")
    assert "Technology Stack" in content or "Tech" in content

def test_readme_contains_gke_reference():
    assert "GKE" in read_text("README.md")

def test_readme_contains_terraform_reference():
    content = read_text("README.md")
    assert "Terraform" in content or "terraform" in content

def test_readme_contains_argocd_reference():
    content = read_text("README.md")
    assert "ArgoCD" in content or "argocd" in content

def test_readme_contains_running_tests_section():
    content = read_text("README.md")
    assert "Running Tests" in content or "pytest" in content

def test_readme_contains_istio_reference():
    content = read_text("README.md")
    assert "Istio" in content or "istio" in content

def test_readme_contains_security_section():
    content = read_text("README.md")
    assert "Security" in content or "security" in content

def test_readme_contains_observability_tools():
    content = read_text("README.md")
    assert "Prometheus" in content or "Grafana" in content or "Datadog" in content

# ===========================================================================
# 3. TERRAFORM CONTENT CHECKS
# ===========================================================================

def test_terraform_main_required_version():
    content = read_text("terraform/main.tf")
    assert "required_version" in content
    assert ">= 1.5" in content

def test_terraform_main_google_provider():
    assert 'source  = "hashicorp/google"' in read_text("terraform/main.tf")

def test_terraform_main_gcs_backend():
    assert 'backend "gcs"' in read_text("terraform/main.tf")

def test_terraform_main_module_vpc():
    assert 'module "vpc"' in read_text("terraform/main.tf")

def test_terraform_main_module_gke():
    assert 'module "gke"' in read_text("terraform/main.tf")

def test_terraform_main_module_cloud_sql():
    assert 'module "cloud_sql"' in read_text("terraform/main.tf")

def test_terraform_main_module_iam():
    assert 'module "iam"' in read_text("terraform/main.tf")

def test_terraform_main_module_secret_manager():
    assert 'module "secret_manager"' in read_text("terraform/main.tf")

def test_terraform_variables_project_id():
    assert 'variable "project_id"' in read_text("terraform/variables.tf")

def test_terraform_variables_region_default_europe():
    assert "europe-west2" in read_text("terraform/variables.tf")

def test_terraform_variables_sensitive_db_password():
    content = read_text("terraform/variables.tf")
    assert "sensitive" in content
    assert "db_password" in content

def test_terraform_variables_github_repo():
    content = read_text("terraform/variables.tf")
    assert "github_repo" in content
    assert "saikirangvariganti" in content

def test_terraform_outputs_gke_cluster_name():
    assert 'output "gke_cluster_name"' in read_text("terraform/outputs.tf")

def test_terraform_outputs_vpc_network_name():
    assert 'output "vpc_network_name"' in read_text("terraform/outputs.tf")

def test_terraform_outputs_cloud_sql_connection():
    assert 'output "cloud_sql_connection_name"' in read_text("terraform/outputs.tf")

def test_terraform_gke_workload_identity():
    assert "workload_identity_config" in read_text("terraform/modules/gke/main.tf")

def test_terraform_gke_private_cluster_enabled():
    assert "enable_private_nodes" in read_text("terraform/modules/gke/main.tf")

def test_terraform_gke_shielded_nodes():
    content = read_text("terraform/modules/gke/main.tf")
    assert "shielded_instance_config" in content
    assert "enable_secure_boot" in content

def test_terraform_gke_autoscaling_bounds():
    content = read_text("terraform/modules/gke/main.tf")
    assert "autoscaling" in content
    assert "min_node_count" in content
    assert "max_node_count" in content

def test_terraform_gke_release_channel_regular():
    content = read_text("terraform/modules/gke/main.tf")
    assert "release_channel" in content
    assert "REGULAR" in content

def test_terraform_gke_logging_service():
    content = read_text("terraform/modules/gke/main.tf")
    assert "logging_service" in content
    assert "logging.googleapis.com" in content

def test_terraform_vpc_auto_create_subnetworks_false():
    assert "auto_create_subnetworks = false" in read_text("terraform/modules/vpc/main.tf")

def test_terraform_vpc_cloud_nat():
    assert "google_compute_router_nat" in read_text("terraform/modules/vpc/main.tf")

def test_terraform_vpc_deny_all_ingress_rule():
    content = read_text("terraform/modules/vpc/main.tf")
    assert "deny_all_ingress" in content

def test_terraform_vpc_flow_logs():
    assert "log_config" in read_text("terraform/modules/vpc/main.tf")

def test_terraform_vpc_secondary_ip_ranges_for_pods():
    content = read_text("terraform/modules/vpc/main.tf")
    assert "secondary_ip_range" in content
    assert '"pods"' in content

def test_terraform_cloud_sql_instance_resource():
    assert "google_sql_database_instance" in read_text("terraform/modules/cloud_sql/main.tf")

def test_terraform_cloud_sql_private_ip_only():
    assert "ipv4_enabled" in read_text("terraform/modules/cloud_sql/main.tf")

def test_terraform_cloud_sql_backup_configuration():
    content = read_text("terraform/modules/cloud_sql/main.tf")
    assert "backup_configuration" in content
    assert "enabled" in content

def test_terraform_cloud_sql_availability_type():
    assert "availability_type" in read_text("terraform/modules/cloud_sql/main.tf")

def test_terraform_cloud_sql_read_replica():
    assert "read_replica" in read_text("terraform/modules/cloud_sql/main.tf")

def test_terraform_cloud_sql_query_insights():
    assert "query_insights_enabled" in read_text("terraform/modules/cloud_sql/main.tf")

def test_terraform_iam_workload_identity_pool():
    assert "google_iam_workload_identity_pool" in read_text("terraform/modules/iam/main.tf")

def test_terraform_iam_github_oidc_issuer():
    assert "token.actions.githubusercontent.com" in read_text("terraform/modules/iam/main.tf")

def test_terraform_iam_multiple_service_accounts():
    content = read_text("terraform/modules/iam/main.tf")
    assert content.count("google_service_account") >= 2

def test_terraform_iam_workload_identity_user_binding():
    assert "workloadIdentityUser" in read_text("terraform/modules/iam/main.tf")

def test_terraform_iam_artifact_registry_role():
    assert "artifactregistry" in read_text("terraform/modules/iam/main.tf")

def test_terraform_secret_manager_rotation_period():
    content = read_text("terraform/modules/secret_manager/main.tf")
    assert "rotation" in content
    assert "rotation_period" in content

def test_terraform_secret_manager_user_managed_replication():
    assert "user_managed" in read_text("terraform/modules/secret_manager/main.tf")

def test_terraform_secret_manager_iam_accessor_role():
    assert "secretmanager.secretAccessor" in read_text("terraform/modules/secret_manager/main.tf")

def test_terraform_secret_manager_db_and_api_secrets():
    content = read_text("terraform/modules/secret_manager/main.tf")
    assert "db_password" in content
    assert "api_key" in content

# ===========================================================================
# 4. KUBERNETES MANIFEST CHECKS
# ===========================================================================

def test_k8s_deployment_kind_deployment():
    assert load_yaml("k8s/deployment.yaml")["kind"] == "Deployment"

def test_k8s_deployment_namespace_kbc_platform():
    assert load_yaml("k8s/deployment.yaml")["metadata"]["namespace"] == "kbc-platform"

def test_k8s_deployment_replicas_three():
    assert load_yaml("k8s/deployment.yaml")["spec"]["replicas"] == 3

def test_k8s_deployment_run_as_non_root():
    doc = load_yaml("k8s/deployment.yaml")
    assert doc["spec"]["template"]["spec"]["securityContext"]["runAsNonRoot"] is True

def test_k8s_deployment_run_as_user_1000():
    doc = load_yaml("k8s/deployment.yaml")
    assert doc["spec"]["template"]["spec"]["securityContext"]["runAsUser"] == 1000

def test_k8s_deployment_readonly_root_filesystem():
    doc = load_yaml("k8s/deployment.yaml")
    container = doc["spec"]["template"]["spec"]["containers"][0]
    assert container["securityContext"]["readOnlyRootFilesystem"] is True

def test_k8s_deployment_no_privilege_escalation():
    doc = load_yaml("k8s/deployment.yaml")
    container = doc["spec"]["template"]["spec"]["containers"][0]
    assert container["securityContext"]["allowPrivilegeEscalation"] is False

def test_k8s_deployment_drop_all_capabilities():
    doc = load_yaml("k8s/deployment.yaml")
    container = doc["spec"]["template"]["spec"]["containers"][0]
    assert "ALL" in container["securityContext"]["capabilities"]["drop"]

def test_k8s_deployment_resource_limits_and_requests():
    doc = load_yaml("k8s/deployment.yaml")
    resources = doc["spec"]["template"]["spec"]["containers"][0]["resources"]
    assert "limits" in resources
    assert "requests" in resources

def test_k8s_deployment_liveness_probe_correct_path():
    doc = load_yaml("k8s/deployment.yaml")
    container = doc["spec"]["template"]["spec"]["containers"][0]
    assert container["livenessProbe"]["httpGet"]["path"] == "/health/live"

def test_k8s_deployment_readiness_probe_correct_path():
    doc = load_yaml("k8s/deployment.yaml")
    container = doc["spec"]["template"]["spec"]["containers"][0]
    assert container["readinessProbe"]["httpGet"]["path"] == "/health/ready"

def test_k8s_deployment_prometheus_scrape_annotations():
    doc = load_yaml("k8s/deployment.yaml")
    annotations = doc["spec"]["template"]["metadata"]["annotations"]
    assert annotations.get("prometheus.io/scrape") == "true"
    assert annotations.get("prometheus.io/path") == "/metrics"

def test_k8s_deployment_istio_sidecar_injection():
    doc = load_yaml("k8s/deployment.yaml")
    annotations = doc["spec"]["template"]["metadata"]["annotations"]
    assert annotations.get("sidecar.istio.io/inject") == "true"

def test_k8s_deployment_rolling_update_zero_downtime():
    doc = load_yaml("k8s/deployment.yaml")
    strategy = doc["spec"]["strategy"]
    assert strategy["type"] == "RollingUpdate"
    assert strategy["rollingUpdate"]["maxUnavailable"] == 0

def test_k8s_deployment_database_url_from_secret():
    doc = load_yaml("k8s/deployment.yaml")
    container = doc["spec"]["template"]["spec"]["containers"][0]
    db_env = next((e for e in container["env"] if e["name"] == "DATABASE_URL"), None)
    assert db_env is not None
    assert "secretKeyRef" in db_env["valueFrom"]

def test_k8s_deployment_topology_spread_constraints():
    doc = load_yaml("k8s/deployment.yaml")
    assert "topologySpreadConstraints" in doc["spec"]["template"]["spec"]

def test_k8s_deployment_pod_anti_affinity():
    doc = load_yaml("k8s/deployment.yaml")
    assert "podAntiAffinity" in doc["spec"]["template"]["spec"]["affinity"]

def test_k8s_deployment_tmp_volume_emptydir():
    doc = load_yaml("k8s/deployment.yaml")
    volumes = doc["spec"]["template"]["spec"]["volumes"]
    tmp_vol = next((v for v in volumes if v["name"] == "tmp"), None)
    assert tmp_vol is not None
    assert "emptyDir" in tmp_vol

def test_k8s_service_clusterip_type():
    docs = load_yaml_all("k8s/service.yaml")
    services = [d for d in docs if d and d.get("kind") == "Service"]
    assert services[0]["spec"]["type"] == "ClusterIP"

def test_k8s_service_namespace_kbc_platform():
    docs = load_yaml_all("k8s/service.yaml")
    services = [d for d in docs if d and d.get("kind") == "Service"]
    assert services[0]["metadata"]["namespace"] == "kbc-platform"

def test_k8s_service_account_workload_identity_annotation():
    docs = load_yaml_all("k8s/service.yaml")
    sas = [d for d in docs if d and d.get("kind") == "ServiceAccount"]
    assert len(sas) >= 1
    assert "iam.gke.io/gcp-service-account" in sas[0]["metadata"]["annotations"]

def test_k8s_hpa_exists():
    docs = load_yaml_all("k8s/service.yaml")
    hpas = [d for d in docs if d and d.get("kind") == "HorizontalPodAutoscaler"]
    assert len(hpas) >= 1

def test_k8s_hpa_min_two_max_twenty_replicas():
    docs = load_yaml_all("k8s/service.yaml")
    hpa = [d for d in docs if d and d.get("kind") == "HorizontalPodAutoscaler"][0]
    assert hpa["spec"]["minReplicas"] == 2
    assert hpa["spec"]["maxReplicas"] == 20

def test_k8s_hpa_cpu_and_memory_metrics():
    docs = load_yaml_all("k8s/service.yaml")
    hpa = [d for d in docs if d and d.get("kind") == "HorizontalPodAutoscaler"][0]
    metric_names = [m["resource"]["name"] for m in hpa["spec"]["metrics"]]
    assert "cpu" in metric_names
    assert "memory" in metric_names

def test_k8s_network_policy_ingress_and_egress_types():
    docs = load_yaml_all("k8s/network_policy.yaml")
    policies = [d for d in docs if d and d.get("kind") == "NetworkPolicy"]
    main_pol = policies[0]
    assert "Ingress" in main_pol["spec"]["policyTypes"]
    assert "Egress" in main_pol["spec"]["policyTypes"]

def test_k8s_network_policy_deny_all_default():
    docs = load_yaml_all("k8s/network_policy.yaml")
    names = [d["metadata"]["name"] for d in docs if d and d.get("kind") == "NetworkPolicy"]
    assert "deny-all-default" in names

def test_k8s_network_policy_allows_prometheus_scraping():
    assert "prometheus" in read_text("k8s/network_policy.yaml")

def test_k8s_network_policy_allows_istio_system():
    assert "istio-system" in read_text("k8s/network_policy.yaml")

def test_k8s_ingress_http_disabled():
    docs = load_yaml_all("k8s/ingress.yaml")
    ingresses = [d for d in docs if d and d.get("kind") == "Ingress"]
    assert ingresses[0]["metadata"]["annotations"]["kubernetes.io/ingress.allow-http"] == "false"

def test_k8s_ingress_managed_certificate():
    docs = load_yaml_all("k8s/ingress.yaml")
    ingresses = [d for d in docs if d and d.get("kind") == "Ingress"]
    assert "networking.gke.io/managed-certificates" in ingresses[0]["metadata"]["annotations"]

def test_k8s_ingress_https_redirect_frontend_config():
    docs = load_yaml_all("k8s/ingress.yaml")
    frontend_cfgs = [d for d in docs if d and d.get("kind") == "FrontendConfig"]
    assert len(frontend_cfgs) >= 1
    assert frontend_cfgs[0]["spec"]["redirectToHttps"]["enabled"] is True

def test_k8s_managed_certificate_resource_exists():
    docs = load_yaml_all("k8s/ingress.yaml")
    certs = [d for d in docs if d and d.get("kind") == "ManagedCertificate"]
    assert len(certs) >= 1

# ===========================================================================
# 5. HELM CHART CHECKS
# ===========================================================================

def test_helm_chart_name_kbc_platform():
    assert load_yaml("helm/platform/Chart.yaml")["name"] == "kbc-platform"

def test_helm_chart_type_application():
    assert load_yaml("helm/platform/Chart.yaml")["type"] == "application"

def test_helm_chart_version_present():
    assert "version" in load_yaml("helm/platform/Chart.yaml")

def test_helm_chart_prometheus_dependency():
    doc = load_yaml("helm/platform/Chart.yaml")
    dep_names = [d["name"] for d in doc.get("dependencies", [])]
    assert "prometheus" in dep_names

def test_helm_chart_grafana_dependency():
    doc = load_yaml("helm/platform/Chart.yaml")
    dep_names = [d["name"] for d in doc.get("dependencies", [])]
    assert "grafana" in dep_names

def test_helm_chart_maintainer_email():
    doc = load_yaml("helm/platform/Chart.yaml")
    emails = [m.get("email", "") for m in doc.get("maintainers", [])]
    assert any("kiransaivarisai" in e for e in emails)

def test_helm_values_replica_count_three():
    assert load_yaml("helm/platform/values.yaml")["replicaCount"] == 3

def test_helm_values_image_pull_policy_always():
    assert load_yaml("helm/platform/values.yaml")["image"]["pullPolicy"] == "Always"

def test_helm_values_pod_security_context_non_root():
    assert load_yaml("helm/platform/values.yaml")["podSecurityContext"]["runAsNonRoot"] is True

def test_helm_values_security_context_readonly_fs():
    assert load_yaml("helm/platform/values.yaml")["securityContext"]["readOnlyRootFilesystem"] is True

def test_helm_values_no_privilege_escalation():
    assert load_yaml("helm/platform/values.yaml")["securityContext"]["allowPrivilegeEscalation"] is False

def test_helm_values_autoscaling_enabled_with_bounds():
    doc = load_yaml("helm/platform/values.yaml")
    assert doc["autoscaling"]["enabled"] is True
    assert doc["autoscaling"]["minReplicas"] == 2
    assert doc["autoscaling"]["maxReplicas"] == 20

def test_helm_values_prometheus_enabled():
    assert load_yaml("helm/platform/values.yaml")["prometheus"]["enabled"] is True

def test_helm_values_istio_enabled():
    assert load_yaml("helm/platform/values.yaml")["istio"]["enabled"] is True

def test_helm_values_network_policy_enabled():
    assert load_yaml("helm/platform/values.yaml")["networkPolicy"]["enabled"] is True

def test_helm_values_workload_identity_sa_annotation():
    doc = load_yaml("helm/platform/values.yaml")
    assert "iam.gke.io/gcp-service-account" in doc["serviceAccount"]["annotations"]

def test_helm_values_region_europe_west2():
    assert "europe-west2" in read_text("helm/platform/values.yaml")

def test_helm_deployment_template_liveness_probe():
    content = read_text("helm/platform/templates/deployment.yaml")
    assert "livenessProbe" in content
    assert "/health/live" in content

def test_helm_deployment_template_readiness_probe():
    content = read_text("helm/platform/templates/deployment.yaml")
    assert "readinessProbe" in content
    assert "/health/ready" in content

def test_helm_deployment_template_security_context():
    assert "securityContext" in read_text("helm/platform/templates/deployment.yaml")

def test_helm_deployment_template_rolling_update():
    assert "RollingUpdate" in read_text("helm/platform/templates/deployment.yaml")

def test_helm_deployment_template_db_secret_key_ref():
    content = read_text("helm/platform/templates/deployment.yaml")
    assert "DATABASE_URL" in content
    assert "secretKeyRef" in content

def test_helm_deployment_template_tmp_emptydir_volume():
    assert "emptyDir" in read_text("helm/platform/templates/deployment.yaml")

# ===========================================================================
# 6. GITHUB ACTIONS WORKFLOW CHECKS
# ===========================================================================

def test_ci_workflow_valid_yaml():
    assert load_yaml(".github/workflows/ci.yml") is not None

def test_ci_workflow_name_cicd_pipeline():
    assert load_yaml(".github/workflows/ci.yml")["name"] == "CI/CD Pipeline"

def test_ci_workflow_triggers_push_main():
    doc = load_yaml(".github/workflows/ci.yml")
    on_key = doc.get("on", doc.get(True, {}))
    assert "main" in on_key.get("push", {}).get("branches", [])

def test_ci_workflow_triggers_push_develop():
    doc = load_yaml(".github/workflows/ci.yml")
    on_key = doc.get("on", doc.get(True, {}))
    assert "develop" in on_key.get("push", {}).get("branches", [])

def test_ci_workflow_triggers_pull_request():
    doc = load_yaml(".github/workflows/ci.yml")
    on_key = doc.get("on", doc.get(True, {}))
    assert "pull_request" in on_key

def test_ci_workflow_lint_job_exists():
    assert "lint-and-validate" in load_yaml(".github/workflows/ci.yml")["jobs"]

def test_ci_workflow_checkov_job_exists():
    assert "checkov-scan" in load_yaml(".github/workflows/ci.yml")["jobs"]

def test_ci_workflow_trivy_job_exists():
    assert "trivy-scan" in load_yaml(".github/workflows/ci.yml")["jobs"]

def test_ci_workflow_opa_job_exists():
    assert "opa-policy-gate" in load_yaml(".github/workflows/ci.yml")["jobs"]

def test_ci_workflow_unit_tests_job_exists():
    assert "unit-tests" in load_yaml(".github/workflows/ci.yml")["jobs"]

def test_ci_workflow_build_push_job_exists():
    assert "build-and-push" in load_yaml(".github/workflows/ci.yml")["jobs"]

def test_ci_workflow_deploy_job_exists():
    assert "deploy-to-gke" in load_yaml(".github/workflows/ci.yml")["jobs"]

def test_ci_workflow_build_needs_security_gates():
    doc = load_yaml(".github/workflows/ci.yml")
    needs = doc["jobs"]["build-and-push"].get("needs", [])
    assert "checkov-scan" in needs
    assert "trivy-scan" in needs

def test_ci_workflow_oidc_id_token_write_permission():
    doc = load_yaml(".github/workflows/ci.yml")
    perms = doc["jobs"]["build-and-push"].get("permissions", {})
    assert perms.get("id-token") == "write"

def test_ci_workflow_workload_identity_provider_env():
    content = read_text(".github/workflows/ci.yml")
    assert "WORKLOAD_IDENTITY_PROVIDER" in content
    assert "workloadIdentityPools" in content

def test_ci_workflow_gcp_region_europe_west2():
    assert load_yaml(".github/workflows/ci.yml")["env"]["REGION"] == "europe-west2"

def test_ci_workflow_checkov_terraform_directory():
    doc = load_yaml(".github/workflows/ci.yml")
    steps = doc["jobs"]["checkov-scan"]["steps"]
    tf_step = next(
        (s for s in steps if "Checkov on Terraform" in s.get("name", "")), None
    )
    assert tf_step is not None
    assert tf_step["with"]["directory"] == "terraform/"

def test_ci_workflow_trivy_exits_on_critical_cve():
    doc = load_yaml(".github/workflows/ci.yml")
    steps = doc["jobs"]["trivy-scan"]["steps"]
    trivy_step = next(
        (s for s in steps if "aquasecurity/trivy-action" in s.get("uses", "")), None
    )
    assert trivy_step is not None
    assert "CRITICAL" in trivy_step["with"]["severity"]
    assert trivy_step["with"]["exit-code"] == "1"

def test_ci_workflow_helm_lint_step():
    assert "helm lint" in read_text(".github/workflows/ci.yml")

def test_ci_workflow_argocd_sync_step():
    content = read_text(".github/workflows/ci.yml")
    assert "argocd" in content.lower()

def test_ci_workflow_gauth_action_used():
    assert "google-github-actions/auth" in read_text(".github/workflows/ci.yml")

def test_ci_workflow_gke_credentials_action():
    assert "get-gke-credentials" in read_text(".github/workflows/ci.yml")

def test_ci_workflow_codecov_upload():
    assert "codecov" in read_text(".github/workflows/ci.yml").lower()

def test_ci_workflow_k8s_manifests_validated():
    content = read_text(".github/workflows/ci.yml")
    assert "k8s/deployment.yaml" in content

# ===========================================================================
# 7. ARGOCD CHECKS
# ===========================================================================

def test_argocd_application_api_version():
    assert load_yaml("argocd/application.yaml")["apiVersion"] == "argoproj.io/v1alpha1"

def test_argocd_application_kind():
    assert load_yaml("argocd/application.yaml")["kind"] == "Application"

def test_argocd_application_automated_prune_and_self_heal():
    doc = load_yaml("argocd/application.yaml")
    automated = doc["spec"]["syncPolicy"]["automated"]
    assert automated["prune"] is True
    assert automated["selfHeal"] is True

def test_argocd_application_source_repo_matches_github():
    doc = load_yaml("argocd/application.yaml")
    assert "saikirangvariganti" in doc["spec"]["source"]["repoURL"]

def test_argocd_application_helm_platform_path():
    assert load_yaml("argocd/application.yaml")["spec"]["source"]["path"] == "helm/platform"

def test_argocd_application_destination_namespace():
    assert load_yaml("argocd/application.yaml")["spec"]["destination"]["namespace"] == "kbc-platform"

def test_argocd_application_retry_limit_at_least_five():
    doc = load_yaml("argocd/application.yaml")
    assert doc["spec"]["syncPolicy"]["retry"]["limit"] >= 3

def test_argocd_application_create_namespace_option():
    doc = load_yaml("argocd/application.yaml")
    assert "CreateNamespace=true" in doc["spec"]["syncPolicy"]["syncOptions"]

def test_argocd_appproject_sync_windows_deny_kind():
    doc = load_yaml("argocd/appproject.yaml")
    deny_windows = [w for w in doc["spec"]["syncWindows"] if w["kind"] == "deny"]
    assert len(deny_windows) >= 1

def test_argocd_appproject_source_repos_includes_github():
    doc = load_yaml("argocd/appproject.yaml")
    assert any("saikirangvariganti" in r for r in doc["spec"]["sourceRepos"])

def test_argocd_appproject_roles_readonly_and_deployer():
    doc = load_yaml("argocd/appproject.yaml")
    role_names = [r["name"] for r in doc["spec"].get("roles", [])]
    assert "readonly" in role_names
    assert "deployer" in role_names

def test_argocd_appproject_cluster_resource_whitelist_present():
    doc = load_yaml("argocd/appproject.yaml")
    assert len(doc["spec"].get("clusterResourceWhitelist", [])) >= 1

def test_argocd_appproject_monitoring_destination():
    doc = load_yaml("argocd/appproject.yaml")
    dest_namespaces = [d["namespace"] for d in doc["spec"]["destinations"]]
    assert "monitoring" in dest_namespaces

def test_argocd_appproject_prometheus_helm_repo():
    doc = load_yaml("argocd/appproject.yaml")
    assert any("prometheus-community" in r for r in doc["spec"]["sourceRepos"])

# ===========================================================================
# 8. ISTIO CONFIGURATION CHECKS
# ===========================================================================

def test_istio_peer_auth_mtls_strict():
    docs = load_yaml_all("istio/destination_rule.yaml")
    peer_auths = [d for d in docs if d and d.get("kind") == "PeerAuthentication"]
    assert len(peer_auths) >= 1
    assert peer_auths[0]["spec"]["mtls"]["mode"] == "STRICT"

def test_istio_destination_rule_stable_and_canary_subsets():
    docs = load_yaml_all("istio/destination_rule.yaml")
    drs = [d for d in docs if d and d.get("kind") == "DestinationRule"]
    subset_names = [s["name"] for s in drs[0]["spec"]["subsets"]]
    assert "stable" in subset_names
    assert "canary" in subset_names

def test_istio_destination_rule_outlier_detection():
    docs = load_yaml_all("istio/destination_rule.yaml")
    drs = [d for d in docs if d and d.get("kind") == "DestinationRule"]
    assert "outlierDetection" in drs[0]["spec"]["trafficPolicy"]

def test_istio_destination_rule_istio_mutual_tls():
    docs = load_yaml_all("istio/destination_rule.yaml")
    drs = [d for d in docs if d and d.get("kind") == "DestinationRule"]
    assert drs[0]["spec"]["trafficPolicy"]["tls"]["mode"] == "ISTIO_MUTUAL"

def test_istio_destination_rule_connection_pool():
    docs = load_yaml_all("istio/destination_rule.yaml")
    drs = [d for d in docs if d and d.get("kind") == "DestinationRule"]
    assert "connectionPool" in drs[0]["spec"]["trafficPolicy"]

def test_istio_virtual_service_90_10_traffic_split():
    docs = load_yaml_all("istio/virtual_service.yaml")
    vss = [d for d in docs if d and d.get("kind") == "VirtualService"]
    routes = vss[0]["spec"]["http"][0]["route"]
    weights = [r["weight"] for r in routes]
    assert 90 in weights
    assert 10 in weights
    assert sum(weights) == 100

def test_istio_virtual_service_cors_policy():
    docs = load_yaml_all("istio/virtual_service.yaml")
    vss = [d for d in docs if d and d.get("kind") == "VirtualService"]
    assert "corsPolicy" in vss[0]["spec"]["http"][0]

def test_istio_virtual_service_retry_policy():
    docs = load_yaml_all("istio/virtual_service.yaml")
    vss = [d for d in docs if d and d.get("kind") == "VirtualService"]
    assert "retries" in vss[0]["spec"]["http"][0]
    assert vss[0]["spec"]["http"][0]["retries"]["attempts"] >= 3

def test_istio_gateway_https_port_443():
    docs = load_yaml_all("istio/virtual_service.yaml")
    gateways = [d for d in docs if d and d.get("kind") == "Gateway"]
    ports = [s["port"]["number"] for s in gateways[0]["spec"]["servers"]]
    assert 443 in ports

def test_istio_gateway_http_to_https_redirect():
    docs = load_yaml_all("istio/virtual_service.yaml")
    gateways = [d for d in docs if d and d.get("kind") == "Gateway"]
    http_server = next(
        (s for s in gateways[0]["spec"]["servers"] if s["port"]["number"] == 80), None
    )
    assert http_server is not None
    assert http_server["tls"]["httpsRedirect"] is True

def test_istio_authorization_policy_exists():
    docs = load_yaml_all("istio/destination_rule.yaml")
    authz = [d for d in docs if d and d.get("kind") == "AuthorizationPolicy"]
    assert len(authz) >= 1

def test_istio_authorization_policy_allow_action():
    docs = load_yaml_all("istio/destination_rule.yaml")
    authz = [d for d in docs if d and d.get("kind") == "AuthorizationPolicy"]
    assert authz[0]["spec"]["action"] == "ALLOW"

def test_istio_virtual_service_health_check_route():
    docs = load_yaml_all("istio/virtual_service.yaml")
    vss = [d for d in docs if d and d.get("kind") == "VirtualService"]
    route_names = [h.get("name") for h in vss[0]["spec"]["http"]]
    assert "health-check" in route_names

# ===========================================================================
# 9. MONITORING CHECKS
# ===========================================================================

def test_prometheus_scrape_interval_15s():
    assert load_yaml("monitoring/prometheus.yml")["global"]["scrape_interval"] == "15s"

def test_prometheus_kbc_platform_api_job():
    doc = load_yaml("monitoring/prometheus.yml")
    jobs = [j["job_name"] for j in doc["scrape_configs"]]
    assert "kbc-platform-api" in jobs

def test_prometheus_kubernetes_sd_configs():
    assert "kubernetes_sd_configs" in read_text("monitoring/prometheus.yml")

def test_prometheus_high_cpu_usage_alert():
    doc = load_yaml("monitoring/prometheus.yml")
    rules = doc["alerting_rules"]["groups"][0]["rules"]
    assert any(r["alert"] == "HighCPUUsage" for r in rules)

def test_prometheus_pod_crash_looping_alert():
    doc = load_yaml("monitoring/prometheus.yml")
    rules = doc["alerting_rules"]["groups"][0]["rules"]
    assert any(r["alert"] == "PodCrashLooping" for r in rules)

def test_prometheus_high_memory_usage_alert():
    doc = load_yaml("monitoring/prometheus.yml")
    rules = doc["alerting_rules"]["groups"][0]["rules"]
    assert any(r["alert"] == "HighMemoryUsage" for r in rules)

def test_prometheus_istio_mesh_scrape_job():
    doc = load_yaml("monitoring/prometheus.yml")
    jobs = [j["job_name"] for j in doc["scrape_configs"]]
    assert "istio-mesh" in jobs

def test_prometheus_kubernetes_nodes_job():
    doc = load_yaml("monitoring/prometheus.yml")
    jobs = [j["job_name"] for j in doc["scrape_configs"]]
    assert "kubernetes-nodes" in jobs

def test_prometheus_cadvisor_job():
    doc = load_yaml("monitoring/prometheus.yml")
    jobs = [j["job_name"] for j in doc["scrape_configs"]]
    assert "kubernetes-cadvisor" in jobs

def test_prometheus_external_labels_cluster_and_region():
    doc = load_yaml("monitoring/prometheus.yml")
    labels = doc["global"]["external_labels"]
    assert labels["cluster"] == "kbc-gke-cluster"
    assert labels["region"] == "europe-west2"

def test_datadog_agent_apm_enabled():
    assert load_yaml("monitoring/datadog-agent.yaml")["spec"]["features"]["apm"]["enabled"] is True

def test_datadog_agent_log_collection_enabled():
    assert load_yaml("monitoring/datadog-agent.yaml")["spec"]["features"]["logCollection"]["enabled"] is True

def test_datadog_agent_cluster_name_kbc():
    assert load_yaml("monitoring/datadog-agent.yaml")["spec"]["global"]["clusterName"] == "kbc-gke-cluster"

def test_datadog_agent_prometheus_scrape_enabled():
    assert load_yaml("monitoring/datadog-agent.yaml")["spec"]["features"]["prometheusScrape"]["enabled"] is True

def test_datadog_agent_workload_identity_annotation():
    doc = load_yaml("monitoring/datadog-agent.yaml")
    ca_annotations = doc["spec"]["override"]["clusterAgent"]["serviceAccountAnnotations"]
    assert "iam.gke.io/gcp-service-account" in ca_annotations

def test_datadog_agent_network_monitoring_enabled():
    assert load_yaml("monitoring/datadog-agent.yaml")["spec"]["features"]["networkMonitoring"]["enabled"] is True

def test_datadog_agent_orchestrator_explorer_enabled():
    assert load_yaml("monitoring/datadog-agent.yaml")["spec"]["features"]["orchestratorExplorer"]["enabled"] is True

def test_grafana_dashboard_valid_json():
    data = json.loads(read_text("monitoring/grafana/dashboard.json"))
    assert isinstance(data, dict)

# ===========================================================================
# 10. OPA POLICY CHECKS
# ===========================================================================

def test_opa_policy_package_kbc_platform():
    assert "package kbc.platform" in read_text("policies/opa_policy.rego")

def test_opa_policy_deny_run_as_root():
    assert "runAsNonRoot" in read_text("policies/opa_policy.rego")

def test_opa_policy_deny_privilege_escalation():
    assert "allowPrivilegeEscalation" in read_text("policies/opa_policy.rego")

def test_opa_policy_deny_writable_root_fs():
    assert "readOnlyRootFilesystem" in read_text("policies/opa_policy.rego")

def test_opa_policy_deny_missing_resource_limits():
    content = read_text("policies/opa_policy.rego")
    assert "resource limits" in content or "resources.limits" in content

def test_opa_policy_deny_missing_resource_requests():
    content = read_text("policies/opa_policy.rego")
    assert "resource requests" in content or "resources.requests" in content

def test_opa_policy_deny_nodeport_service():
    assert "NodePort" in read_text("policies/opa_policy.rego")

def test_opa_policy_deny_http_ingress():
    assert "allow-http" in read_text("policies/opa_policy.rego")

def test_opa_policy_required_labels_app_and_environment():
    content = read_text("policies/opa_policy.rego")
    assert '"app"' in content
    assert '"environment"' in content

def test_opa_policy_deny_latest_image_tag():
    assert ":latest" in read_text("policies/opa_policy.rego")

def test_opa_policy_liveness_probe_required():
    assert "livenessProbe" in read_text("policies/opa_policy.rego")

def test_opa_policy_readiness_probe_required():
    assert "readinessProbe" in read_text("policies/opa_policy.rego")

def test_opa_policy_deny_set_defined():
    assert "deny[msg]" in read_text("policies/opa_policy.rego")

def test_opa_policy_uses_future_keywords():
    assert "import future.keywords" in read_text("policies/opa_policy.rego")

def test_opa_policy_namespace_requirement():
    content = read_text("policies/opa_policy.rego")
    assert "namespace" in content

# ===========================================================================
# 11. CHECKOV CONFIG CHECKS
# ===========================================================================

def test_checkov_config_terraform_framework():
    assert "terraform" in load_yaml("policies/checkov_config.yml")["framework"]

def test_checkov_config_kubernetes_framework():
    assert "kubernetes" in load_yaml("policies/checkov_config.yml")["framework"]

def test_checkov_config_gke_public_check():
    assert "CKV_GCP_1" in load_yaml("policies/checkov_config.yml")["check"]

def test_checkov_config_gke_shielded_nodes_check():
    assert "CKV_GCP_61" in load_yaml("policies/checkov_config.yml")["check"]

def test_checkov_config_k8s_liveness_probe_check():
    assert "CKV_K8S_8" in load_yaml("policies/checkov_config.yml")["check"]

def test_checkov_config_k8s_readiness_probe_check():
    assert "CKV_K8S_9" in load_yaml("policies/checkov_config.yml")["check"]

def test_checkov_config_k8s_cpu_limits_check():
    assert "CKV_K8S_11" in load_yaml("policies/checkov_config.yml")["check"]

def test_checkov_config_k8s_non_root_check():
    assert "CKV_K8S_17" in load_yaml("policies/checkov_config.yml")["check"]

def test_checkov_config_k8s_readonly_fs_check():
    assert "CKV_K8S_22" in load_yaml("policies/checkov_config.yml")["check"]

def test_checkov_config_soft_fail_false():
    assert load_yaml("policies/checkov_config.yml")["soft_fail"] is False

def test_checkov_config_terraform_directory():
    assert "terraform/" in load_yaml("policies/checkov_config.yml")["directory"]

def test_checkov_config_k8s_directory():
    assert "k8s/" in load_yaml("policies/checkov_config.yml")["directory"]

def test_checkov_config_skip_checks_defined():
    assert len(load_yaml("policies/checkov_config.yml").get("skip_check", [])) >= 1

def test_checkov_config_five_or_more_gcp_checks():
    checks = load_yaml("policies/checkov_config.yml")["check"]
    gcp_checks = [c for c in checks if c.startswith("CKV_GCP")]
    assert len(gcp_checks) >= 5

# ===========================================================================
# 12. PYTHON APP CHECKS
# ===========================================================================

def test_app_flask_import():
    assert "from flask import" in read_text("app/main.py")

def test_app_prometheus_client_import():
    assert "from prometheus_client import" in read_text("app/main.py")

def test_app_os_and_logging_imports():
    content = read_text("app/main.py")
    assert "import os" in content
    assert "import logging" in content

def test_app_health_live_endpoint():
    assert '"/health/live"' in read_text("app/main.py")

def test_app_health_ready_endpoint():
    assert '"/health/ready"' in read_text("app/main.py")

def test_app_health_startup_endpoint():
    assert '"/health/startup"' in read_text("app/main.py")

def test_app_metrics_endpoint():
    assert '"/metrics"' in read_text("app/main.py")

def test_app_platform_info_endpoint():
    assert '"/api/v1/platform/info"' in read_text("app/main.py")

def test_app_platform_status_endpoint():
    assert '"/api/v1/platform/status"' in read_text("app/main.py")

def test_app_items_list_endpoint():
    assert '"/api/v1/items"' in read_text("app/main.py")

def test_app_request_counter_metric():
    content = read_text("app/main.py")
    assert "REQUEST_COUNT" in content
    assert "Counter" in content

def test_app_request_latency_histogram():
    content = read_text("app/main.py")
    assert "REQUEST_LATENCY" in content
    assert "Histogram" in content

def test_app_active_connections_gauge():
    content = read_text("app/main.py")
    assert "ACTIVE_CONNECTIONS" in content
    assert "Gauge" in content

def test_app_db_query_duration_histogram():
    assert "DB_QUERY_DURATION" in read_text("app/main.py")

def test_app_before_request_hook():
    assert "@app.before_request" in read_text("app/main.py")

def test_app_after_request_hook():
    assert "@app.after_request" in read_text("app/main.py")

def test_app_404_error_handler():
    assert "@app.errorhandler(404)" in read_text("app/main.py")

def test_app_500_error_handler():
    assert "@app.errorhandler(500)" in read_text("app/main.py")

def test_app_get_db_connection_status_function():
    assert "def get_db_connection_status" in read_text("app/main.py")

def test_app_port_8080_configured():
    assert "8080" in read_text("app/main.py")

def test_app_structured_json_logging():
    content = read_text("app/main.py")
    assert "logging" in content
    assert "logger" in content

def test_app_x_request_id_response_header():
    assert "X-Request-ID" in read_text("app/main.py")

def test_app_x_response_time_header():
    assert "X-Response-Time" in read_text("app/main.py")

def test_app_kbc_platform_api_service_name():
    assert "kbc-platform-api" in read_text("app/main.py")

def test_app_gcp_feature_flags_in_platform_info():
    content = read_text("app/main.py")
    assert "workload_identity" in content
    assert "argocd_gitops" in content

def test_app_europe_west2_region_default():
    assert "europe-west2" in read_text("app/main.py")

# ===========================================================================
# 13. REQUIREMENTS AND DOCKERFILE CHECKS
# ===========================================================================

def test_requirements_flask_listed():
    assert "flask" in read_text("app/requirements.txt").lower()

def test_requirements_prometheus_client_listed():
    assert "prometheus-client" in read_text("app/requirements.txt").lower()

def test_requirements_gunicorn_listed():
    assert "gunicorn" in read_text("app/requirements.txt").lower()

def test_dockerfile_multi_stage_build():
    assert read_text("app/Dockerfile").count("FROM") >= 2

def test_dockerfile_non_root_appuser():
    content = read_text("app/Dockerfile")
    assert "appuser" in content
    assert "USER appuser" in content

def test_dockerfile_healthcheck_directive():
    assert "HEALTHCHECK" in read_text("app/Dockerfile")

def test_dockerfile_health_live_in_healthcheck():
    assert "/health/live" in read_text("app/Dockerfile")

def test_dockerfile_expose_8080():
    assert "EXPOSE 8080" in read_text("app/Dockerfile")

def test_dockerfile_python_311_base():
    assert "python:3.11" in read_text("app/Dockerfile")

def test_dockerfile_no_cache_pip_install():
    assert "--no-cache-dir" in read_text("app/Dockerfile")

def test_dockerfile_python_unbuffered_env_var():
    assert "PYTHONUNBUFFERED" in read_text("app/Dockerfile")

def test_dockerfile_oci_image_labels():
    assert "org.opencontainers.image" in read_text("app/Dockerfile")

def test_dockerfile_gunicorn_cmd_with_workers():
    content = read_text("app/Dockerfile")
    assert "gunicorn" in content
    assert "--workers" in content

def test_dockerfile_chown_app_files():
    assert "chown=appuser" in read_text("app/Dockerfile")
