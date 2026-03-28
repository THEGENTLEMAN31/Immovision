import os
import pandas as pd
import requests
import time
from PIL import Image
from io import BytesIO

# --- Configuration ---
CSV_PATH = "/home/jose/school/ImmoVision360_DataLake/data/raw/tabular/listings.csv"
OUTPUT_DIR = "/home/jose/school/ImmoVision360_DataLake/data/raw/images/"
NEIGHBOURHOOD_FILTER = "Élysée"
IMAGE_SIZE = (320, 320)
RATE_LIMIT_DELAY = 0.5 # Secondes entre chaque requête
HEADERS = {
    "User-Agent": "ImmoVision360-DataLake-Bot/1.0 (Academic Project; contact: student@example.com)"
}

def download_and_process_images():
    """
    Télécharge les images du quartier Élysée, les redimensionne et les stocke.
    Respecte l'idempotence et la courtoisie numérique.
    """
    # Création du dossier de sortie si nécessaire
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    print(f"--- Début de l'ingestion des images (Filtre: {NEIGHBOURHOOD_FILTER}) ---")
    
    # Lecture du CSV
    try:
        df = pd.read_csv(CSV_PATH, low_memory=False)
    except Exception as e:
        print(f"Erreur lors de la lecture du CSV : {e}")
        return

    # Filtrage par quartier (Palais de l'Élysée)
    df_filtered = df[df['neighbourhood_cleansed'] == NEIGHBOURHOOD_FILTER]
    total_listings = len(df_filtered)
    print(f"Nombre d'annonces trouvées pour {NEIGHBOURHOOD_FILTER} : {total_listings}")

    count_downloaded = 0
    count_skipped = 0
    count_errors = 0

    for index, row in df_filtered.iterrows():
        listing_id = str(row['id'])
        img_url = row['picture_url']
        filename = f"{listing_id}.jpg"
        filepath = os.path.join(OUTPUT_DIR, filename)

        # Idempotence : On vérifie si le fichier existe déjà
        if os.path.exists(filepath):
            # print(f"ID {listing_id} : Image déjà présente. Passage au suivant.")
            count_skipped += 1
            continue

        # Scraping de l'image
        try:
            # Courtoisie : Rate Limiting
            time.sleep(RATE_LIMIT_DELAY)

            response = requests.get(img_url, headers=HEADERS, timeout=10)
            
            if response.status_code == 200:
                # Lecture des pixels et redimensionnement
                img = Image.open(BytesIO(response.content))
                
                # Conversion en RGB (pour éviter les erreurs avec les images RGBA en JPG)
                if img.mode in ("RGBA", "P"):
                    img = img.convert("RGB")
                
                img_resized = img.resize(IMAGE_SIZE, Image.LANCZOS)
                
                # Sauvegarde
                img_resized.save(filepath, "JPEG", quality=85)
                print(f"ID {listing_id} : Image téléchargée et traitée.")
                count_downloaded += 1
            else:
                print(f"Lien mort pour l'ID {listing_id} (Status: {response.status_code})")
                count_errors += 1

        except Exception as e:
            print(f"Erreur lors du traitement de l'ID {listing_id} : {e}")
            count_errors += 1

    print("\n--- Bilan de l'ingestion des images ---")
    print(f"Téléchargées : {count_downloaded}")
    print(f"Déjà existantes (Skipped) : {count_skipped}")
    print(f"Erreurs : {count_errors}")
    print("--------------------------------------\n")

if __name__ == "__main__":
    download_and_process_images()
