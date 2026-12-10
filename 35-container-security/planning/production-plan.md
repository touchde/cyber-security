# Container and Kubernetes Security — Production Plan

How we make this course: an English book chapter for each lesson, plus one full book. No slides, video scripts, or Khmer (the author's rule for this repository). The lessons are in the [lesson plan](section-plan.md).

**The learner:** finished Cloud Security (34). **Prerequisites:** Docker Desktop with 8 GB, kind or k3d, kubectl.

## Teaching Style

- **Isolation explained.**
- **Prevent and detect.**
- **Policies as code.**
- **Assessed at the end.**

## What Is Different in This Course

| Topic                | What it means for the lessons         |
| -------------------- | ------------------------------------- |
| **Checker language** | added when lesson 1 starts: manifests |
| **Clusters**         | `cs-k8s-*`                            |

## Milestones

| Milestone | Lessons | Notes                                                                                          |
| --------- | ------- | ---------------------------------------------------------------------------------------------- |
| 0         | —       | **Get ready:** this plan, the look (theme, logo, cover), the checker for course 35 (manifests) |
| 1         | 1–3     | **English book, all lessons**, each checked (0 errors) and overlap-checked                     |
| 2         | —       | The full English book (`--book`), with `book/` front matter                                    |
| 3         | —       | The author's review                                                                            |

## Decisions

| Decision | Answer                                                                                         |
| -------- | ---------------------------------------------------------------------------------------------- |
| Outline  | The draft's 13 lessons became 13 chapters with 52 topics (2026-12-10, for the author's review) |
| Lessons  | 3 lessons (16, 16, 20 topics); book only                                                       |
| Tools    | Trivy, cosign, Kubescape, Kyverno, Cilium, Falco                                               |
| Look     | New: theme `container-security`, Red Hat Text and Monaspace Xenon, a krama cover               |

## Risks

| Risk                       | What we do            |
| -------------------------- | --------------------- |
| Overlap with devops course | Security focus here   |
| Memory                     | One cluster at a time |
