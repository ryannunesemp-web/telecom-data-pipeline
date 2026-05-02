from sklearn.cluster import KMeans
from src.utils.logger import logger


def apply_clustering(df):

    logger.info("Aplicando clusterização")

    features = df[[
        "sepal_length",
        "sepal_width",
        "petal_length",
        "petal_width"
    ]]

    model = KMeans(
        n_clusters=3,
        random_state=42
    )

    df["cluster"] = model.fit_predict(features)

    logger.info("Clusterização concluída")

    return df