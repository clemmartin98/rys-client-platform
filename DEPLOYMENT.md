# Guide de Déploiement

## Prérequis

- Docker & Docker Compose
- Google Cloud SDK (pour la configuration)
- Variables d'environnement configurées

## Configuration

1. Copier le fichier d'environnement :
```bash
cp env.example .env
```

2. Remplir les variables dans `.env` :
   - Configuration Google Cloud
   - Configuration Auth0
   - URLs de l'application

## Déploiement Local

### Avec Docker Compose

```bash
docker-compose up -d
```

L'application sera accessible :
- Frontend: http://localhost:8080
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

### Sans Docker

#### Backend
```bash
cd backend
pip install -r requirements.txt
python run.py
```

#### Frontend
```bash
cd frontend
# Utiliser un serveur HTTP simple
python -m http.server 8080
```

## Déploiement Production

### Google Cloud Run

1. Build et push des images Docker
2. Déployer avec Cloud Run
3. Configurer les variables d'environnement dans Cloud Run

### Variables d'environnement requises

Toutes les variables listées dans `env.example` doivent être configurées.

## Sécurité

- Ne jamais commiter le fichier `.env`
- Utiliser Secret Manager pour les secrets en production
- Activer HTTPS en production
- Configurer CORS correctement

