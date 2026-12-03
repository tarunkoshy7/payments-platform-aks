# payments-platform-aks

A small payments platform running on Kubernetes, built to show a production-style DevOps setup end to end: Helm, GitOps with Argo CD, CI security scanning, secrets management, observability, load testing and backup/restore, deployed to Azure AKS with Terraform.

## Status

Work in progress:

- [ ] Portal service (FastAPI)
- [ ] Payments and core services, local run with Docker Compose
- [ ] Shared Helm chart on k3d
- [ ] CI with Trivy and SonarCloud, GitOps with Argo CD
- [ ] Secrets, monitoring and alerting
- [ ] Load testing and backup/restore
- [ ] Terraform and AKS

## Architecture

```mermaid
flowchart LR
  User --> portal
  portal --> payments --> stripe-mock
  payments --> core --> db[(Postgres)]
  portal --> core
```
