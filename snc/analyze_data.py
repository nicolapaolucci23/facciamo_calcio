import pandas as pd
import matplotlib.pyplot as plt
import os

def compute_physical_index(df: pd.DataFrame) -> pd.DataFrame:
    """Calcola un indice fisico sintetico e correlazioni con Overall Rating."""

    print("\n📊 Analisi in corso...")

    # Colonne fisiche
    phys_cols = [
        'stamina', 'strength', 'jumping',
        'agility', 'balance', 'acceleration', 'sprint speed'
    ]

    # Conversione a numerico (per sicurezza)
    df[phys_cols] = df[phys_cols].apply(pd.to_numeric, errors='coerce')

    # Crea l'indice fisico medio
    df['physical_index'] = df[phys_cols].mean(axis=1)

    # Calcola correlazioni
    corr = df.corr(numeric_only=True)
    corr_overall = corr['overall rating'].sort_values(ascending=False)
    print("\n📊 Correlazioni con Overall rating:")
    print(corr_overall)

    # === Salva i risultati top giocatori ===
    output_dir = "data/processed"
    os.makedirs(output_dir, exist_ok=True)

    top_phys = (
        df[['name', 'physical_index', 'overall rating']]
        .sort_values(by='physical_index', ascending=False)
        .head(10)
    )

    csv_path = os.path.join(output_dir, "top_physical_players.csv")
    top_phys.to_csv(csv_path, index=False)
    print(f"\n💾 File salvato in: {csv_path}")

        # === Grafico: Top 20 giocatori per Physical Index ===
    top20 = (
        df[['name', 'physical_index', 'overall rating']]
        .sort_values(by='physical_index', ascending=False)
        .head(20)
    )

    plt.figure(figsize=(10,6))
    plt.barh(top20['name'], top20['physical_index'], color='seagreen')
    plt.gca().invert_yaxis()
    plt.title('🏋️‍♂️ Top 20 giocatori per indice fisico')
    plt.xlabel('Physical Index')
    plt.ylabel('Giocatore')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "top20_physical_players.png"))
    plt.close()


    # === Visualizzazione correlazioni ===
    plt.figure(figsize=(8,6))
    corr_overall.drop('overall rating').plot(kind='barh', color='skyblue')
    plt.title('Correlazione con Overall rating')
    plt.xlabel('Correlazione')
    plt.ylabel('Caratteristica fisica')
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "correlazioni_overall.png"))
    plt.close()

    # === Grafico: overall vs physical index ===
    plt.figure(figsize=(8,6))
    plt.scatter(df['physical_index'], df['overall rating'], alpha=0.5, color='royalblue')
    plt.title('Overall rating vs Physical Index')
    plt.xlabel('Physical Index')
    plt.ylabel('Overall rating')
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "overall_vs_physical_index.png"))
    plt.close()

    print("📊 Grafici salvati in data/processed/")
    return df

