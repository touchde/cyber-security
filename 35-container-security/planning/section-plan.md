# Container and Kubernetes Security — Lesson Plan

How the 13 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 13 chapters with 62 topics, merged into 4 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Cloud Security (34). The learner leaves able to explain container isolation; secure Docker hosts and images; scan images and produce SBOMs; prevent and detect escapes; explain Kubernetes architecture and its threats; write least-privilege RBAC, network policies, and Pod Security; manage secrets; detect runtime threats with Falco; and assess a cluster with Kubescape.

**Decisions (2026-12-10):**

- **Local clusters:** kind or k3d on Docker Desktop (`cs-k8s-*`), with Cilium for network policies.
- **Escapes and cluster threats as defence:** explained from public advisories and training clusters (Kubernetes Goat named), each paired with the setting that prevents it and the Falco rule that detects it.
- **Tools:** Trivy 0.77, Grype, Syft, cosign, Docker Bench, Kubescape 4.0, kube-bench, Kyverno, Falco, Vault 2.2.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic             | Taught in full in                             |
| ----------------- | --------------------------------------------- |
| Linux internals   | Linux for Security (03)                       |
| Cloud             | Cloud Security (34)                           |
| CI/CD             | Secure Development and DevSecOps (32)         |
| Runtime detection | Detection Engineering and Threat Hunting (26) |

## Lessons

| #   | Lesson                                                        | Outline chapters  | Topics |
| --- | ------------------------------------------------------------- | ----------------- | ------ |
| 1   | Isolation and Docker                                          | 1, 2              | 11     |
| 2   | Images, Scanning, and Escapes                                 | 3, 4, 5           | 14     |
| 3   | Kubernetes, Threats, and RBAC                                 | 6, 7, 8           | 15     |
| 4   | Network Policies, Pod Security, Secrets, Falco, and a Project | 9, 10, 11, 12, 13 | 22     |

### Lesson 1 — Isolation and Docker (chapters 1, 2)

Book sections: 1 Namespaces; 2 cgroups; 3 Capabilities; 4 seccomp; 5 AppArmor and SELinux for containers; 6 Containers against VMs; 7 The Docker daemon and its socket; 8 Rootless Docker; 9 Running as a non-root user; 10 Read-only file systems and resource limits; 11 Docker Bench for Security.

Steps: namespaces with `lsns`; cgroups; capabilities dropped; a seccomp profile; AppArmor for a container; containers against VMs; the Docker socket risk; rootless Docker; non-root users; read-only file systems and limits; Docker Bench.

### Lesson 2 — Images, Scanning, and Escapes (chapters 3, 4, 5)

Book sections: 1 Minimal and distroless bases; 2 Multi-stage builds; 3 No secrets in layers; 4 Pinning base images by digest; 5 Signing images; 6 How scanners find vulnerabilities; 7 Trivy; 8 Grype; 9 SBOMs for images; 10 Scanning in CI and registries; 11 Why escapes happen: privileged containers, mounts, kernel bugs; 12 Escape cases from public advisories; 13 Preventing escapes; 14 Detecting escape attempts.

Steps: a distroless multi-stage image pinned by digest and signed with cosign; Trivy and Grype scans; an SBOM; scanning in CI; escape causes explained with the settings that prevent them and how attempts are detected.

### Lesson 3 — Kubernetes, Threats, and RBAC (chapters 6, 7, 8)

Book sections: 1 Control plane and nodes; 2 The API server; 3 etcd; 4 The kubelet; 5 Pods, deployments, and services; 6 The Kubernetes threat model; 7 How clusters are breached in public reports; 8 Exposed dashboards and APIs; 9 Over-privileged service accounts; 10 Detecting and blocking each path; 11 Roles and ClusterRoles; 12 Bindings; 13 Least privilege; 14 Service account tokens; 15 Auditing RBAC.

Steps: a kind cluster's control plane, API server, etcd, and kubelet; workloads; the threat model; breach patterns from public reports with detections; roles, ClusterRoles, and bindings written; service account tokens; RBAC audited.

### Lesson 4 — Network Policies, Pod Security, Secrets, Falco, and a Project (chapters 9, 10, 11, 12, 13)

Book sections: 1 Default allow and default deny; 2 Writing policies; 3 Cilium; 4 Calico; 5 Testing policies; 6 Pod Security Standards; 7 Pod Security Admission; 8 Security contexts; 9 Kyverno; 10 OPA Gatekeeper in short; 11 Kubernetes secrets and their limits; 12 Encryption at rest; 13 External Secrets and Vault; 14 Sealed Secrets; 15 Runtime detection; 16 Falco rules; 17 Kubernetes audit logs; 18 Responding to alerts; 19 Assessment with Kubescape and kube-bench; 20 Fixes; 21 Monitoring; 22 Report.

Steps: Cilium default-deny policies tested; Calico named; Pod Security Admission, security contexts, and Kyverno; Gatekeeper in short; secrets encrypted at rest and from Vault; Sealed Secrets; Falco rules firing on a shell in a container; audit logs; the project: Kubescape and kube-bench assessment, fixes, monitoring, and report.

## Promises Between Lessons

| Made in | Promise            | Kept in                                       |
| ------- | ------------------ | --------------------------------------------- |
| 34      | Managed Kubernetes | 3                                             |
| 4       | Runtime detections | Detection Engineering and Threat Hunting (26) |
