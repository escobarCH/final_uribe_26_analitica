import os
import pandas as pd

from data.simuladorVentas   import generar_ventas, inyectar_errores_y_exportar, limpiar_ventas
from data.simuladorAsesores import leer_asesores, inyectar_errores_en_asesores, limpiar_datos_asesores
from utils.generarCSV       import generar_archivo_csv
from utils.generarJSON      import generar_archivo_json
from generarExcel           import generar_archivo_excel
from utils.limpieza_data    import limpiar_archivos_generados, limpiar_graficas
from generadorReportes      import generar_graficas


if __name__ == "__main__":

    os.makedirs("data", exist_ok=True)

    print("INICIANDO PROCESO - TECH STORE ANALYTICS\n")

    # LIMPIEZA INICIAL
    print("Limpiando archivos anteriores...")
    limpiar_archivos_generados()
    limpiar_graficas("reportes/graficas")
    print("Limpieza completa\n")

    # PROCESO VENTAS
    print("Procesando ventas de accesorios tecnologicos...")

    ventas         = generar_ventas(120)
    ventas_sucias  = inyectar_errores_y_exportar(ventas)
    ventas_limpias = limpiar_ventas(ventas_sucias)

    generar_archivo_csv(ventas_sucias,  "data/ventas_sucias.csv")
    generar_archivo_csv(ventas_limpias, "data/ventas_limpias.csv")
    generar_archivo_json(ventas_sucias,  "data/ventas_sucias.json")
    generar_archivo_json(ventas_limpias, "data/ventas_limpias.json")

    print(f"  Ventas originales : {len(ventas)}")
    print(f"  Ventas sucias     : {len(ventas_sucias)}")
    print(f"  Ventas limpias    : {len(ventas_limpias)}\n")

    # PROCESO ASESORES
    print("Procesando asesores...")

    asesores         = leer_asesores()
    asesores_sucios  = inyectar_errores_en_asesores(asesores)
    asesores_limpios = limpiar_datos_asesores(asesores_sucios)

    generar_archivo_csv(asesores_sucios,  "data/asesores_sucios.csv")
    generar_archivo_csv(asesores_limpios, "data/asesores_limpios.csv")
    generar_archivo_json(asesores_sucios,  "data/asesores_sucios.json")
    generar_archivo_json(asesores_limpios, "data/asesores_limpios.json")

    print(f"  Asesores originales : {len(asesores)}")
    print(f"  Asesores sucios     : {len(asesores_sucios)}")
    print(f"  Asesores limpios    : {len(asesores_limpios)}\n")

    # GENERAR EXCEL
    print("Generando archivo Excel...")
    generar_archivo_excel(ventas_limpias, asesores_limpios, "data/reporte_tech_store.xlsx")
    print()

    # GENERAR GRAFICAS Y REPORTE HTML
    print("Generando graficas y reporte HTML...")
    generar_graficas()
    print("Proceso completado. Abre reportes/reporte_analitica.html en tu navegador.")
