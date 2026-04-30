import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


CARPETA_REPORTES = "reportes"
CARPETA_GRAFICAS = os.path.join(CARPETA_REPORTES, "graficas")
os.makedirs(CARPETA_GRAFICAS, exist_ok=True)


def dataFrame_convertir_html(dataFrame):
    if isinstance(dataFrame, pd.Series):
        dataFrame = dataFrame.reset_index()
    return dataFrame.to_html(
        classes="table table-striped table-hover table-bordered table-sm",
        border=0,
        index=False,
    )


def generar_graficas():

    os.makedirs(CARPETA_GRAFICAS, exist_ok=True)

    df = pd.read_csv("data/ventas_limpias.csv")
    df["total"] = pd.to_numeric(df["total"], errors="coerce")
    df["fecha"] = pd.to_datetime(df["fecha"])
    df["mes"]   = df["fecha"].dt.month

    ventas_por_asesor    = df.groupby("asesor")["total"].sum().sort_values(ascending=False)
    ventas_por_categoria = df.groupby("categoria")["total"].sum().sort_values(ascending=False)
    ventas_por_sede      = df.groupby("sede")["total"].sum().sort_values(ascending=False)
    ventas_por_mes       = df.groupby("mes")["total"].sum()

    # GRAFICA 1 - Ventas por asesor
    plt.figure(figsize=(12, 5))
    ventas_por_asesor.plot(kind="barh", color="#1A1A2E")
    plt.title("Total de ventas por asesor")
    plt.xlabel("Total en pesos")
    plt.tight_layout()
    plt.savefig(os.path.join(CARPETA_GRAFICAS, "ventas_por_asesor.png"))
    plt.close()

    # GRAFICA 2 - Ventas por categoria
    plt.figure(figsize=(9, 5))
    ventas_por_categoria.plot(kind="bar", color="#1A1A2E")
    plt.title("Total de ventas por categoria")
    plt.xlabel("Categoria")
    plt.ylabel("Total en pesos")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(os.path.join(CARPETA_GRAFICAS, "ventas_por_categoria.png"))
    plt.close()

    # GRAFICA 3 - Ventas por mes
    plt.figure(figsize=(9, 4))
    ventas_por_mes.plot(kind="line", marker="o", color="#E94560", linewidth=2)
    plt.title("Evolucion de ventas por mes")
    plt.xlabel("Mes")
    plt.ylabel("Total en pesos")
    plt.tight_layout()
    plt.savefig(os.path.join(CARPETA_GRAFICAS, "ventas_por_mes.png"))
    plt.close()

    # GRAFICA 4 - Torta por sede
    plt.figure(figsize=(8, 8))
    ventas_por_sede.plot(
        kind="pie",
        autopct="%1.1f%%",
        startangle=140,
        colors=["#1A1A2E", "#16213E", "#0F3460", "#E94560"],
    )
    plt.title("Participacion de ventas por sede")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig(os.path.join(CARPETA_GRAFICAS, "ventas_por_sede_pie.png"))
    plt.close()

    # HTML
    documento_html = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Reporte de analitica</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>

<section class="container">
    <section class="row">
        <section class="col-12">
            <h1>REPORTE DE DATOS ASOCIADOS A LAS VENTAS</h1>
            <hr>
            <p>Utilizando PANDAS este es el reporte de ventas de Tech Store.</p>
        </section>
    </section>
</section>

<section class="container">
    <section class="row">
        <section class="col-12">
            <div class="card p-5 shadow border">
                <h3>Total vendido por cada asesor</h3>
                <p>La grafica muestra el total vendido por cada asesor, lo que permite identificar
                a los asesores mas exitosos y aquellos que podrian necesitar apoyo adicional.</p>
                {dataFrame_convertir_html(ventas_por_asesor)}
                <br>
                <img src="graficas/ventas_por_asesor.png" alt="ventas por asesor" class="img-fluid">
            </div>
        </section>
    </section>
</section>

<section class="container mt-4">
    <section class="row">
        <section class="col-12">
            <div class="card p-5 shadow border">
                <h3>Total vendido por categoria de producto</h3>
                <p>Muestra que lineas de producto generan mayor ingreso para el negocio.</p>
                {dataFrame_convertir_html(ventas_por_categoria)}
                <br>
                <img src="graficas/ventas_por_categoria.png" alt="ventas por categoria" class="img-fluid">
            </div>
        </section>
    </section>
</section>

<section class="container mt-4">
    <section class="row">
        <section class="col-12">
            <div class="card p-5 shadow border">
                <h3>Evolucion de ventas por mes</h3>
                <p>Tendencia mensual del total vendido para detectar picos y caidas de demanda.</p>
                {dataFrame_convertir_html(ventas_por_mes.reset_index().rename(columns=dict(mes="Mes", total="Total")))}
                <br>
                <img src="graficas/ventas_por_mes.png" alt="ventas por mes" class="img-fluid">
            </div>
        </section>
    </section>
</section>

<section class="container mt-4 mb-5">
    <section class="row">
        <section class="col-12">
            <div class="card p-5 shadow border">
                <h3>Participacion porcentual por sede</h3>
                <p>Distribucion del total de ventas entre las sedes del almacen.</p>
                {dataFrame_convertir_html(ventas_por_sede)}
                <br>
                <img src="graficas/ventas_por_sede_pie.png" alt="ventas por sede" class="img-fluid">
            </div>
        </section>
    </section>
</section>

</body>
</html>"""

    ruta_reporte = os.path.join(CARPETA_REPORTES, "reporte_analitica.html")
    with open(ruta_reporte, "w", encoding="utf-8") as f:
        f.write(documento_html)
    print(f"  Reporte HTML generado en: {ruta_reporte}")
