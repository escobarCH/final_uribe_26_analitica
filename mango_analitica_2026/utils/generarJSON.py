import pandas as pd
import os


def generar_archivo_json(lista_datos, nombre_archivo):
    df = pd.DataFrame(lista_datos)
    df.to_json(nombre_archivo, orient="records", indent=4)
    print(f"Archivo '{nombre_archivo}' generado exitosamente.")
