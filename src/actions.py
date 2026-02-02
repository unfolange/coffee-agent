from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)


def save_csv(df: pd.DataFrame, filename: str = "resultado.csv") -> str: #Generando archivo CSV
    path = OUTPUT_DIR / filename
    df.to_csv(path, index=False)
    return str(path)


def plot_bar(
    df: pd.DataFrame,
    x_col: str,
    y_col: str,
    filename: str = "grafico.png"
) -> str:
    path = OUTPUT_DIR / filename

    # Ordenar por valor
    df_plot = df.sort_values(y_col, ascending=True)

    plt.figure(figsize=(10, 6))
    plt.barh(df_plot[x_col], df_plot[y_col])

    plt.xlabel("Ventas")
    plt.ylabel("Producto")
    plt.title("Top cafés más vendidos")

    plt.tight_layout()
    plt.savefig(path, dpi=160)
    plt.close()

    return str(path)
