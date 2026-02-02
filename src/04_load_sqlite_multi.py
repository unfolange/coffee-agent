import pandas as pd
from sqlalchemy import create_engine

DB_PATH = "coffee_sales.db"
TABLE = "ventas"

files = ["data/index_1.csv", "data/index_2.csv"]

dfs = []
for f in files:
    df = pd.read_csv(f)
    df["__source_file"] = f 
    dfs.append(df)

# Une alineando columnas (las que no existan quedan en NaN / NULL)
df_all = pd.concat(dfs, ignore_index=True, sort=False)

engine = create_engine(f"sqlite:///{DB_PATH}")
df_all.to_sql(TABLE, engine, if_exists="replace", index=False)

print(" Base de datos creada:", DB_PATH)
print("Tabla:", TABLE)
print("Filas totales:", df_all.shape[0])
print("Columnas finales:")
for c in df_all.columns:
    print(" -", c)
