# 🛠️ TP Phase 2 : Du Data Lake au Data Warehouse "ImmoVision 360"

## Contexte du Projet
Ce projet consiste à transformer la "Matière Brute" de la zone Bronze (Data Lake) en une "Intelligence Décisionnelle" dans la zone Silver (Data Warehouse). L'objectif est de filtrer, nettoyer, enrichir via l'IA et charger les données dans PostgreSQL pour permettre des analyses avancées pour la Ville de Paris.

## Structure du Répertoire
L'arborescence physique du projet suit une hiérarchie stricte et standardisée :
```text
/ImmoVision360_DataLake
├── /data
│   ├── /raw                 # Zone "Bronze" (Inchangée)
│   │   ├── /tabular         # listings.csv, reviews.csv
│   │   ├── /images          # [ID].jpg
│   │   └── /texts           # [ID].txt
│   └── /processed           # Zone "Silver"
│       ├── filtered_elysee.csv     # Généré par 04_extract.py
│       └── transformed_elysee.csv  # Généré par 05_transform.py
├── /scripts
│   ├── 01_ingestion_images.py      # Phase 1
│   ├── 02_ingestion_textes.py      # Phase 1
│   ├── 03_sanity_check.py          # Phase 1
│   ├── 04_extract.py               # Filtrage & Sélection (Pandas)
│   ├── 05_transform.py             # Nettoyage & IA Scores
│   └── 06_load.py                  # Injection PostgreSQL (SQLAlchemy)
├── EDA.ipynb                        # Notebook d'Analyse Exploratoire
├── rapport_final_Mairie.md          # Rapport de synthèse (à exporter en PDF)
├── requirements.txt                 # Dépendances Python
├── .env                            # Configuration DB (DB_USER, DB_PASSWORD)
├── .env.example                    # Exemple de configuration
├── .gitignore                      # Exclusion des données lourdes et secrets
├── README_DATALAKE.md              # Description de l'architecture
├── README_EXTRACT.md               # Justification des features
├── README_DATAPROFILING.md        # Audit du fichier filtré
├── README_TRANSFORM.md             # Documentation des transformations
├── README_LOAD.md                  # Documentation du chargement SQL
└── README.md                       # Documentation du Pipeline
```

## Notice d'Exécution

### 1. Prérequis
Installez les bibliothèques nécessaires dans votre environnement virtuel :
```bash
pip install -r requirements.txt
```

### 2. Configuration
Créez un fichier `.env` à la racine (voir `.env.example`) avec vos identifiants PostgreSQL (Docker) :
```text
DB_USER=postgres
DB_PASSWORD=votre_mot_de_passe
DB_HOST=localhost
DB_PORT=5432
DB_NAME=immovision_db
```

### 3. Lancement du Pipeline ETL (Phase 2)

1.  **Extraction :** Filtre le quartier Élysée et sélectionne les colonnes stratégiques.
    ```bash
    python scripts/04_extract.py
    ```
2.  **Transformation :** Nettoie les données et génère des scores IA (Standardization & Neighborhood Impact).
    ```bash
    python scripts/05_transform.py
    ```
3.  **Chargement :** Injecte les données Silver dans PostgreSQL (table `elysee_listings_silver`).
    ```bash
    python scripts/06_load.py
    ```

## Hypothèses Métiers (Phase 2)
- **Économique :** Analyse de la concentration des biens via `calculated_host_listings_count`.
- **Sociale :** Analyse du lien social via le NLP et les taux de réponse.
- **Visuelle :** Analyse de la standardisation des logements via la Vision par ordinateur.

## Idempotence et Sécurité
- Le pipeline est **idempotent** : vous pouvez relancer chaque script sans corrompre les données ou créer des doublons.
- Les **secrets** sont protégés via `.env` et exclus de Git via `.gitignore`.
