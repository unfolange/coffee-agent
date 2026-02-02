from tools_sql import run_sql
from actions import save_csv, plot_bar
from coffee_agent import generate_sql_and_action


def pretty_print_df(df):
    if df is None or df.empty:
        print("(sin filas)")
        return
    print(df.to_string(index=False))


def main():
    print("✅ Agente listo. Escribe preguntas (o 'salir').\n")

    while True:
        q = input("Tú: ").strip()
        if q.lower() in ("salir", "exit", "quit"):
            break

        # 1) Plan generado por LLM (SQL + output + extras)
        plan = generate_sql_and_action(q)
        print("\n--- PLAN ---")
        print(plan)

        sql = plan["sql"]

        # 2) Ejecutar SQL en SQLite (tabla ventas)
        df = run_sql(sql)
        print("\n--- RESULTADO (TABLA) ---")
        pretty_print_df(df)

        # 3) Acciones extra
        out = plan.get("output", "table")

        if out == "csv":
            filename = plan.get("filename", "resultado.csv")
            path = save_csv(df, filename)
            print("\n✅ CSV guardado en:", path)

        elif out == "chart":
            cols = list(df.columns)
            if len(cols) < 2:
                print("\n⚠️ No puedo graficar: necesito al menos 2 columnas en el resultado.")
                continue

            x = plan.get("x", cols[0])
            y = plan.get("y", cols[1])
            path = plot_bar(df, x, y, "grafico.png")
            print("\n✅ Gráfico guardado en:", path)

        print("\n")


if __name__ == "__main__":
    main()
