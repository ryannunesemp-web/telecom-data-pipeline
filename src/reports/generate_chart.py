import matplotlib.pyplot as plt
from src.utils.logger import logger


def generate_cluster_chart(df):

    logger.info("Gerando gráfico")

    plt.figure(figsize=(8, 5))

    plt.scatter(
        df["sepal_length"],
        df["petal_length"],
        c=df["cluster"]
    )

    plt.xlabel("Sepal Length")
    plt.ylabel("Petal Length")

    plt.title("Clusterização Iris Dataset")

    plt.savefig("output/cluster_chart.png")

    logger.info("Gráfico salvo com sucesso")