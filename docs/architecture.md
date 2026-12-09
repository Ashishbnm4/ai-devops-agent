# AI-Powered Self-Healing DevOps Agent

## 1. Project Overview

The AI-Powered Self-Healing DevOps Agent is an intelligent automation system designed to monitor applications, detect failures, analyze application logs, and perform automated recovery.

The main objective of this project is to reduce manual intervention in application monitoring and infrastructure management.

The agent will continuously monitor application health, identify abnormal conditions, investigate potential problems using AI, and take appropriate recovery actions.

## 2. Project Objectives

- Automate application health monitoring.
- Detect application failures and abnormal behavior.
- Analyze application logs using AI.
- Automatically recover unhealthy applications.
- Reduce downtime and manual intervention.
- Provide monitoring dashboards and system reports.

## 3. Technology Stack

- Python – DevOps Agent Development
- Docker – Application Containerization
- Kubernetes (Kind) – Container Orchestration
- Prometheus – Monitoring and Metrics Collection
- Grafana – Monitoring Dashboard
- Jenkins – CI/CD Automation
- Terraform – Infrastructure as Code
- Microsoft Azure – Cloud Deployment


## 4. System Workflow

The AI DevOps Agent will follow these steps:

1. Application Deployment: Deploy a sample web application inside a Docker container.
2. Kubernetes Orchestration: Run the application inside a local Kubernetes cluster using Kind.
3. Monitoring: Prometheus continuously collects application health and performance metrics.
4. Failure Detection: The DevOps Agent checks application health and identifies failures.
5. Log Analysis: The agent collects application logs and uses AI to investigate potential issues.
6. Automated Recovery: The agent performs appropriate recovery actions when failures are detected.
7. Health Verification: The agent verifies whether the application has recovered successfully.
8. Visualization: Grafana displays application health and monitoring information.