import pandas as pd

df1 = pd.read_csv("data/index_1.csv")
df2 = pd.read_csv("data/index_2.csv")

print("Columnas index_1:", list(df1.columns))
print("Columnas index_2:", list(df2.columns))

print("\n¿Son iguales?", list(df1.columns) == list(df2.columns))
print("Filas index_1:", df1.shape[0], " | Filas index_2:", df2.shape[0])
