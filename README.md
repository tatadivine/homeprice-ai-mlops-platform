# HomePrice AI   MLOps Portfolio Foundation

Bengaluru home-price prediction model, its feature order and the original Google Colab notebook, and prepares the FastAPI inference service for later AWS MLOps work.

## Included now
- FastAPI inference API and browser UI.
- Original Colab notebook and trained model artifacts.
- Model manifest with version metadata and SHA-256 integrity check.
- JSON structured request logs and X-Request-ID correlation.
- Liveness/readiness, model metadata and locations endpoints.
- Basic process-local Prometheus metrics at `/metrics`.
- Dockerfile: Python 3.11, non-root user and health check.
- Docker Compose: read-only root filesystem, dropped Linux capabilities and no-new-privileges.
- API tests and scaffolding for Terraform, CI/CD, monitoring, security and recovery.

See `docs/IMPLEMENTATION_STATUS.md` for implemented versus planned features.

## Model facts
The supplied scikit-learn LinearRegression model expects 243 features: total_sqft, bath, bhk, then one-hot neighbourhood columns. The notebook groups low-frequency neighbourhoods into `other` and removes that dummy column. Target values are Indian lakh rupees. The raw CSV was not uploaded; inference works from the trained model. Unknown locations map to all-zero location features, so select a known neighbourhood. This is a learning/portfolio estimate, not a formal property valuation. Pickle can execute code when loaded; only use trusted artifacts. The checksum detects changes, not malicious provenance.

## Local macOS run
Python 3.11 is recommended for scikit-learn 1.6.1. From the extracted project root:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r backend/requirements.txt
cp .env.example .env
uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload
```

UI: http://127.0.0.1:8000    API docs: http://127.0.0.1:8000/docs

Operational endpoints: `/api/health/live`, `/api/health/ready`, `/api/model`, `/api/locations`, `/api/predict`, `/metrics`. Run tests with `pytest -q`.

## Docker run
Install and start Docker Desktop, then run from the project root:

```bash
cp .env.example .env
docker compose build
docker compose up
```

Open http://localhost:8000. Stop with Ctrl+C; `docker compose down` removes the container.

## Roadmap
1. Validate local app and Docker. 2. Terraform VPC/network/ECR/S3/RDS/ECS. 3. Dev/staging/production and remote state. 4. ECS Fargate behind ALB. 5. GitHub Actions test/build/scan/push/deploy/rollback. 6. CloudWatch logs/dashboards/alarms. 7. IAM, Secrets Manager, KMS and image scanning. 8. Artifact/database backup and recovery test. 9. AWS Budgets and cost controls. These AWS capabilities are not provisioned in this release.

Never commit `.env`, AWS credentials, Terraform state or secrets. Use GitHub OIDC for future AWS deployment rather than long-lived keys. Restrict CORS before public deployment.
