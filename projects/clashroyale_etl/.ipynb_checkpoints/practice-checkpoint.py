from sqlalchemy import create_engine
import pandas as pd

def extract_data(path):
    df = pd.read_csv(path)
    print(f"{len(df)} lines & {len(df.columns)} columns of data successfuly extracted")
    return df
    
def transform_data(df):
    old_num = len(df.columns)
    df.columns = old_columns = [c.strip().lower().replace(" ","_") for c in df.columns]
    df.drop_duplicates()

    df["wr_efficiency"] = df["win_rate"] / df["elixircost"]
    df["usage_old"] = df["usage"] - df ["usage_change"]

    print(f"Data successfuly transformed, {len(df.columns) - old_num} columns added ({set(df.columns) ^ set(old_columns)})")
    return df
    
def load_to_postgres(df, password):
    engine = create_engine(f"postgresql+psycopg2://postgres:{password}@localhost:5432/clashroyale")
    df.to_sql("cards", engine, if_exists="replace", index=False)
    print("Successfully uploaded to Postgres")
    return df 

df = extract_data("../../data/clean/clash_royale_cards_clean.csv")
df = transform_data(df)
df = load_to_postgres(df, "ShivdevVOV!181")
print(df.head())

    
    
    