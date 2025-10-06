from sqlalchemy import create_engine

def load_to_postgres(df):
    engine = create_engine("postgresql+psycopg2://postgres:ShivdevVOV!181@localhost:5432/clashroyale")
    df.to_sql("cards", engine, if_exists="replace", index=False)
    print("Successful load to Postgres")
    