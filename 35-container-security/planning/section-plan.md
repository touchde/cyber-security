# Container and Kubernetes Security — Lesson Plan

How the 13 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 13 lessons became 13 chapters with 52 topics, merged into 3 lessons.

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
| 1   | Isolation, Docker, Images, and Scanning                       | 1, 2, 3, 4        | 16     |
| 2   | Escapes, Kubernetes, Threats, and RBAC                        | 5, 6, 7, 8        | 16     |
| 3   | Network Policies, Pod Security, Secrets, Falco, and a Project | 9, 10, 11, 12, 13 | 20     |

### Lesson 1 — Isolation, Docker, Images, and Scanning (chapters 1, 2, 3, 4)

Book sections: 1 Namespaces; 2 cgroups; 3 Capabilities and seccomp; 4 Containers against VMs; 5 The Docker daemon and its socket; 6 Rootless Docker; 7 Running as non-root; 8 Docker Bench for Security; 9 Minimal and distroless bases; 10 Multi-stage builds; 11 No secrets in layers; 12 Signing images; 13 How scanners find vulnerabilities; 14 Trivy and Grype; 15 SBOMs for images; 16 Scanning in CI and registries.

Steps: namespaces and cgroups seen with `lsns`; capabilities and seccomp; the Docker socket risk; rootless Docker; Docker Bench; a multi-stage distroless image signed with cosign; Trivy and Grype scans and an SBOM.

### Lesson 2 — Escapes, Kubernetes, Threats, and RBAC (chapters 5, 6, 7, 8)

Book sections: 1 Why escapes happen: privileged containers, mounts, kernel bugs; 2 Escape cases from public advisories; 3 Preventing escapes; 4 Detecting escape attempts; 5 Control plane and nodes; 6 The API server and etcd; 7 Pods, deployments, and services; 8 The Kubernetes threat model; 9 How clusters are breached in public reports; 10 Exposed dashboards and APIs; 11 Over-privileged service accounts; 12 Detecting and blocking each path; 13 Roles and bindings; 14 Least privilege; 15 Service account tokens; 16 Auditing RBAC.

Steps: escape causes explained with the settings that prevent them; a kind cluster's architecture; cluster breach patterns from public reports; RBAC roles written and audited.

### Lesson 3 — Network Policies, Pod Security, Secrets, Falco, and a Project (chapters 9, 10, 11, 12, 13)

Book sections: 1 Default allow and default deny; 2 Writing policies; 3 Cilium and Calico; 4 Testing policies; 5 Pod Security Standards; 6 Pod Security Admission; 7 Kyverno and policy engines; 8 Security contexts; 9 Kubernetes secrets and their limits; 10 Encryption at rest; 11 External secrets and Vault; 12 Sealed secrets; 13 Runtime detection; 14 Falco rules; 15 Responding to alerts; 16 Kubernetes audit logs; 17 Assessment with Kubescape; 18 Fixes; 19 Monitoring; 20 Report.

Steps: Cilium default-deny policies tested; Pod Security Admission and Kyverno; secrets encrypted at rest and from Vault; Falco rules firing on a shell in a container; audit logs; the project: Kubescape assessment, fixes, monitoring, and report.

## Promises Between Lessons

| Made in | Promise            | Kept in                                       |
| ------- | ------------------ | --------------------------------------------- |
| 34      | Managed Kubernetes | 2                                             |
| 3       | Runtime detections | Detection Engineering and Threat Hunting (26) |
