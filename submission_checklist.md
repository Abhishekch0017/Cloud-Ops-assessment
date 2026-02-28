# AIRMAN Cloud Ops Intern Assessment — Submission Checklist

## Candidate Info
Name: Abhishek
Assessment Level: Level 1 + Level 2
Level 2 Option: CI/CD (GitHub Actions)

## What I Implemented

### Level 1
- [x] Mini service APIs
- [x] Dockerized service
- [x] Infrastructure as Code (Terraform)
- [x] Cost optimization report
- [x] Observability notes
- [x] Security/secrets approach
- [x] Ops runbook
- [x] README setup instructions

### Level 2
- [x] Option B — CI/CD pipeline

## Local Run
pip install -r requirements.txt
python app/main.py

## Docker
docker build -t skynet .
docker run -p 3000:3000 skynet

## API Validation
- [x] GET /health
- [x] POST /events
- [x] GET /events
- [x] metrics-demo endpoint

## Known Limitations
1. SQLite used for simplicity
2. Pilot-scale only
3. No authentication layer
4. Single-region setup
5. Basic monitoring simulation

## AI Tool Usage
- ChatGPT used for guidance
- All endpoints manually tested