from extract import extract_data
from transform import transform_data
from load import load_to_postgres

def etl_pipeline():
    df = extract_data("../../data/clean/clash_royale_cards_clean.csv")
    df = transform_data(df)
    load_to_postgres(df, "ShivdevVOV!181")
    print("ETL Pipeline successfuly deployed")
    return df

df = etl_pipeline()
    