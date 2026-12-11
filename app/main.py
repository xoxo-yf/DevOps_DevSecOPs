from fastapi import FastAPI

app = FastAPI(
    title="API Projet DevOps",
    description="Application de démonstration pour le pipeline CI/CD P31",
    version="1.0.0"
)

@app.get("/")
def read_root():
    return {"status": "online", "message": "Déploiement CI/CD automatisé operationnel !"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
