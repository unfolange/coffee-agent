import pandas as pd

df = pd.read_csv("data/index_2.csv")
print("Filas, columnas:", df.shape)
print("\nColumnas:", list(df.columns))
print("\nPrimeras 5 filas:\n", df.head())
