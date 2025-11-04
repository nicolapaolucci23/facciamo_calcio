from snc.extract_data import load_football_data
from snc.clean_data import clean_football_data
from snc.analyze_data import compute_physical_index


def main():
    print("🚀 Analisi dati calciatori (Physical Index)\n")

    # 1️⃣ Estrazione dati
    df_raw, dataset_path = load_football_data()

    # 2️⃣ Pulizia dati
    df_clean = clean_football_data(df_raw)

    # 3️⃣ Analisi
    df_analyzed = compute_physical_index(df_clean)

    print("\n✅ Analisi completata con successo!")


if __name__ == "__main__":
    main()


