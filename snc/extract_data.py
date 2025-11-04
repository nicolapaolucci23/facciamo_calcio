import kagglehub
import os
import pandas as pd

def load_football_data():
    """
    Scarica e carica il dataset dei giocatori di calcio da Kaggle.
    Restituisce il DataFrame e il percorso del file.
    """
    print("\n📦 Download dataset in corso...")
    path = kagglehub.dataset_download("yorkyong/football-player-statistics")
    print("📦 Dataset scaricato in:", path)

    # Percorso locale (backup)
    path = os.path.expanduser(r"~\.cache\kagglehub\datasets\yorkyong\football-player-statistics\versions\1")

    file_path = os.path.join(path, "players_3120.csv")

    df = pd.read_csv(file_path)
    print(f"✅ Dataset caricato ({df.shape[0]} righe, {df.shape[1]} colonne)")
    return df, file_path
