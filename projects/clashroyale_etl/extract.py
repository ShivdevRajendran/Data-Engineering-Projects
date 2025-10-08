import pandas as pd

def extract_data(path):
    df = pd.read_csv(path)
    print(f"Extraction of {len(df)} lines successful")
    return df
