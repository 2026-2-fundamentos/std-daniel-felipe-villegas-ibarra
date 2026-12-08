import re

import pandas as pd


def pregunta_01():
    """
    El archivo `data/clusters_report.txt` es un reporte de clústeres de
    palabras clave pensado para ser leído por una persona, no por un programa:
    los encabezados ocupan varias líneas, las columnas están alineadas con
    espacios y la lista de palabras clave de un clúster continúa en las líneas
    siguientes.

    Su tarea es convertir ese reporte en un DataFrame de Pandas con una fila
    por clúster y las columnas:

    - `cluster`: número del clúster, como entero.
    - `cantidad_de_palabras_clave`: como entero.
    - `porcentaje_de_palabras_clave`: como número decimal; por ejemplo, el
      texto `15,9 %` debe quedar como `15.9`.
    - `principales_palabras_clave`: todas las palabras clave del clúster en un
      solo texto, separadas por una coma y un único espacio.

    Retorne el DataFrame.

    Ejemplo del formato de la respuesta (se omite la última columna):

           cluster  cantidad_de_palabras_clave  porcentaje_de_palabras_clave
        0        1                         105                          15.9
        1        2                         102                          15.4
        ...
    """

    with open("data/clusters_report.txt", encoding="utf-8") as archivo:
        lineas = archivo.readlines()

    # Las lineas de datos empiezan despues de la linea de guiones
    inicio = next(i for i, linea in enumerate(lineas) if linea.startswith("---"))

    registros = []
    for linea in lineas[inicio + 1 :]:
        if not linea.strip():
            continue

        encabezado = re.match(r"^\s+(\d+)\s+(\d+)\s+([\d,]+)\s*%\s+(.*)$", linea)
        if encabezado:
            # Nueva fila de cluster
            registros.append(
                {
                    "cluster": int(encabezado.group(1)),
                    "cantidad_de_palabras_clave": int(encabezado.group(2)),
                    "porcentaje_de_palabras_clave": float(
                        encabezado.group(3).replace(",", ".")
                    ),
                    "principales_palabras_clave": encabezado.group(4).strip(),
                }
            )
        else:
            # Continuacion de las palabras clave del cluster anterior
            registros[-1]["principales_palabras_clave"] += " " + linea.strip()

    for registro in registros:
        texto = re.sub(r"\s+", " ", registro["principales_palabras_clave"])
        texto = texto.strip().rstrip(".")
        palabras = [palabra.strip() for palabra in texto.split(",")]
        registro["principales_palabras_clave"] = ", ".join(palabras)

    return pd.DataFrame(registros)
