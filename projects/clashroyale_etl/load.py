from sqlalchemy import create_engine

def load_to_postgres(df, password):
    engine= create_engine(f"postgresql+psycopg2://postgres:{password}@localhost:5432/clashroyale")
    df.to_sql("cards", engine, if_exists="replace", index=False)
    print("Successful load to Postgres")
    