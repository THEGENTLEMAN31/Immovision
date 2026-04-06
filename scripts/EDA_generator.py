import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

def run_eda():
    load_dotenv()
    user = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "5432")
    dbname = os.getenv("DB_NAME", "immovision_db")
    
    engine = create_engine(f'postgresql://{user}:{password}@{host}:{port}/{dbname}')
    
    print("--- Bloc B: Analyse Univariée ---")
    df = pd.read_sql("SELECT * FROM elysee_listings_silver", engine)
    
    # 1. Remplissage des cases vides par -1 (Consigne Bloc B)
    df = df.fillna(-1)
    print(f"Dataset chargé: {len(df)} annonces.")
    
    # 2. Stats sur le prix
    print("\n[Statistiques Prix]")
    print(df['price'].describe())
    
    # 3. Répartition des types de logements
    print("\n[Répartition Room Type]")
    print(df['room_type'].value_counts(normalize=True) * 100)
    
    # 4. Scores IA (Standardization & Neighborhood Impact)
    print("\n[Scores IA - Standardization]")
    print(df['Standardization_Score'].value_counts())
    
    print("\n[Scores IA - Neighborhood Impact]")
    print(df['Neighborhood_Impact'].value_counts())
    
    # --- Bloc C: Croisements ---
    print("\n--- Bloc C: Relations entre variables ---")
    
    # Croisement 1: Prix vs Standardization Score
    price_by_std = df.groupby('Standardization_Score')['price'].median()
    print("\n[Médiane Prix par Standardization Score]")
    print(price_by_std)
    
    # Croisement 2: Disponibilité vs Neighborhood Impact
    avail_by_impact = df.groupby('Neighborhood_Impact')['availability_365'].mean()
    print("\n[Moyenne Disponibilité par Neighborhood Impact]")
    print(avail_by_impact)

if __name__ == "__main__":
    run_eda()
