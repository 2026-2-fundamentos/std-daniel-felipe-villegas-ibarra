import csv
import gzip


def _leer_datos():
    with gzip.open("data/data.csv.gz", "rt", encoding="utf-8") as f:
        return [fila for fila in csv.reader(f, delimiter="	") if fila]


def pregunta_08():
    """
    Repita la pregunta 7, pero ahora cada lista de letras debe contener cada
    letra una sola vez y estar ordenada alfabéticamente. Retorne una lista de
    tuplas `(valor, letras)` ordenada por el valor.

    Ejemplo del formato de la respuesta:

        [(0, ["C"]), (1, ["B", "E"]), (2, ["A", "E"]), ...]
    """

    letras = {}
    for fila in _leer_datos():
        letras.setdefault(int(fila[1]), set()).add(fila[0])
    return [(valor, sorted(l)) for valor, l in sorted(letras.items())]
