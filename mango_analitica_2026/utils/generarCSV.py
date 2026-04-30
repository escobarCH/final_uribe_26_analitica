import pandas as pd
import os


def generar_archivo_csv(lista_datos, nombre_archivo):
    df = pd.DataFrame(lista_datos)
    df.to_csv(nombre_archivo, index=False, encoding="utf-8")
    print(f"Archivo '{nombre_archivo}' generado exitosamente.")
