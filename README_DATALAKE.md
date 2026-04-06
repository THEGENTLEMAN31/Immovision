# ImmoVision 360 : Architecture du Data Lake

Ce document décrit l'organisation du stockage et les conventions de nommage utilisées pour le projet ImmoVision 360.

## 1. Zones de Données

Le Data Lake est divisé en deux zones distinctes :

### Zone "Bronze" (Brute) : `data/raw/`
Cette zone contient les données dans leur format original d'acquisition :
- `data/raw/tabular/listings.csv` et `reviews.csv`
- `data/raw/images/` : Images au format `.jpg` (identifiées par l'ID de l'annonce).
- `data/raw/texts/` : Commentaires agrégés au format `.txt`.

### Zone "Silver" (Traitée) : `data/processed/`
Cette zone contient les données filtrées, nettoyées et enrichies :
- `filtered_elysee.csv` : Résultat de l'extraction stratégique (0.4_extract.py).
- `transformed_elysee.csv` : Résultat de la transformation et enrichissement IA (0.5_transform.py).

## 2. Pipeline ETL

Le passage de la Zone Bronze à la Zone Silver s'effectue via un pipeline de trois scripts :

1.  **Extract (0.4_extract.py)** : Filtrage géographique et sélection des features utiles.
2.  **Transform (0.5_transform.py)** : Nettoyage (NaN, formats) et inférence IA (scores Vision/NLP).
3.  **Load (0.6_load.py)** : Injection dans le Data Warehouse PostgreSQL.

## 3. Conventions de nommage
- Les IDs utilisés pour les noms de fichiers images et textes correspondent à la colonne `id` de la table SQL.
- Les scores IA sont normés entre -1 et 1.
- La table SQL finale dans PostgreSQL se nomme `elysee_listings_silver`.
