from src.utils.logger import logger
from src.rpa.anatel_download import download_anatel_file
from src.etl.transform import transform_data
from src.etl.load import load_data
from src.analytics.clustering import apply_clustering
from src.reports.generate_chart import generate_cluster_chart


def run_pipeline():

    try:

        logger.info("PIPELINE INICIADO")

        # RPA DOWNLOAD
        download_anatel_file()

        # ETL
        df = transform_data()

        # MACHINE LEARNING
        df = apply_clustering(df)

        # LOAD DATABASE
        load_data(df)

        # REPORT
        generate_cluster_chart(df)

        logger.info("PIPELINE FINALIZADO COM SUCESSO")

    except Exception as e:

        logger.error(f"Erro pipeline: {str(e)}")


if __name__ == "__main__":
    run_pipeline()