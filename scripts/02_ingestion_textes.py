import os
import pandas as pd
import re

# --- Configuration ---
LISTINGS_CSV = "/home/jose/school/ImmoVision360_DataLake/data/raw/tabular/listings.csv"
REVIEWS_CSV = "/home/jose/school/ImmoVision360_DataLake/data/raw/tabular/reviews.csv"
OUTPUT_DIR = "/home/jose/school/ImmoVision360_DataLake/data/raw/texts/"
NEIGHBOURHOOD_FILTER = "Élysée"

def clean_html(text):
    """
    Nettoie les balises HTML simples.
    """
    if not isinstance(text, str):
        return ""
    # Remplacement des balises <br/> par des retours à la ligne
    text = re.sub(r'<br\s*/?>', '\n', text)
    # Suppression de toute autre balise HTML
    text = re.sub(r'<[^>]+>', '', text)
    return text

def process_reviews():
    """
    Regroupe les commentaires par annonce et les enregistre dans des fichiers textes.
    """
    # Création du dossier de sortie
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    print(f"--- Début de l'ingestion des textes (Filtre: {NEIGHBOURHOOD_FILTER}) ---")

    # Étape 1 : Récupérer les IDs du quartier Élysée
    try:
        listings_df = pd.read_csv(LISTINGS_CSV, low_memory=False)
        elysee_ids = set(listings_df[listings_df['neighbourhood_cleansed'] == NEIGHBOURHOOD_FILTER]['id'])
        print(f"Nombre d'annonces cibles (Élysée) : {len(elysee_ids)}")
    except Exception as e:
        print(f"Erreur lors de la lecture de listings.csv : {e}")
        return

    # Étape 2 : Charger et filtrer les commentaires
    try:
        # On utilise chunksize si le fichier est trop gros, mais ici pandas.read_csv suffit
        reviews_df = pd.read_csv(REVIEWS_CSV, low_memory=False)
        print(f"Total de commentaires chargés : {len(reviews_df)}")
    except Exception as e:
        print(f"Erreur lors de la lecture de reviews.csv : {e}")
        return

    # Filtrage des commentaires
    reviews_filtered = reviews_df[reviews_df['listing_id'].isin(elysee_ids)]
    print(f"Commentaires trouvés pour le quartier {NEIGHBOURHOOD_FILTER} : {len(reviews_filtered)}")

    if len(reviews_filtered) == 0:
        print("Aucun commentaire à traiter.")
        return

    # Étape 3 : Groupement par listing_id
    grouped = reviews_filtered.groupby('listing_id')

    count_saved = 0
    count_skipped = 0

    for listing_id, group in grouped:
        filename = f"{listing_id}.txt"
        filepath = os.path.join(OUTPUT_DIR, filename)

        # Idempotence : Vérifier si le fichier existe déjà
        if os.path.exists(filepath):
            count_skipped += 1
            continue

        try:
            # Agrégation des commentaires
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(f"Commentaires pour l'annonce {listing_id}:\n")
                f.write("-" * 30 + "\n")
                
                for _, row in group.iterrows():
                    comment = clean_html(row['comments'])
                    if comment.strip():
                        f.write(f"• {comment.strip()}\n")
            
            count_saved += 1
        except Exception as e:
            print(f"Erreur lors de l'écriture pour l'ID {listing_id} : {e}")

    print("\n--- Bilan de l'ingestion des textes ---")
    print(f"Fichiers textes créés : {count_saved}")
    print(f"Fichiers déjà existants (Skipped) : {count_skipped}")
    print("--------------------------------------\n")

if __name__ == "__main__":
    process_reviews()
