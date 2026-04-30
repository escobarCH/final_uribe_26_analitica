import pandas as pd


def generar_archivo_excel(datos_ventas, datos_asesores, nombre_archivo="data/reporte_tech_store.xlsx"):
    """
    Genera un Excel con dos hojas:
      - Ventas limpias
      - Asesores limpios
    Usa openpyxl (ya incluida en requirements.txt).
    """

    with pd.ExcelWriter(nombre_archivo, engine="openpyxl") as writer:

        # Hoja 1 — Ventas
        df_ventas = pd.DataFrame(datos_ventas)
        df_ventas.to_excel(writer, sheet_name="Ventas", index=False)

        # Hoja 2 — Asesores
        df_asesores = pd.DataFrame(datos_asesores)
        df_asesores.to_excel(writer, sheet_name="Asesores", index=False)

    print(f"Archivo Excel '{nombre_archivo}' generado exitosamente.")
