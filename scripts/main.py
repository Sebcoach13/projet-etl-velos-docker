import pandas as pd
import sqlite3
import os

# --- CONFIGURATION ---
CSV_STATIONS = "data/stations.csv"
DB_DIR = "database"
DB_PATH = os.path.join(DB_DIR, "velos.db")

def nettoyer_et_importer():
    # 1. Création du dossier
    os.makedirs(DB_DIR, exist_ok=True)
    print("--- DOSSIER PRET ---", flush=True)

    # 2. EXTRACTION (Multi-encodage)
    df = None
    for enc in ['utf-16', 'utf-8-sig', 'latin1']:
        try:
            df = pd.read_csv(CSV_STATIONS, encoding=enc, sep=None, engine='python')
            print(f"Succès avec l'encodage : {enc}", flush=True)
            break
        except Exception:
            continue

    if df is None:
        print("❌ Impossible de lire le fichier CSV.", flush=True)
        return

    # 3. TRANSFORMATION
    # Nettoyage des noms de colonnes (supprime les ï»¿ et espaces)
    df.columns = df.columns.str.strip().str.replace('ï»¿', '')
    
    # On force les noms si besoin pour être sûr
    if len(df.columns) >= 3:
        df.columns = ['id_station', 'nom_station', 'capacite']

    print(f"Colonnes : {df.columns.tolist()}", flush=True)

    # 4. CHARGEMENT SQL
    try:
        conn = sqlite3.connect(DB_PATH)
        df.to_sql("stations", conn, if_exists="replace", index=False)
        conn.close()
        print(f"✅ MISSION RÉUSSIE : {len(df)} lignes en base !", flush=True)
    except Exception as e:
        print(f"❌ Erreur SQL : {e}", flush=True)

if __name__ == "__main__":
    nettoyer_et_importer()