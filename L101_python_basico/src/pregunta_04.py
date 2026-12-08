import csv
import gzip


def _leer_datos():
    with gzip.open("data/data.csv.gz", "rt", encoding="utf-8") as f:
        return [fila for fila in csv.reader(f, delimiter="	") if fila]


def pregunta_04():
    """
    Cuente cuántos registros hay en cada mes, usando la fecha de la tercera
    columna (`date`). Represente el mes como un texto de dos dígitos y retorne
    una lista de tuplas `(mes, cantidad)` ordenada por el mes.

    Ejemplo del formato de la respuesta:

        [("01", 3), ("02", 4), ("03", 2), ...]
    """

    conteo = {}
    for fila in _leer_datos():
        mes = fila[2].split("-")[1]
        conteo[mes] = conteo.get(mes, 0) + 1
    return sorted(conteo.items())
