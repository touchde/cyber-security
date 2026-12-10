# CONTAINER AND KUBERNETES SECURITY — TABLE OF CONTENTS

Securing Docker images and Kubernetes clusters: how containers isolate, Docker security, secure images and scanning, why escapes happen and how to prevent them, Kubernetes architecture and its threats, RBAC, network policies, Pod Security, secrets, and runtime detection with Falco.

**Before this course:** Cloud Security.

## Chapter 1: How Containers Isolate

1. Namespaces
2. cgroups
3. Capabilities
4. seccomp
5. AppArmor and SELinux for containers
6. Containers against VMs

## Chapter 2: Docker Security Basics

1. The Docker daemon and its socket
2. Rootless Docker
3. Running as a non-root user
4. Read-only file systems and resource limits
5. Docker Bench for Security

## Chapter 3: Building Secure Images

1. Minimal and distroless bases
2. Multi-stage builds
3. No secrets in layers
4. Pinning base images by digest
5. Signing images

## Chapter 4: Image Scanning

1. How scanners find vulnerabilities
2. Trivy
3. Grype
4. SBOMs for images
5. Scanning in CI and registries

## Chapter 5: Container Escapes

1. Why escapes happen: privileged containers, mounts, kernel bugs
2. Escape cases from public advisories
3. Preventing escapes
4. Detecting escape attempts

## Chapter 6: Kubernetes Architecture

1. Control plane and nodes
2. The API server
3. etcd
4. The kubelet
5. Pods, deployments, and services
6. The Kubernetes threat model

## Chapter 7: Attacking Kubernetes

1. How clusters are breached in public reports
2. Exposed dashboards and APIs
3. Over-privileged service accounts
4. Detecting and blocking each path

## Chapter 8: RBAC and Service Accounts

1. Roles and ClusterRoles
2. Bindings
3. Least privilege
4. Service account tokens
5. Auditing RBAC

## Chapter 9: Network Policies

1. Default allow and default deny
2. Writing policies
3. Cilium
4. Calico
5. Testing policies

## Chapter 10: Pod Security

1. Pod Security Standards
2. Pod Security Admission
3. Security contexts
4. Kyverno
5. OPA Gatekeeper in short

## Chapter 11: Secrets in Kubernetes

1. Kubernetes secrets and their limits
2. Encryption at rest
3. External Secrets and Vault
4. Sealed Secrets

## Chapter 12: Runtime Security With Falco

1. Runtime detection
2. Falco rules
3. Kubernetes audit logs
4. Responding to alerts

## Chapter 13: Practical Project: Harden a Cluster

1. Assessment with Kubescape and kube-bench
2. Fixes
3. Monitoring
4. Report
