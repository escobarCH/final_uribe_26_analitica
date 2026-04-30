import random
from datetime import datetime, timedelta
from data.simuladorAsesores import leer_asesores


def generar_ventas(numero_ventas):

    productos = [
        {"nombre": "Audífonos Bluetooth Pro",        "precio": 189000, "descuento": False},
        {"nombre": "Smartwatch Serie 5",              "precio": 320000, "descuento": True},
        {"nombre": "Teclado Mecánico RGB",            "precio": 275000, "descuento": False},
        {"nombre": "Mouse Ergonómico Inalámbrico",    "precio": 145000, "descuento": False},
        {"nombre": "Cámara Web Full HD",              "precio": 230000, "descuento": True},
        {"nombre": "Cargador Inalámbrico 15W",        "precio": 98000,  "descuento": False},
        {"nombre": "Hub USB-C 7 Puertos",             "precio": 165000, "descuento": False},
        {"nombre": "Soporte para Laptop Ajustable",   "precio": 115000, "descuento": True},
        {"nombre": "Auriculares Gamer Surround",      "precio": 210000, "descuento": False},
        {"nombre": "Lámpara LED con Puerto USB",      "precio": 88000,  "descuento": False},
    ]

    categorias = ["Gaming", "Oficina", "Hogar", "Movilidad", "Streaming"]

    asesores = leer_asesores()

    fecha_inicio = datetime(2026, 1, 5)

    ventas = []
    for _ in range(numero_ventas):
        producto  = random.choice(productos)
        cantidad  = random.randint(1, 6)
        fecha     = fecha_inicio + timedelta(days=random.randint(0, 85))
        asesor    = random.choice(asesores)
        categoria = random.choice(categorias)

        venta = {
            "producto":       producto["nombre"],
            "categoria":      categoria,
            "precioUnitario": producto["precio"],
            "cantidad":       cantidad,
            "asesor":         asesor["nombre"],
            "sede":           asesor["sede"],
            "fecha":          fecha,
            "total":          cantidad * producto["precio"],
        }
        ventas.append(venta)

    return ventas


def inyectar_errores_y_exportar(ventas):
    ventas_con_errores = []

    for venta in ventas:
        venta = venta.copy()
        prob = random.random()

        if prob < 0.12:
            venta["producto"] = venta["producto"] + "  "          # espacios extra
        elif prob < 0.25:
            venta["asesor"] = venta["asesor"].upper()             # mayúsculas
        elif prob < 0.35:
            venta["categoria"] = "desconocida"                    # categoría inválida
        elif prob < 0.45:
            venta["cantidad"] = random.choice([0, -2, None])      # cantidad inválida
        elif prob < 0.55:
            venta["precioUnitario"] = None                        # precio nulo
        elif prob < 0.65:
            if isinstance(venta["fecha"], datetime):
                venta["fecha"] = venta["fecha"].strftime("%d/%m/%Y")   # fecha mal formateada
        elif prob < 0.75:
            venta["total"] = random.randint(500, 1000000)         # total inconsistente
        elif prob < 0.85:
            venta["producto"] = venta["producto"].lower()         # producto en minúsculas
        elif prob < 0.92:
            venta["sede"] = ""                                    # sede vacía

        ventas_con_errores.append(venta)

    # Duplicados
    if len(ventas_con_errores) >= 3:
        ventas_con_errores.append(ventas_con_errores[0].copy())
        ventas_con_errores.append(ventas_con_errores[2].copy())

    return ventas_con_errores


def limpiar_ventas(ventas):
    ventas_limpias = []
    vistos = set()

    categorias_validas = {"Gaming", "Oficina", "Hogar", "Movilidad", "Streaming"}

    for v in ventas:
        v = v.copy()

        # 1. Normalizar producto
        if v.get("producto"):
            v["producto"] = v["producto"].strip().title()

        # 2. Normalizar asesor
        if v.get("asesor"):
            v["asesor"] = v["asesor"].strip().title()

        # 3. Normalizar sede
        if not v.get("sede") or not str(v["sede"]).strip():
            v["sede"] = "Sin Sede"
        else:
            v["sede"] = str(v["sede"]).strip().title()

        # 4. Validar categoría
        if v.get("categoria") not in categorias_validas:
            v["categoria"] = "Otros"

        # 5. Validar cantidad
        if not isinstance(v.get("cantidad"), int) or v["cantidad"] <= 0:
            v["cantidad"] = 1

        # 6. Validar precio
        if not isinstance(v.get("precioUnitario"), (int, float)) or v["precioUnitario"] is None:
            continue

        # 7. Normalizar fecha
        if isinstance(v.get("fecha"), str):
            try:
                v["fecha"] = datetime.strptime(v["fecha"], "%d/%m/%Y")
            except ValueError:
                continue

        if isinstance(v.get("fecha"), datetime):
            v["fecha"] = v["fecha"].strftime("%Y-%m-%d")

        # 8. Recalcular total
        v["total"] = v["cantidad"] * v["precioUnitario"]

        # 9. Eliminar duplicados
        clave = (v["producto"], v["asesor"], v["fecha"], v["total"])
        if clave in vistos:
            continue

        vistos.add(clave)
        ventas_limpias.append(v)

    return ventas_limpias
