# Stratégie d'extraction : 0.4_extract.py

L'extraction du signal depuis le Data Lake (Bronze) vers la zone filtrée se base sur deux axes analytiques majeurs demandés par la Ville de Paris.

## 1. Justification du choix des Features

Sur les 70 colonnes du CSV d'origine, les colonnes suivantes ont été retenues :

| Feature | Hypothèse / Rôle | Pourquoi ce choix ? |
| :--- | :--- | :--- |
| **id** | Technique | Lien vers les médias (images et commentaires textuels). |
| **calculated_host_listings_count** | Économique (A) | Détecteur de multipropriétés : si un hôte possède des dizaines de biens, c'est une gestion hôtelière masquée. |
| **price** | Économique (A) | Permet de calculer le rendement et l'impact sur le marché immobilier local. |
| **availability_365** | Économique (A) | Indicateur d'activité : un logement disponible 365j/an n'est pas une résidence principale. |
| **property_type** / **room_type** | Économique (A) | Classification de l'offre (Appartement entier vs chambre seule). |
| **host_response_time** / **rate** | Sociale (B) | La réactivité (quasi instantanée) est souvent le signe d'une gestion professionnelle (conciergerie). |
| **neighbourhood_cleansed** | Filtrage | Isolation du quartier de l'Élysée pour l'analyse métier. |

## 2. Hypothèses métiers testées

### A. Hypothèse économique : La concentration des biens
*Question : Est-ce une économie de partage ou une industrie hôtelière ?*
Nous analyserons si une minorité d'hôtes contrôle la majorité des annonces via `calculated_host_listings_count`.

### B. Hypothèse sociale : La déshumanisation de l'accueil
*Question : Le lien social disparaît-il au profit de processus automatisés ?*
Nous utiliserons le NLP sur les textes de reviews (Phase Transform) couplé aux indicateurs de réponse des hôtes.

### C. Hypothèse visuelle : La standardisation "Airbnb-style"
*Question : Les logements sont-ils devenus des produits financiers stériles ?*
Nous utiliserons la Vision par ordinateur sur les images (Phase Transform) pour détecter les styles standardisés.
