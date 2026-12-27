# HomePrice AI — MLOps Platform

An end-to-end machine learning application for Bengaluru house-price
prediction, powered by FastAPI, Scikit-learn, Docker, Amazon ECR,
Amazon ECS Fargate and GitHub Actions.

## 1. Project Overview

HomePrice AI provides a web interface and REST API for estimating
Bengaluru property prices using a trained machine learning model.

The platform includes:

- FastAPI inference backend.
- Browser-based frontend.
- Trained Scikit-learn model.
- Model metadata and SHA-256 integrity verification.
- Docker containerization.
- Automated API tests.
- GitHub Actions CI/CD.
- Amazon ECR image registry.
- Amazon ECS Fargate deployment.
- Application Load Balancer integration.
- Health and readiness endpoints.
- Structured request logging.
- Basic Prometheus metrics.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Backend | Python 3.11, FastAPI |
| Machine Learning | Scikit-learn |
| Frontend | HTML, CSS, JavaScript |
| Containerization | Docker |
| Container Registry | Amazon ECR |
| Container Orchestration | Amazon ECS Fargate |
| Cloud Provider | AWS |
| CI/CD | GitHub Actions |
| Authentication | GitHub OIDC |
| Logging | AWS CloudWatch |
| Testing | Pytest |

## 3. Project Structure

```text
homeprice-ai-mlops-platform/
│
├── .github/
│   └── workflows/
│       └── ci-cd.yml
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── model_service.py
│   │   ├── schemas.py
│   │   └── observability.py
│   │
│   ├── model/
│   │   ├── banglore_home_prices_model.pickle
│   │   ├── columns.json
│   │   └── model_manifest.json
│   │
│   ├── requirements.txt
│   └── run.sh
│
├── ecs/
│   └── task-definition.json
│
├── frontend/
│   ├── index.html
│   ├── styles.css
│   └── app.js
│
├── tests/
│   ├── conftest.py
│   └── test_api.py
│
├── docs/
│   └── IMPLEMENTATION_STATUS.md
│
├── notebooks/
│   └── homePricePrediction_with_Google_Drive_export.ipynb
│
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .env.example
└── README.md