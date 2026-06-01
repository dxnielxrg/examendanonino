import json
import pandas as pd
from sqlalchemy import create_engine

with open("ventas_farmacia.json", "r", encoding="utf-8") as archivo:
    datos = json.load(archivo)

df = pd.DataFrame(datos)

engine = create_engine("sqlite:///farmacia.db")

df.to_sql(
    "ventas",
    engine,
    if_exists="replace",
    index=False
)

print("Datos exportados correctamente a SQLite")