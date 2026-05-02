from src.config import engine
from src.utils.logger import logger


def load_data(df):

    logger.info("Salvando dados no banco")

    df.to_sql(
        "stg_iris",
        con=engine,
        if_exists="replace",
        index=False
    )

    logger.info("Dados salvos com sucesso")