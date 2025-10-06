import pandas as pd

def extract_data(path="../../data/clean/clash_royale_cards_clean.csv"):
    df = pd.read_csv(path)
    print(f"Extraction of {len(df)} lines successful")
    return df
