from prefect import flow, task
from prefect.tasks import task_input_hash
from datetime import timedelta

from extract import extract_data
from transform import transform_data
from load import load_to_postgres

@task
def extract_task(path="../../data/clean/clash_royale_cards_clean.csv"):
    return extract_data(path)

@task
def transform_task(df):
    df.head()
    return transform_data(df)

@task
def load_task(df, password):
    df.head()
    load_to_postgres(df, "ShivdevVOV!181")

@flow(name="ClashRoyale ETL Flow")
def etl_prefect_flow(password="ShivdevVOV!181"):
    df = extract_task()
    df = transform_task(df)
    df = load_task(df, password)

@flow(name="Scheduled ETL", retries=1, retry_delay_seconds=60)
def scheduled_flow():
    etl_prefect_flow()

if __name__ == "__main__":
    from prefect.deployments import run_deployment
    scheduled_flow.serve(name="daily-clashroyale", interval=timedelta(minutes=30))
