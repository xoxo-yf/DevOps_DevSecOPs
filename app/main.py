from fastapi import FastAPI

app = FastAPI(
    title="API Projet DevOps ESTI",
    description="Application de démonstration pour le pipeline CI/CD P31",
    version="1.0.0"
)

@app.get("/")
def read_root():
    return {"status": "online", "message": "Déploiement CI/CD réussi !"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
