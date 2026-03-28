package kbc.platform

import future.keywords.in
import future.keywords.if
import future.keywords.every

# =============================================================================
# KBC Technologies - OPA Security & Compliance Policies
# Enforces security standards for all Kubernetes resources
# =============================================================================

default allow = false

# Allow if no deny rules triggered
allow if {
    count(deny) == 0
}

# =============================================================================
# Deployment Policies
# =============================================================================

deny[msg] if {
    input.kind == "Deployment"
    not input.spec.template.spec.securityContext.runAsNonRoot
    msg := sprintf("Deployment '%v' must have runAsNonRoot=true in pod security context", [input.metadata.name])
}

deny[msg] if {
    input.kind == "Deployment"
    container := input.spec.template.spec.containers[_]
    not container.securityContext.allowPrivilegeEscalation == false
    msg := sprintf("Container '%v' in Deployment '%v' must set allowPrivilegeEscalation=false", [container.name, input.metadata.name])
}

deny[msg] if {
    input.kind == "Deployment"
    container := input.spec.template.spec.containers[_]
    not container.securityContext.readOnlyRootFilesystem
    msg := sprintf("Container '%v' in Deployment '%v' must have readOnlyRootFilesystem=true", [container.name, input.metadata.name])
}

deny[msg] if {
    input.kind == "Deployment"
    container := input.spec.template.spec.containers[_]
    not container.resources.limits
    msg := sprintf("Container '%v' in Deployment '%v' must have resource limits defined", [container.name, input.metadata.name])
}

deny[msg] if {
    input.kind == "Deployment"
    container := input.spec.template.spec.containers[_]
    not container.resources.requests
    msg := sprintf("Container '%v' in Deployment '%v' must have resource requests defined", [container.name, input.metadata.name])
}

deny[msg] if {
    input.kind == "Deployment"
    container := input.spec.template.spec.containers[_]
    not container.readinessProbe
    msg := sprintf("Container '%v' in Deployment '%v' must have a readiness probe", [container.name, input.metadata.name])
}

deny[msg] if {
    input.kind == "Deployment"
    container := input.spec.template.spec.containers[_]
    not container.livenessProbe
    msg := sprintf("Container '%v' in Deployment '%v' must have a liveness probe", [container.name, input.metadata.name])
}

# Image must not use latest tag
deny[msg] if {
    input.kind == "Deployment"
    container := input.spec.template.spec.containers[_]
    endswith(container.image, ":latest")
    msg := sprintf("Container '%v' in Deployment '%v' must not use the ':latest' image tag", [container.name, input.metadata.name])
}

# Must have namespace set
deny[msg] if {
    input.kind in ["Deployment", "Service", "Ingress"]
    not input.metadata.namespace
    msg := sprintf("Resource '%v' of kind '%v' must have a namespace set", [input.metadata.name, input.kind])
}

# =============================================================================
# Service Policies
# =============================================================================

deny[msg] if {
    input.kind == "Service"
    input.spec.type == "NodePort"
    msg := sprintf("Service '%v' must not use NodePort type — use ClusterIP or LoadBalancer", [input.metadata.name])
}

# =============================================================================
# Ingress Policies
# =============================================================================

deny[msg] if {
    input.kind == "Ingress"
    annotation := input.metadata.annotations["kubernetes.io/ingress.allow-http"]
    annotation != "false"
    msg := sprintf("Ingress '%v' must disable HTTP — set annotation kubernetes.io/ingress.allow-http=false", [input.metadata.name])
}

# =============================================================================
# Label Policies
# =============================================================================

required_labels := {"app", "environment"}

deny[msg] if {
    input.kind in ["Deployment", "Service", "Ingress"]
    label := required_labels[_]
    not input.metadata.labels[label]
    msg := sprintf("Resource '%v' of kind '%v' must have the '%v' label", [input.metadata.name, input.kind, label])
}

# =============================================================================
# Network Policy
# =============================================================================

deny[msg] if {
    input.kind == "NetworkPolicy"
    count(input.spec.ingress) == 0
    count(input.spec.egress) == 0
    not input.spec.podSelector == {}
    msg := sprintf("NetworkPolicy '%v' has no ingress or egress rules — this blocks all traffic", [input.metadata.name])
}
