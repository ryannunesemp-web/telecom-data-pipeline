import requests
import pandas as pd
from src.utils.logger import logger


IBGE_URL = (
    "https://servicodados.ibge.gov.br/api/v1/localidades/estados"
)


def get_states():

    logger.info("Consumindo API do IBGE")

    response = requests.get(IBGE_URL)

    data = response.json()

    states = []

    for item in data:

        states.append({
            "id": item["id"],
            "sigla": item["sigla"],
            "estado": item["nome"],
            "regiao": item["regiao"]["nome"]
        })

    df = pd.DataFrame(states)

    logger.info(f"Estados encontrados: {len(df)}")

    return df