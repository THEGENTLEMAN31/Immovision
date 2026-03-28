import os
import pandas as pd

# --- Configuration ---
LISTINGS_CSV = "/home/jose/school/ImmoVision360_DataLake/data/raw/tabular/listings.csv"
IMAGES_DIR = "/home/jose/school/ImmoVision360_DataLake/data/raw/images/"
TEXTS_DIR = "/home/jose/school/ImmoVision360_DataLake/data/raw/texts/"
NEIGHBOURHOOD_FILTER = "Élysée"

def run_sanity_check():
    """
    Vérifie la cohérence du Data Lake entre le CSV et les fichiers physiques.
    """
    print(f"--- Bilan de Santé du Data Lake (Audit: {NEIGHBOURHOOD_FILTER}) ---")

    # 1. Chargement des données théoriques
    try:
        df = pd.read_csv(LISTINGS_CSV, low_memory=False)
        df_filtered = df[df['neighbourhood_cleansed'] == NEIGHBOURHOOD_FILTER]
        expected_ids = set(df_filtered['id'].astype(str))
        total_expected = len(expected_ids)
    except Exception as e:
        print(f"Erreur lors du chargement des données : {e}")
        return

    # 2. Comptage physique des fichiers
    images_present = [f.split('.')[0] for f in os.listdir(IMAGES_DIR) if f.endswith('.jpg')]
    texts_present = [f.split('.')[0] for f in os.listdir(TEXTS_DIR) if f.endswith('.txt')]

    total_images = len(images_present)
    total_texts = len(texts_present)

    # 3. Calcul du taux de complétion (Images)
    missing_images = []
    for lid in expected_ids:
        if lid not in images_present:
            missing_images.append(lid)

    completion_rate = (total_images / total_expected * 100) if total_expected > 0 else 0

    # 4. Rapport détaillé
    print(f"\n[SECTION IMAGES]")
    print(f"Total annonces CSV (Élysée) : {total_expected}")
    print(f"Total images téléchargées : {total_images}")
    print(f"Taux de complétion : {completion_rate:.2f} %")

    if missing_images:
        print(f"Liste des 'Orphelins' (5 premiers) : {missing_images[:5]}")
    else:
        print("Aucun orphelin détecté.")

    print(f"\n[SECTION TEXTES]")
    print(f"Total fichiers textes : {total_texts}")
    # Note: On ne calcule pas de taux ici car une annonce peut ne pas avoir de reviews
    print(f"Couverture textuelle : {(total_texts / total_expected * 100):.2f} % des annonces Etudiées")

    print("\n--- Fin de l'audit ---")

if __name__ == "__main__":
    # S'assurer que les dossiers existent pour éviter les erreurs listdir
    os.makedirs(IMAGES_DIR, exist_ok=True)
    os.makedirs(TEXTS_DIR, exist_ok=True)
    
    run_sanity_check()
