#!/bin/bash
echo "Building Docker containers..."
docker-compose build

echo "Starting Docker Compose stack..."
docker-compose up -d

echo "Running security scans..."
docker-compose run bandit
docker-compose run snyk

echo "OWASP ZAP scan running in background. Check zap_report/zap_report.html for results."

echo "To access the CLI, run: docker-compose run app"
echo "Logs are available in ./logs/app.log"
