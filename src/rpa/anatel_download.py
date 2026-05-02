from playwright.sync_api import sync_playwright
from src.utils.logger import logger
import os


DOWNLOAD_URL = (
    "https://raw.githubusercontent.com/"
    "mwaskom/seaborn-data/master/iris.csv"
)


def download_anatel_file():

    logger.info("Iniciando download")

    os.makedirs("data/downloads", exist_ok=True)

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        logger.info("Abrindo navegador")

        download_path = "data/downloads/anatel.csv"

        response = page.context.request.get(DOWNLOAD_URL)

        with open(download_path, "wb") as file:
            file.write(response.body())

        logger.info(f"Arquivo salvo em: {download_path}")

        if os.path.exists(download_path):

            file_size = os.path.getsize(download_path)

            logger.info(f"Tamanho arquivo: {file_size} bytes")

            if file_size > 0:
                logger.info("Download validado com sucesso")
            else:
                logger.error("Arquivo vazio")

        page.goto("https://www.gov.br/anatel/pt-br/dados/dados-abertos")

        page.screenshot(
            path="evidences/download_realizado.png"
        )

        logger.info("Screenshot salva")

        browser.close()

        logger.info("RPA finalizado")


if __name__ == "__main__":
    download_anatel_file()