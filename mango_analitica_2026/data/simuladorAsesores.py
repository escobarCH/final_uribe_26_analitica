import random
import pandas as pd
from datetime import datetime


def leer_asesores():
    asesores_data = [
        {"id": 1,  "nombre": "Camilo Herrera",    "salario_base": 2800000, "documento": "10023456", "fechaIngreso": datetime(2022, 3, 15), "sede": "Centro Comercial El Tesoro"},
        {"id": 2,  "nombre": "Valeria Ospina",    "salario_base": 2650000, "documento": "10034567", "fechaIngreso": datetime(2021, 7, 1),  "sede": "Centro Comercial Santafé"},
        {"id": 3,  "nombre": "Sebastián Ríos",    "salario_base": 2750000, "documento": "10045678", "fechaIngreso": datetime(2023, 1, 20), "sede": "Centro Comercial El Tesoro"},
        {"id": 4,  "nombre": "Daniela Castaño",   "salario_base": 2900000, "documento": "10056789", "fechaIngreso": datetime(2020, 9, 10), "sede": "Centro Comercial Viva"},
        {"id": 5,  "nombre": "Mateo Londoño",     "salario_base": 2700000, "documento": "10067890", "fechaIngreso": datetime(2022, 11, 5), "sede": "Centro Comercial Santafé"},
        {"id": 6,  "nombre": "Luisa Fernanda Gil", "salario_base": 2850000, "documento": "10078901", "fechaIngreso": datetime(2021, 4, 18), "sede": "Centro Comercial Viva"},
        {"id": 7,  "nombre": "Andrés Morales",    "salario_base": 2600000, "documento": "10089012", "fechaIngreso": datetime(2023, 6, 30), "sede": "Centro Comercial El Tesoro"},
        {"id": 8,  "nombre": "Juliana Restrepo",  "salario_base": 2950000, "documento": "10090123", "fechaIngreso": datetime(2020, 2, 14), "sede": "Centro Comercial Santafé"},
    ]
    return asesores_data


def inyectar_errores_en_asesores(lista_asesores):
    asesores_con_errores = []

    for asesor in lista_asesores:
        asesor_mod = asesor.copy()
        prob = random.random()

        if prob < 0.18:
            asesor_mod["nombre"] = asesor_mod["nombre"] + " "
        elif prob < 0.36:
            asesor_mod["nombre"] = asesor_mod["nombre"].upper()
        elif prob < 0.54:
            asesor_mod["salario_base"] = random.choice([0, -500000, None])
        elif prob < 0.68:
            asesor_mod["documento"] = None
        elif prob < 0.84:
            if isinstance(asesor_mod["fechaIngreso"], datetime):
                asesor_mod["fechaIngreso"] = asesor_mod["fechaIngreso"].strftime("%d/%m/%Y")
        elif prob < 0.92:
            asesor_mod["sede"] = ""

        asesores_con_errores.append(asesor_mod)

    # Duplicados
    if len(asesores_con_errores) >= 2:
        asesores_con_errores.append(asesores_con_errores[0].copy())

    return asesores_con_errores


def limpiar_datos_asesores(lista_asesores):
    asesores_limpios = []
    registros_vistos = set()

    for asesor in lista_asesores:
        a = asesor.copy()

        # Normalizar nombre
        if a.get("nombre"):
            a["nombre"] = a["nombre"].strip().title()

        # Validar salario
        if not isinstance(a.get("salario_base"), (int, float)) or a["salario_base"] <= 0:
            continue

        # Validar documento
        if not a.get("documento"):
            continue

        # Normalizar sede
        if not a.get("sede") or not str(a["sede"]).strip():
            a["sede"] = "Sin Sede"
        else:
            a["sede"] = str(a["sede"]).strip().title()

        # Normalizar fecha
        if isinstance(a.get("fechaIngreso"), str):
            try:
                a["fechaIngreso"] = datetime.strptime(a["fechaIngreso"], "%d/%m/%Y")
            except Exception:
                continue

        if isinstance(a.get("fechaIngreso"), datetime):
            a["fechaIngreso"] = a["fechaIngreso"].strftime("%Y-%m-%d")

        # Eliminar duplicados
        clave = (a["id"], a["documento"])
        if clave in registros_vistos:
            continue

        registros_vistos.add(clave)
        asesores_limpios.append(a)

    return asesores_limpios
