from app.extract.csv_reader import read_csv
from app.transform.customer_transformer import clean_customer_data
from app.load.postgres_loader import load_to_postgres
from app.database.connection import engine
from app.logger.logger import logger


def run():

    try:

        logger.info("ETL started")

        df = read_csv("data/customers.csv")

        df = clean_customer_data(df)

        load_to_postgres(df, engine)

        logger.info("ETL completed")

    except Exception as e:

        logger.exception(
            f"Pipeline failed: {str(e)}"
        )