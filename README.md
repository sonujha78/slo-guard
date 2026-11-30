# SLO-Guard

SLO-driven progressive delivery platform on Kubernetes with GitOps, canary rollouts, automated rollback, and supply-chain security.

> Status: in progress. This README is updated as each step is completed.

## What it does

- Builds, scans, signs, and pushes container images with GitHub Actions
- Deploys through Argo CD (GitOps)
- Releases with Argo Rollouts canary strategy
- Rolls back automatically when SLOs (error rate, latency) are breached
- Enforces security policies with Kyverno
- Monitors with Prometheus, Grafana, Loki, and Alertmanager

## Tech stack

Kubernetes (kind), Terraform, GitHub Actions, Trivy, Syft, Cosign, Argo CD, Argo Rollouts, Helm, Kustomize, Kyverno, Sealed Secrets, Prometheus, Grafana, Loki, Sloth, k6

## Roadmap

- [ ] Microservices
- [ ] Terraform and kind cluster
- [ ] CI pipeline
- [ ] Helm and Kustomize
- [ ] Argo CD
- [ ] Observability
- [ ] Progressive delivery
- [ ] SLOs
- [ ] Policy and secrets
- [ ] Failure tests
- [ ] Final docs

## License

MIT
