# Transformation des données : 0.5_transform.py

Ce script transforme le fichier filtré (`filtered_elysee.csv`) en un fichier enrichi et nettoyé (`transformed_elysee.csv`), prêt pour l'injection en base SQL.

## 1. Nettoyage et Normalisation

Le pipeline applique les règles de nettoyage suivantes :
- **Conversion du Prix** : Extraction numérique (float) depuis le format monétaire.
- **Gestion des NaN** : 
    - `price` : Médiane (imputation statistique). *Note: Dans ce dataset d'entrée, toutes les valeurs étant à NaN, une valeur par défaut de 100.0 a été appliquée pour permettre l'exécution du pipeline. Cette variable est exclue de l'EDA finale.*
    - `host_response_time` : "N/A" pour les valeurs manquantes.
    - `host_response_rate` : 0.0 pour les NaN, sinon conversion en float (ex. "100%" -> 1.0).
- **Formatage des types** : Garantie que les colonnes numériques sont exploitables pour PostgreSQL.

## 2. Enrichissement par l'IA (Phase 2 - Simulation)

Conformément aux instructions de la Phase 2 (limites de quota), les scores IA ont été générés aléatoirement parmi les valeurs {-1, 0, 1}.

| Feature | Type IA | Signification des scores |
| :--- | :--- | :--- |
| **Standardization_Score** | Vision (Image) | **1** : Industrialisé (Standardisé) • **0** : Personnel (Habité) • **-1** : Autre/Aberrant. |
| **Neighborhood_Impact** | NLP (Texte) | **1** : Hôtélisé (Boîte à clés) • **0** : Voisinage naturel (Rencontre) • **-1** : Autre/Aberrant. |

## 3. Sortie : Zone Silver
Le résultat est sauvegardé dans `data/processed/transformed_elysee.csv`. Ce fichier constitue la **Zone Silver** de notre Data Lake : une donnée structurée, nettoyée et augmentée par de nouveaux indicateurs analytiques.
