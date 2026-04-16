# MLOps Labs - Rishi Jain (2022BCD0007)

This repository contains the code used for the MLOps lab sequence.

## Workflow files
- `.github/workflows/lab2_experiments.yml` - Lab 2 experiment tracking
- `.github/workflows/lab3_docker.yml` - Lab 3 Docker build, validation, and push
- `.github/workflows/lab4_deploy.yml` - Lab 4 CI/CD with metric comparison
- `.github/workflows/lab8_dvc.yml` - Lab 8 DVC + MinIO remote pipeline

## Jenkins files
- `Dockerfile.jenkins` - Lab 5 custom Jenkins image
- `Jenkinsfile` / `jenkins/Jenkinsfile.lab6` - Lab 6 Jenkins CI/CD pipeline
- `jenkins/Jenkinsfile.lab7` - Lab 7 Jenkins inference validation pipeline

## MLflow
- `lab9_mlflow/deploy_lab9.sh` - Lab 9 Kind + Helm deployment
- `lab9_mlflow/train_with_mlflow.py` - MLflow tracking script
