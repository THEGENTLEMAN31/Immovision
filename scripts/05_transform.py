import pandas as pd
import numpy as np
import os

# Configuration
INPUT_FILE = "data/processed/filtered_elysee.csv"
OUTPUT_FILE = "data/processed/transformed_elysee.csv"

def transform():
    print("Transformation des données...")
    
    if not os.path.exists(INPUT_FILE):
        print(f"Erreur: Le fichier {INPUT_FILE} n'existe pas. Lancez d'abord 04_extract.py.")
        return

    # 1. Chargement
    df = pd.read_csv(INPUT_FILE)
    print(f"Nombre de lignes à transformer: {len(df)}")

    # 2. Nettoyage de la colonne 'price'
    # Format attendu: "$1,200.00" -> 1200.00
    def clean_price(price):
        if pd.isna(price) or price == "":
            return np.nan
        if isinstance(price, (int, float)):
            return float(price)
        # Supprime '$' et ','
        clean = str(price).replace("$", "").replace(",", "")
        try:
            return float(clean)
        except ValueError:
            return np.nan

    df["price"] = df["price"].apply(clean_price)
    
    # 3. Gestion des NaN (Imputation simple pour l'exercice)
    # - Prix: médiane (pour ne pas être faussé par les outliers)
    # - host_response_rate: Remplacer NaN par "0%" puis convertir en numérique
    # - host_response_time: Remplacer NaN par "N/A"
    
    price_median = df["price"].median()
    if pd.isna(price_median):
        price_median = 0.0 # Valeur par défaut si tout est NaN
    df["price"] = df["price"].fillna(price_median)
    
    df["host_response_time"] = df["host_response_time"].fillna("N/A")
    
    def clean_rate(rate):
        if pd.isna(rate):
            return 0.0
        return float(str(rate).replace("%", "")) / 100.0
    
    df["host_response_rate"] = df["host_response_rate"].apply(clean_rate)

    # 4. Enrichissement IA (Données fictives pour cette phase)
    # Standardization_Score: 1 (Industrialisé), 0 (Personnel), -1 (Autre)
    # Neighborhood_Impact: 1 (Hôtélisé), 0 (Voisinage naturel), -1 (Autre)
    
    print("Génération des scores IA fictifs (Phase 2)...")
    df["Standardization_Score"] = np.random.choice([1, 0, -1], size=len(df))
    df["Neighborhood_Impact"] = np.random.choice([1, 0, -1], size=len(df))

    # 5. Sauvegarde
    df.to_csv(OUTPUT_FILE, index=False)
    print(f"Fichier transformé sauvegardé: {OUTPUT_FILE}")
    print(f"Aperçu des données:\n{df[['id', 'price', 'Standardization_Score', 'Neighborhood_Impact']].head()}")

if __name__ == "__main__":
    transform()
