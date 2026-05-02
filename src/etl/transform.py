import pandas as pd
from src.utils.logger import logger


def transform_data():

    logger.info("Lendo CSV")

    df = pd.read_csv("data/downloads/anatel.csv")

    logger.info(f"Linhas encontradas: {len(df)}")

    logger.info("Tratando dados")

    df.columns = [
        col.lower().replace(" ", "_")
        for col in df.columns
    ]

    logger.info("Transformação concluída")

    return df