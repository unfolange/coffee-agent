import pandas as pd
from sqlalchemy import create_engine, text
#Conector SQL
DB_PATH = "coffee_sales.db"

def run_sql(query: str) -> pd.DataFrame:
    engine = create_engine(f"sqlite:///{DB_PATH}")
    with engine.connect() as conn:
        df = pd.read_sql(text(query), conn)
    return df
