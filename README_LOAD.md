# Chargement PostgreSQL : 0.6_load.py

L'étape finale de ce pipeline ETL consiste à injecter les données de la Zone Silver dans notre Data Warehouse (PostgreSQL) tournant sur Docker.

## 1. Sécurité et Variables d'Environnement

Afin de protéger les identifiants de la base de données, un fichier `.env` est utilisé. Ce fichier contient les paramètres de connexion :
- `DB_USER` : Utilisateur (ex. postgres)
- `DB_PASSWORD` : Mot de passe
- `DB_HOST` : Adresse du serveur (localhost pour Docker)
- `DB_PORT` : Port (5432)
- `DB_NAME` : Nom de la base de données (immovision_db)

Le script charge ces variables via la librairie `python-dotenv`.

## 2. Processus d'injection (SQLAlchemy)

Le script utilise `SQLAlchemy` pour assurer le pont entre Pandas et SQL.
- **Table cible** : `elysee_listings_silver`
- **Méthode** : `df.to_sql(..., if_exists='replace', index=False)`

## 3. Idempotence

L'argument `if_exists='replace'` permet de relancer le script indéfiniment sans créer de doublons ni d'erreurs de clé primaire. La table est recréée à chaque exécution avec les données les plus fraîches du Data Lake.

## 4. Preuve d'Exécution (Capture d'écran)

> [!IMPORTANT]
> Après avoir lancé `0.6_load.py`, assurez-vous de vérifier la présence de la table `elysee_listings_silver` dans pgAdmin ou via un client SQL.

![Data Warehouse PostgreSQL — table elysee_listings_silver](docs/screenshots/postgres_data_warehouse.png)
*(Note: Remplacez par votre capture d'écran réelle dans le dossier docs/screenshots/)*
