# 🗺️ Feuille de Route EDA - ImmoVision 360 (Quartier Élysée)

Ce document opérationnalise les questions de la Mairie de Paris en indicateurs mesurables issus de notre Data Warehouse.

| Question Métier / Hypothèse | Variable(s) Proxy Retenue(s) | Type de Variable | Graphique Envisagé |
| :--- | :--- | :--- | :--- |
| **1. Concentration de l'offre :** Le marché est-il dominé par des multi-propriétaires (professionnels) ? | `calculated_host_listings_count` | Quantitative | Histogramme (Distribution des hôtes) |
| **2. Intensité de location :** Les logements sont-ils loués à l'année au détriment des habitants ? | `availability_365` | Quantitative | Histogramme avec seuil légal (120j) |
| **3. Professionnalisme vs Disponibilité :** Les gros propriétaires louent-ils davantage à l'année ? | `calculated_host_listings_count` & `availability_365` | Quantitatives | Nuage de points (Scatter Plot) |
| **4. Impact Social (IA) :** Quel type de logement a le plus fort impact sur le voisinage ? | `room_type` & `Neighborhood_Impact` | Catégorielle & Ordinale | Diagramme à barres horizontales (Moyenne d'impact) |
| **5. Corrélations Globales :** Quelles sont les relations entre réactivité, taille de portefeuille et scores IA ? | Toutes variables numériques | Mixte | Matrice de Corrélation (Heatmap) |

## Limites Identifiées
- **Données de Prix :** La variable `price` a été exclue de l'analyse finale car 100% des données sources pour le quartier Élysée étaient manquantes (NaN).
- **Scores IA :** Le `Standardization_Score` et le `Neighborhood_Impact` sont actuellement basés sur des données de test (Phase 2).
- **Temporalité :** L'absence de données historiques limite l'analyse de la progression de la gentrification sur le long terme.
