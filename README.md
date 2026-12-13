# k8s-ci-demo-app

Aplicação web simples em **Python (FastAPI)** para treinar fluxo completo de **CI (GitHub Actions)** integrado ao **CD GitOps (Argo CD)** no cluster Kubernetes (`k8s-lab`).

## Endpoints

| Rota | Descrição |
| --- | --- |
| `GET /` | Retorna nome da aplicação, `version`, `commit_sha`, `hostname` do pod e `status` |
| `GET /healthz` | Healthcheck (`{"status": "healthy"}`) para probes do Kubernetes |

## Desenvolvimento local

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt

# Lint, SAST e testes
ruff check .
ruff format --check .
bandit -r app/
pytest --cov=app --cov-report=term-missing

# Executar API localmente
uvicorn app.main:app --reload --port 8000
```

## Esteira CI/CD (`.github/workflows/ci.yml`)

1. **PRs e Pushes (`main`):**
   - `commit-lint`: valida Conventional Commits no título de PRs.
   - `secret-scan`: varredura de segredos com TruffleHog.
   - `code-quality`: `ruff` (lint/format), `bandit` (SAST) e `pytest` com cobertura.
   - `docker-lint`: `hadolint` no `Dockerfile`.
2. **Apenas em Push na `main`:**
   - `build-and-push`: build multi-stage, scan de vulnerabilidades com **Trivy** (`CRITICAL`/`HIGH`) e push no Docker Hub com tags `sha-<commit>` e `latest`.
   - `update-gitops`: atualiza a tag da imagem em `ericsonbarbosa/k8s-gitops-lab` (`manifests/ci-demo-app.yaml`) para o Argo CD realizar o deploy automático.

## Secrets necessários no GitHub

Configure em **Settings → Secrets and variables → Actions** deste repositório:

| Secret | Descrição |
| --- | --- |
| `DOCKERHUB_USERNAME` | Seu usuário no Docker Hub |
| `DOCKERHUB_TOKEN` | Access Token gerado no Docker Hub (com permissão Read & Write) |
| `GITOPS_REPO_TOKEN` | Fine-grained PAT do GitHub com permissão `Contents: Read and write` no repositório `k8s-gitops-lab` |
