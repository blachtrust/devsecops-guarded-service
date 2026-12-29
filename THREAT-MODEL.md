# Threat Model: Guarded Cloud Order & Policy Service

## 1. Architecture & Trust Boundaries
- **Boundary 1 (Public Internet -> API Container):** Untrusted user/client requests enter the Python service.
- **Boundary 2 (API Container -> Private Database):** Authenticated application traffic connects to PostgreSQL (Port 5432) inside a private subnet.
- **Boundary 3 (GitHub Repo -> CI/CD Runner):** Proposed Pull Requests are tested by GitHub Actions before merging to `main`.

## 2. Assets to Protect
1. Customer Order Records & Private S3 Reports
2. Database & Cloud Credentials
3. Application Source Code & CI/CD Pipeline Integrity

## 3. STRIDE Threats, Risk Scores (Likelihood x Impact) & Controls
| ID | STRIDE Category | Threat Description | L | I | Score | Mitigation Control | Verification Test |
|---|---|---|---|---|---|---|---|
| T1 | Elevation of Privilege | Overbroad IAM policy (`*`) allows full cloud access | 2 | 3 | 6 | Least-privilege IAM (`s3:GetObject` on one bucket only) | `policy_auditor.py` & `Checkov` |
| T2 | Information Disclosure | Database port 5432 exposed to `0.0.0.0/0` (4.29B IPs) | 2 | 3 | 6 | SG allows TCP 5432 only from `app` Security Group ID | `Checkov` & Terraform review |
| T3 | Tampering / Supply Chain | Compromised dependency or modified release artifact | 2 | 3 | 6 | CycloneDX SBOM, `pip-audit`, SHA-256 & OpenSSL signature | CI `pip-audit` & `openssl verify` |
| T4 | Script Injection (CI) | Malicious PR title executes shell commands in CI | 2 | 3 | 6 | Pass PR title via `env:` variable, `contents: read` token | `.github/workflows` review |
| T5 | Elevation / Container Escape | Container runs as `root` with writable filesystem | 2 | 3 | 6 | Non-root `USER 10001`, `readOnlyRootFilesystem: true` | `Trivy` & `Checkov` K8s scan |
