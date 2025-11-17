# RaYSun Client Platform

Plateforme web de production pour la gestion et la visualisation des données énergétiques.

## 🏗️ Architecture

```
rys-client-platform/
├── backend/              # API FastAPI
│   ├── app/             # Application principale
│   │   ├── api/         # Routes API
│   │   ├── core/        # Configuration, sécurité
│   │   ├── models/      # Modèles Pydantic
│   │   ├── services/    # Logique métier
│   │   └── repositories/# Accès données
│   └── requirements.txt
├── frontend/            # Interface web
│   ├── static/          # CSS, JS, images
│   └── templates/       # HTML templates
├── .env.example         # Exemple de configuration
├── docker-compose.yml   # Déploiement local
└── README.md
```

## 🚀 Installation

### Prérequis

- Python 3.9+
- Node.js 18+ (pour le build frontend si nécessaire)
- Docker & Docker Compose (optionnel)

### Configuration

1. Copier le fichier d'environnement :
```bash
cp .env.example .env
```

2. Remplir les variables d'environnement dans `.env`

3. Installer les dépendances :
```bash
cd backend
pip install -r requirements.txt
```

### Démarrage

#### Mode développement

```bash
# Backend API
cd backend
uvicorn app.main:app --reload --port 8000

# Frontend (serveur statique)
cd frontend
python -m http.server 8080
```

#### Mode production avec Docker

```bash
docker-compose up -d
```

## 📝 Variables d'environnement

Voir `.env.example` pour la liste complète des variables requises.

## 🔐 Authentification

L'application utilise OAuth 2.0 avec Auth0 pour l'authentification.

## 📊 Dashboard

Le dashboard affiche les données de consommation énergétique avec :
- Vue mensuelle agrégée
- Vue quotidienne détaillée
- Vue horaire (sur sélection)
- Métriques clés

## 🛠️ Technologies

- **Backend**: FastAPI, Python 3.9+
- **Frontend**: HTML5, CSS3, JavaScript (vanilla)
- **Base de données**: Google BigQuery, Firestore
- **Authentification**: OAuth 2.0 (Auth0)
- **Charts**: Chart.js

## 📄 Licence

Propriétaire - RaYSun

