import pandas as pd
import re

def clean_football_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Pulisce e prepara i dati dei calciatori per l'analisi.
    Estrae altezza/peso numerici, normalizza i nomi delle colonne e rimuove i record non validi.
    """
    print("🧹 Pulizia dati in corso...")

    # 1️⃣ Seleziona le colonne utili
    cols_phys = [
        'name', 'Overall rating', 'Age', 'Height', 'Weight',
        'Jumping', 'Stamina', 'Strength', 'Balance',
        'Agility', 'Acceleration', 'Sprint speed'
    ]
    df = df[cols_phys].copy()

    # 2️⃣ Normalizza i nomi delle colonne
    df.columns = df.columns.str.strip().str.lower()

    # 3️⃣ Estrai numeri da Height e Weight
    df['height_cm'] = df['height'].str.extract(r'(\d+)cm').astype(float)
    df['weight_kg'] = df['weight'].str.extract(r'(\d+)kg').astype(float)

    # 4️⃣ Rimuovi le colonne testuali originali
    df = df.drop(columns=['height', 'weight'])

    # 5️⃣ Conversione di colonne in numerico (forzata)
    numeric_cols = [
        'overall rating', 'age', 'jumping', 'stamina',
        'strength', 'balance', 'agility', 'acceleration',
        'sprint speed', 'height_cm', 'weight_kg'
    ]
    df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric, errors='coerce')

    # 6️⃣ Rimuovi righe senza overall rating
    df = df.dropna(subset=['overall rating'])
    # 7️⃣ Rimuovi duplicati (es. giocatori ripetuti)
    df = df.drop_duplicates(subset=['name'])


    print(f"✅ Dati puliti ({df.shape[0]} righe)")
    return df
