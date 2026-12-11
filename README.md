# Secure CI/CD Pipeline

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
GitLab project to use it and supply the application, Dockerfile, staging URL,
and deployment credentials for the target environment.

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
