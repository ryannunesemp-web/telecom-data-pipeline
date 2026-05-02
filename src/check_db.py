import pandas as pd
from src.config import engine

query = "SELECT * FROM stg_iris LIMIT 10"

df = pd.read_sql(query, engine)

print(df)