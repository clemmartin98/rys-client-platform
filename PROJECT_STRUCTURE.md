# Structure du Projet

## Arborescence

```
rys-client-platform/
├── backend/                    # API FastAPI
│   ├── app/
│   │   ├── api/               # Routes API
│   │   │   ├── __init__.py
│   │   │   ├── auth.py        # Authentification OAuth
│   │   │   └── consumption.py # Endpoints consommation
│   │   ├── core/              # Configuration et utilitaires
│   │   │   ├── __init__.py
│   │   │   ├── config.py      # Configuration depuis .env
│   │   │   ├── database.py    # Initialisation BigQuery/Firestore
│   │   │   ├── security.py    # Sécurité OAuth/JWT
│   │   │   └── dependencies.py # Dépendances FastAPI
│   │   ├── models/            # Modèles Pydantic
│   │   │   ├── __init__.py
│   │   │   ├── client.py
│   │   │   ├── consumption.py
│   │   │   ├── member.py
│   │   │   └── sharing_operation.py
│   │   ├── repositories/      # Accès données avec requêtes paramétrées
│   │   │   ├── __init__.py
│   │   │   ├── client.py      # Repository Firestore
│   │   │   ├── consumption.py # Repository BigQuery
│   │   │   └── member.py      # Repository BigQuery
│   │   ├── __init__.py
│   │   └── main.py            # Application FastAPI principale
│   ├── requirements.txt
│   ├── Dockerfile
│   └── run.py
├── frontend/                   # Interface web
│   ├── static/
│   │   ├── css/
│   │   │   ├── main.css       # Styles dashboard
│   │   │   └── login.css      # Styles login
│   │   ├── js/
│   │   │   ├── config.js      # Configuration
│   │   │   ├── api.js         # Client API
│   │   │   ├── charts.js      # Gestion graphiques
│   │   │   ├── dashboard.js   # Logique dashboard
│   │   │   └── login.js       # Logique login
│   │   └── images/            # Images statiques
│   ├── templates/
│   │   ├── index.html         # Page dashboard
│   │   └── login.html         # Page connexion
│   ├── Dockerfile
│   └── nginx.conf
├── .gitignore
├── docker-compose.yml
├── env.example                 # Exemple variables d'environnement
├── README.md
├── DEPLOYMENT.md
└── PROJECT_STRUCTURE.md
```

## Caractéristiques

### Backend

- **FastAPI** : Framework API moderne et performant
- **Requêtes paramétrées** : Toutes les requêtes BigQuery/Firestore utilisent des paramètres pour la sécurité
- **OAuth 2.0** : Authentification via Auth0
- **Variables d'environnement** : Configuration sécurisée via `.env`
- **Structure modulaire** : Séparation claire des responsabilités

### Frontend

- **HTML/CSS/JS vanilla** : Pas de framework lourd, performance optimale
- **Chart.js** : Graphiques interactifs
- **Design responsive** : Compatible mobile et desktop
- **Dashboard consommation** : Visualisation des données énergétiques

### Sécurité

- Requêtes paramétrées pour prévenir les injections SQL
- Authentification OAuth 2.0
- Variables d'environnement pour les secrets
- CORS configuré
- Validation des données avec Pydantic

## Améliorations apportées

1. **Requêtes paramétrées** : Toutes les requêtes BigQuery utilisent `ScalarQueryParameter` (référence: https://docs.cloud.google.com/bigquery/docs/parameterized-queries)
2. **Structure propre** : Code organisé selon les bonnes pratiques
3. **Configuration centralisée** : Variables d'environnement via Pydantic Settings
4. **Séparation frontend/backend** : Architecture claire
5. **Docker ready** : Prêt pour le déploiement

