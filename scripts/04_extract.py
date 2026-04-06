import pandas as pd
import os

# Configuration
INPUT_FILE = "data/raw/tabular/listings.csv"
OUTPUT_DIR = "data/processed"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "filtered_elysee.csv")
NEIGHBOURHOOD = "Élysée"

# Colonnes stratégiques sélectionnées pour les hypothèses Économique et Sociale
# id: Pour le lien avec les images/textes
# calculated_host_listings_count: Détecteur de multipropriétés (Indice d'industrie hôtelière masquée)
# price: Valeur économique du bien
# property_type: Type de logement (Standardisation vs Spécificité)
# room_type: Type de location (Logement entier vs Chambre partagée)
# availability_365: Disponibilité annuelle (Indicateur de logement dédié au tourisme)
# host_response_time: Délai de réponse (Gestion professionnelle vs Résidentielle)
# host_response_rate: Taux de réponse (Gestion professionnelle vs Résidentielle)
COLS_TO_KEEP = [
    "id",
    "calculated_host_listings_count",
    "price",
    "property_type",
    "room_type",
    "availability_365",
    "host_response_time",
    "host_response_rate",
    "neighbourhood_cleansed"
]

def extract():
    print(f"Extraction des données pour le quartier: {NEIGHBOURHOOD}")
    
    # Création du dossier de sortie si nécessaire
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        print(f"Dossier créé: {OUTPUT_DIR}")

    # Lecture du fichier listings.csv
    # On peut utiliser usecols pour être plus efficace
    df = pd.read_csv(INPUT_FILE, usecols=COLS_TO_KEEP, low_memory=False)
    
    # Filtrage géographique
    df_filtered = df[df["neighbourhood_cleansed"] == NEIGHBOURHOOD].copy()
    
    print(f"Nombre de lignes extraites: {len(df_filtered)}")
    
    # Sauvegarde
    df_filtered.to_csv(OUTPUT_FILE, index=False)
    print(f"Fichier sauvegardé: {OUTPUT_FILE}")

if __name__ == "__main__":
    extract()
