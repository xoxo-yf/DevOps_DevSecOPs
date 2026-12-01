
• Git (pour envoyer le code sur GitHub)
• Python 3.10+
• Docker Desktop (ou Docker Engine + Docker Compose sous Linux)
• VS Code 

1/ python -m venv venv
2/venv\Scripts\activate
3/pip install fastapi uvicorn pytest httpx


# Projet DevOps & DevSecOps – Pipeline CI/CD (P31)

Application web conteneurisée (FastAPI + Keycloak) déployée automatiquement via GitHub Actions et Docker.

## Lancement en local
```bash
docker compose up --build -d
```
- API : http://localhost:8000
- Documentation Swagger : http://localhost:8000/docs
- IAM Keycloak : http://localhost:8080



1. Ouvrez un terminal PowerShell et placez-vous à la racine du disque C:\ :powershell
cd C:\
mkdir actions-runner
cd actions-runner

2. Sur votre dépôt GitHub (https://github.com), allez dans Settings > Actions > Runners > New self-hosted runner > Windows.
3. Copiez-collez les commandes affichées par GitHub dans votre terminal C:\actions-runner :
	• Le téléchargement (Invoke-WebRequest...)
	• L'extraction (Add-Type...)
	• La configuration (./config.cmd --url ...)

Lancez l'agent :powershell
./run.cmd