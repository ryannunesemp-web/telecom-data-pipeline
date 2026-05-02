import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from src.etl.transform import transform_data


def test_transform_data():

    df = transform_data()

    assert len(df) > 0

    assert "sepal_length" in df.columns