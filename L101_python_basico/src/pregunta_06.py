import csv
import gzip


def _leer_datos():
    with gzip.open("data/data.csv.gz", "rt", encoding="utf-8") as f:
        return [fila for fila in csv.reader(f, delimiter="	") if fila]


def pregunta_06():
    """
    La quinta columna (`metrics`) contiene pares `clave:valor` separados por
    comas. Para cada clave, encuentre el valor mínimo y el valor máximo que
    aparecen en todo el archivo. Retorne una lista de tuplas
    `(clave, mínimo, máximo)` ordenada alfabéticamente por la clave.

    Observe que el orden es mínimo y luego máximo, al contrario de la
    pregunta 5.

    Ejemplo del formato de la respuesta:

        [("aaa", 1, 9), ("bbb", 1, 9), ...]
    """

    valores = {}
    for fila in _leer_datos():
        for par in fila[4].split(","):
            clave, valor = par.split(":")
            valores.setdefault(clave, []).append(int(valor))
    return [(clave, min(v), max(v)) for clave, v in sorted(valores.items())]
