import pandas as pd
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

# Configuration
INPUT_FILE = "data/processed/transformed_elysee.csv"
TABLE_NAME = "elysee_listings_silver"

def load():
    print("Chargement des données dans le Data Warehouse (PostgreSQL)...")
    
    # 1. Chargement des variables d'environnement
    load_dotenv()
    
    user = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "5432")
    dbname = os.getenv("DB_NAME", "immovision_db")
    
    if not all([user, password, dbname]):
        print("Erreur: Variables d'environnement DB_USER, DB_PASSWORD ou DB_NAME manquantes.")
        return

    # 2. Lecture des données Silver
    if not os.path.exists(INPUT_FILE):
        print(f"Erreur: Le fichier {INPUT_FILE} n'existe pas. Lancez d'abord 05_transform.py.")
        return
        
    df_silver = pd.read_csv(INPUT_FILE)
    print(f"Nombre de lignes à charger: {len(df_silver)}")

    # 3. Connexion à PostgreSQL
    # Format: postgresql://user:password@host:port/dbname
    connection_string = f"postgresql://{user}:{password}@{host}:{port}/{dbname}"
    
    try:
        engine = create_engine(connection_string)
        
        # 4. Injection (Load)
        # if_exists='replace' garantit l'idempotence pour cet exercice
        df_silver.to_sql(
            TABLE_NAME,
            engine,
            if_exists="replace",
            index=False,
            method="multi" # Optimisation pour l'insertion massive
        )
        print(f"Données chargées avec succès dans la table '{TABLE_NAME}'.")
        
    except Exception as e:
        print(f"Erreur lors du chargement dans la base de données: {e}")
        print("Note: Assurez-vous que votre container Docker PostgreSQL est lancé et accessible.")

if __name__ == "__main__":
    load()
