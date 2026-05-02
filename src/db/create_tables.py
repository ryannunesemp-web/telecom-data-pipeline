from sqlalchemy import text
from src.config import engine

with open("sql/001_create_tables.sql", "r", encoding="utf-8") as file:
    sql_script = file.read()

commands = sql_script.split(";")

with engine.connect() as conn:
    for command in commands:
        command = command.strip()

        if command:
            conn.execute(text(command))

    conn.commit()

print("Tabelas criadas com sucesso!")