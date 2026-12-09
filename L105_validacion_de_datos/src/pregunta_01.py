import csv
import gzip
import json
import os
import re

COLUMNAS_REQUERIDAS = [
    "supplier_id",
    "supplier",
    "country",
    "city",
    "purchase_date",
    "amount",
    "discount",
    "weight",
    "units",
    "unit_price",
    "contact_email",
]

PATRON_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _normalizar_encabezado(nombre):
    nombre = nombre.replace("﻿", "").strip().lower()
    return re.sub(r"\s+", "_", nombre)


def _es_faltante(valor):
    return valor.strip() in ("", "N/A")


def main():
    """
    Antes de limpiar o analizar un conjunto de datos, un analista debe
    documentar qué problemas tiene. En este laboratorio usted no va a limpiar
    `data/ventas.csv.gz`: va a construir un reporte de calidad que deje evidencia
    de sus problemas, tal como están en el archivo.

    Lea `data/ventas.csv.gz` sin modificar sus valores. Para trabajar con los
    encabezados, normalícelos: páselos a minúsculas, elimine los espacios al
    inicio y al final (y cualquier marca BOM) y reemplace los espacios
    internos por `_`. Las columnas requeridas son `supplier_id`, `supplier`,
    `country`, `city`, `purchase_date`, `amount`, `discount`, `weight`,
    `units`, `unit_price` y `contact_email`.

    Escriba el reporte en `submission/data_quality_report.json` con estas
    claves:

    - `row_count`: cantidad de filas de datos.
    - `column_count`: cantidad de columnas.
    - `missing_required_columns`: lista ordenada de columnas requeridas que no
      están en el archivo.
    - `unexpected_columns`: lista ordenada de columnas del archivo que no son
      requeridas.
    - `duplicate_row_count`: cantidad de filas idénticas a una fila anterior.
    - `duplicate_supplier_id_row_count`: cantidad de filas cuyo `supplier_id`
      aparece más de una vez (cuente todas esas filas, no solo las
      repetidas).
    - `missing_value_count_by_column`: diccionario con la cantidad de valores
      faltantes de cada columna. Considere faltantes las celdas vacías y las
      que contienen `N/A`.
    - `invalid_email_count`: cantidad de valores de `contact_email` que no
      tienen la forma `usuario@dominio.extension`.
    - `invalid_unit_count`: cantidad de valores numéricos de `units` que no son
      enteros positivos. Los valores faltantes no se cuentan aquí.
    - `country_values`: lista ordenada de los valores distintos de `country`,
      escritos exactamente como aparecen en el archivo.

    La función también debe retornar el reporte como un diccionario.

    Ejemplo del formato del reporte:

        {
          "row_count": 103,
          "column_count": 11,
          "missing_required_columns": [],
          ...
          "country_values": [" Colombia ", "CO", ...]
        }
    """

    with gzip.open("data/ventas.csv.gz", "rt", encoding="utf-8-sig", newline="") as f:
        lector = csv.reader(f)
        encabezados = [_normalizar_encabezado(h) for h in next(lector)]
        filas = [fila for fila in lector if fila]

    registros = [dict(zip(encabezados, fila)) for fila in filas]

    # Filas identicas a una anterior
    vistas = set()
    duplicadas = 0
    for fila in filas:
        clave = tuple(fila)
        if clave in vistas:
            duplicadas += 1
        vistas.add(clave)

    # Filas cuyo supplier_id aparece mas de una vez
    conteo_ids = {}
    for registro in registros:
        conteo_ids[registro["supplier_id"]] = conteo_ids.get(registro["supplier_id"], 0) + 1
    filas_id_duplicado = sum(c for c in conteo_ids.values() if c > 1)

    faltantes = {
        columna: sum(_es_faltante(r[columna]) for r in registros)
        for columna in encabezados
    }

    emails_invalidos = sum(
        not PATRON_EMAIL.match(r["contact_email"].strip()) for r in registros
    )

    unidades_invalidas = 0
    for registro in registros:
        valor = registro["units"].strip()
        if _es_faltante(valor):
            continue
        try:
            numero = float(valor)
        except ValueError:
            continue
        if numero <= 0 or not numero.is_integer():
            unidades_invalidas += 1

    reporte = {
        "row_count": len(registros),
        "column_count": len(encabezados),
        "missing_required_columns": sorted(
            set(COLUMNAS_REQUERIDAS) - set(encabezados)
        ),
        "unexpected_columns": sorted(set(encabezados) - set(COLUMNAS_REQUERIDAS)),
        "duplicate_row_count": duplicadas,
        "duplicate_supplier_id_row_count": filas_id_duplicado,
        "missing_value_count_by_column": faltantes,
        "invalid_email_count": emails_invalidos,
        "invalid_unit_count": unidades_invalidas,
        "country_values": sorted({r["country"] for r in registros}),
    }

    os.makedirs("submission", exist_ok=True)
    with open("submission/data_quality_report.json", "w", encoding="utf-8") as f:
        json.dump(reporte, f, ensure_ascii=False, indent=2)

    return reporte
