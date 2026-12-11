# Secure CI/CD Pipeline

[![Security Validate](https://github.com/bukx/secure-cicd-pipeline/actions/workflows/validate.yml/badge.svg?branch=main&event=push)](https://github.com/bukx/secure-cicd-pipeline/actions/workflows/validate.yml?query=branch%3Amain+event%3Apush)

DevSecOps pipeline focused on shift-left security, runtime secret management, container scanning, DAST, and compliance automation. The repo shows how a delivery workflow can enforce security gates without treating security as a separate afterthought.

![Architecture Diagram](docs/architecture.png)

## Why this repo matters

This project stands out because it ties secure delivery to real controls: secret detection, SAST, container scanning, DAST, Vault-backed secrets, and host hardening. It reads like a platform security workflow, not just a list of tools.

## Security stages

| Stage | Tooling |
|---|---|
| Secret detection | gitleaks |
| SAST | Semgrep |
| Container scanning | Trivy |
| DAST | OWASP ZAP |
| Secret delivery | HashiCorp Vault |
| Compliance hardening | Ansible |
| Reporting | Python-generated outputs |

## What is included

- GitLab CI pipeline definitions under `.gitlab-ci/`
- CIS Level 1 hardening automation under `ansible/`
- scanning policies and configs under `security-tools/`
- Vault policies under `vault/`
- documentation and reporting assets under `docs/`
- GitHub workflow automation under `.github/`

## Quick start

```bash
# Run individual tools against a checked-out application
semgrep scan --config=p/owasp-top-ten path/to/app/
gitleaks detect --source=. --config=security-tools/gitleaks/.gitleaks.toml
trivy image myapp:latest --severity HIGH,CRITICAL
```

The GitLab definition at `.gitlab-ci/pipeline.yml` is a template. Configure the
GitLab project to use it, provide the application under `app/` and its
`docker/Dockerfile`, and use a Docker-in-Docker runner configured to share
`/certs/client` with the Docker service for TLS.

Builds, static scans, container scans, and reports run without deployment
credentials. Trivy scans the image artifact produced by the build.

- Set `DAST_TARGET_URL` to run the staging scan. Reports label DAST as skipped
  when the URL is unset.
- Set the protected GitLab variable `PUBLISH_IMAGE=true` and enable the GitLab
  container registry to publish from the default branch after scans pass.
- Set the protected GitLab variable `DEPLOY_PRODUCTION=true` after configuring
  the Vault and ECS deployment environment. Production deployment also requires
  publishing and a successful staging scan.

## Repository layout

```text
.
|-- .gitlab-ci/           # GitLab CI pipeline definitions
|-- ansible/             # CIS hardening automation
|-- docs/                # compliance reports and supporting docs
|-- security-tools/      # gitleaks, Semgrep, Trivy, and ZAP config
|-- vault/               # Vault policies
`-- .github/             # validation workflows
```

## What this demonstrates

- secure software delivery with enforceable gates
- secret handling without hard-coded credentials
- layered testing across static, container, and dynamic analysis
- infrastructure hardening as part of the release path instead of a separate manual step
