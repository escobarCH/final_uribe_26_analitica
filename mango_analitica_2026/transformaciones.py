import pandas as pd
from data.simuladorVentas import generar_ventas

# TRANSFORMANDO LOS DATOS EN FUNCION DE DECISIONES UTILES PARA EL NEGOCIO
# PANDAS ==> QUERIES: PERMITEN EXTRAER INFORMACION DE UN SET DE DATOS

datos = generar_ventas(60)
df = pd.DataFrame(datos)
df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce", dayfirst=False)
df["mes"]   = df["fecha"].dt.month
df["nombreDia"] = df["fecha"].dt.day_name()

# 1. QUERY SIMPLE
# VENTAS CON TOTAL SUPERIOR A 600.000 PESOS
ventas_mayores_600 = df.query("total > 600000").head(5)

# 2. QUERY CON DOS CONDICIONES
# VENTAS DE CATEGORIA GAMING CON TOTAL MAYOR A 400.000
ventas_gaming_alto = df.query("total > 400000 and categoria == 'Gaming'")

# 3. QUERY CON VALORES ESPECIFICOS
# VENTAS DEL ASESOR CAMILO HERRERA O VALERIA OSPINA
ventas_camilo_valeria = df.query("asesor == 'Camilo Herrera' or asesor == 'Valeria Ospina'")

# 4. VENTAS DEL MES DE MARZO
ventas_marzo = df.query("mes == 3")

# 5. QUERY CON VARIABLE EXTERNA
sede_buscada = "Centro Comercial Santafé"
ventas_santafe = df.query("sede == @sede_buscada")

# 6. AGRUPACIONES
# TOTAL DE VENTAS POR ASESOR
ventas_agrupadas = df.groupby("asesor")["total"].sum().sort_values(ascending=False)
print("Ventas por asesor:\n", ventas_agrupadas)

# TOTAL DE VENTAS POR CATEGORIA
ventas_por_categoria = df.groupby("categoria")["total"].sum().sort_values(ascending=False)
print("\nVentas por categoria:\n", ventas_por_categoria)

# TOTAL DE VENTAS POR SEDE
ventas_por_sede = df.groupby("sede")["total"].sum().sort_values(ascending=False)
print("\nVentas por sede:\n", ventas_por_sede)

# VENTAS POR MES
ventas_por_mes = df.groupby("mes")["total"].sum()
print("\nVentas por mes:\n", ventas_por_mes)
