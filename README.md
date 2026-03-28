# 🛠️ TP Phase 1 : Ingénierie du Data Lake "ImmoVision 360"

## Contexte du Projet
Ce projet consiste à mettre en place la zone "Bronze" (Raw Data) d'un Data Lake dédié à l'analyse de la gentrification du quartier de l'Élysée (Paris) via les données Inside Airbnb. L'objectif est de collecter et certifier la donnée brute de manière reproductible et éthique.

## Structure du Répertoire
L'arborescence physique du projet suit une hiérarchie stricte et standardisée :
```text
/ImmoVision360_DataLake
├── /data
│   └── /raw
│       ├── /tabular
│       │   ├── listings.csv          # Données des annonces (Source)
│       │   └── reviews.csv           # Historique des commentaires (Source)
│       ├── /images                 # Pixels redimensionnés (Généré)
│       └── /texts                  # Corpus textuel par annonce (Généré)
├── /scripts
│   ├── 00_data.ipynb               # Exploration initiale
│   ├── 01_ingestion_images.py      # Ingestion et traitement des images
│   ├── 02_ingestion_textes.py      # Ingestion et nettoyage NLP
│   └── 03_sanity_check.py          # Audit et contrôle qualité
├── .gitignore                      # Exclusion des données lourdes
└── README.md                       # Documentation technique
```

## Notice d'Exécution
Pour reproduire l'ingestion de la donnée, suivez ces étapes :

1.  **Prérequis :**
    Installez les bibliothèques nécessaires :
    ```bash
    pip install pandas requests Pillow
    ```

2.  **Lancement du script 1 (Images) :**
    Télécharge, redimensionne (320x320) et enregistre les images pour le quartier "Élysée".
    ```bash
    python scripts/01_ingestion_images.py
    ```

3.  **Lancement du script 2 (Textes) :**
    Regroupe et nettoie les commentaires par annonce au format `.txt`.
    ```bash
    python scripts/02_ingestion_textes.py
    ```

4.  **Lancement du script 3 (Audit) :**
    Vérifie la cohérence du Data Lake et génère le rapport d'audit.
    ```bash
    python scripts/03_sanity_check.py
    ```

## Audit des Données (Résultats du Sanity Check)
*Note : Ces résultats dépendent de l'exécution complète des scripts sur votre machine locale.*

- **Total annonces CSV (Quartier Élysée) :** À renseigner après exécution (env. 1650)
- **Total images téléchargées :** À renseigner (Ex: 1580)
- **Taux de complétion (Images) :** À renseigner (Ex: 95.7%)
- **Fichiers textes générés :** À renseigner

## Analyse des Pertes (Déperdition)
Dans tout pipeline d'ingestion Big Data, une déperdition est possible entre le catalogue théorique (CSV) et le stockage physique. Voici les raisons techniques identifiées pour notre projet :
- **Liens morts (Erreur 404) :** Airbnb change fréquemment les URLs de ses images, rendant certains liens obsolètes.
- **Blocages Serveur :** Malgré le `rate-limiting` et le `User-Agent`, certains serveurs de cache CDN peuvent limiter l'accès.
- **Annonces sans avis :** Pour les textes, certaines annonces n'ont aucun commentaire dans `reviews.csv`, ce qui est normal pour des biens récents.
- **Filtrage Éthique :** Seules les annonces géographiquement situées à "Élysée" sont conservées pour limiter l'empreinte de stockage.

## Audit Éthique et Légal
Notre démarche respecte les 4 Règles d'Or de la Courtoisie Numérique :
- **Identification :** Utilisation d'un User-Agent explicite.
- **Rate Limiting :** Pause de 0.5s entre chaque appel pour ne pas saturer les serveurs d'Airbnb.
- **Idempotence :** Vérification de l'existence locale avant tout téléchargement pour éviter les requêtes inutiles.
- **Conformité :** Utilisation de données Open Data Inside Airbnb (Creative Commons).
