# Profiling des données : data/processed/filtered_elysee.csv

## Audit de l'état de santé des données

### 1. Analyse des valeurs manquantes (NaN)
Sur un total de 2625 annonces :
- **price** : 100.0% de valeurs manquantes (Toutes les lignes sont à NaN).
- **host_response_time** : 25.94% de valeurs manquantes.
- **host_response_rate** : 25.94% de valeurs manquantes.
- Les autres colonnes (id, neighbourhood_cleansed, property_type, room_type, availability_365, calculated_host_listings_count) sont complètes (0% NaN).

### 2. Statistiques descriptives
| Feature | Min | Max | Moyenne | Médiane |
| :--- | :--- | :--- | :--- | :--- |
| **availability_365** | 0 | 365 | 174.68 | 183.0 |
| **calculated_host_listings_count** | 1 | 816 | 52.17 | 3.0 |
| **price** | N/A | N/A | N/A | N/A |

### 3. Détection des valeurs aberrantes (Outliers)
- **calculated_host_listings_count** : On note une valeur maximale de 816 annonces pour un seul hôte, ce qui confirme l'hypothèse d'une gestion ultra-industrielle dans le quartier de l'Élysée (confirmant l'hypothèse économique A).

### 4. Formats et Types
- **id** : Entier (float64 en pandas suite au chargement).
- **host_response_rate** : Chaîne avec '%' (doit être converti en float).
- **price** : Entier (mais tout est NaN ici).

### 5. Décisions de transformation
- **Price** : Comme toutes les valeurs sont à NaN, une valeur par défaut (0.0 ou médiane factice) sera utilisée pour le pipeline, mais l'analyse économique sur le prix sera limitée sans données réelles.
- **host_response_rate** : Conversion en float (0.0 à 1.0).
- **host_response_time** : Imputation par "N/A" pour les valeurs manquantes.
- **IA Scores** : Génération de données aléatoires (-1, 0, 1) pour simuler l'inférence Vision et NLP (Phase 2).
