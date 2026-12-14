• Git (pour envoyer le code sur GitHub)
• Python 3.10+
• Docker Desktop (ou Docker Engine + Docker Compose sous Linux)
• VS Code

1/ python -m venv venv
2/venv\Scripts\activate
3/pip install fastapi uvicorn pytest httpx

# Projet DevOps & DevSecOps – Pipeline CI/CD (P31)

![Pipeline CI/CD](https://github.com)
![Docker](https://shields.io)
![FastAPI](https://shields.io)

Application web conteneurisée (**FastAPI** + **Keycloak IAM**) avec intégration continue, analyse de sécurité (**Trivy**) et déploiement automatique via **GitHub Actions** et **Docker Hub**.

---

## Architecture du Pipeline (4 étapes)

À chaque `push` sur la branche `main`, GitHub Actions exécute automatiquement :

1. **Tests Unitaires** : Lancement de `pytest` pour valider le bon fonctionnement des endpoints.
2. **Sécurité (DevSecOps)** : Scan des vulnérabilités OS et bibliothèques de l'image Docker via **Trivy**.
3. **Build & Push** : Construction de l'image Docker et publication sur Docker Hub (`nata261/web-app`) avec double tag (`latest` + `SHA` du commit).
4. **Déploiement Continu** : Mise à jour automatique du conteneur de production sur le serveur cible via Docker Compose.

---

## Lancement en local

```bash
docker compose up --build -d
```

- **API Web** : http://localhost:8000
- **Documentation Swagger / OpenAPI** : http://localhost:8000/docs
- **Gestion des identités (Keycloak IAM)** : http://localhost:8080

---

## Procédure de Rollback (Retour arrière en cas d'incident)

Chaque image déployée est versionnée de manière unique grâce au hash SHA de son commit Git sur Docker Hub (`nata261/web-app:<COMMIT_SHA>`).

En cas d'anomalie détectée après une mise en ligne, suivez ces 4 étapes pour revenir instantanément à la version stable précédente :

1. **Récupérer le hash du dernier commit stable** sur l'historique GitHub (ex: `c7e745...`).
2. **Ouvrir le répertoire de production** sur le serveur cible :
   ```powershell
   cd C:\Users\Desktop\prod
   ```
3. **Basculer sur l'image précédente** (via le script `.\rollback.ps1 <COMMIT_SHA>` ou manuellement) :
   ```powershell
   "IMAGE_TAG=<HASH_COMMIT_STABLE>" | Out-File -FilePath .env -Encoding utf8
   docker compose pull web
   docker compose up -d web
   ```
4. **Vérifier le rétablissement du service** sur `http://localhost:8000/health`.

---

## Livrables ( L2)

- **Fiche de veille technologique** : _([Lien vers `/docs`](https://docs.google.com/document/d/1n-BO91sOPHbj9UChV-4G1Am7LHsvKJ_HyN1PdpKo0Gs/edit?tab=t.0))_
- **Article tutoriel** : _([Lien vers / Dev.to](https://dev.to/xoxoyf/automatiser-et-securiser-le-deploiement-dune-api-fastapi-avec-github-actions-docker-et-trivy-2a6h))_

- **Contribution communautaire** : _([Lien vers GitHub](https://github.com/xoxo-yf/DevOps_DevSecOPs))_


