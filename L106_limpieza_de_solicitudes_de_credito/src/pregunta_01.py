import os

import pandas as pd

COLUMNAS_DE_TEXTO = [
    "sexo",
    "tipo_de_emprendimiento",
    "idea_negocio",
    "barrio",
    "línea_credito",
]


def _limpiar_texto(serie):
    return (
        serie.str.lower()
        .str.replace(r"[_-]", " ", regex=True)
        .str.replace(r"\s+", " ", regex=True)
        .str.strip()
    )


def _limpiar_fecha(serie):
    fechas = pd.to_datetime(serie, format="%d/%m/%Y", errors="coerce")
    fechas = fechas.fillna(pd.to_datetime(serie, format="%Y/%m/%d", errors="coerce"))
    return fechas.dt.strftime("%Y-%m-%d")


def _limpiar_monto(serie):
    return (
        serie.astype(str)
        .str.replace(r"[$\s,]", "", regex=True)
        .astype(float)
        .astype(int)
    )


def pregunta_01():
    """
    El archivo `data/solicitudes_de_credito.csv.gz` contiene las solicitudes de
    un programa de crédito, pero llegó sucio: tiene una columna de índice que
    no pertenece a los datos, registros duplicados, registros incompletos y
    valores que representan lo mismo escritos de formas distintas en los
    campos de texto, las fechas, el estrato y el monto.

    Su tarea es limpiarlo y guardar el resultado en
    `submission/solicitudes_de_credito.csv`, usando punto y coma (`;`) como
    separador y sin el índice de Pandas.

    El archivo limpio debe cumplir lo siguiente:

    - Contiene solamente las nueve columnas `sexo`, `tipo_de_emprendimiento`,
      `idea_negocio`, `barrio`, `estrato`, `comuna_ciudadano`,
      `fecha_de_beneficio`, `monto_del_credito` y `línea_credito`, en ese
      orden.
    - Los campos de texto están en minúsculas y sus palabras separadas por
      espacios.
    - `estrato` y `monto_del_credito` son números enteros, sin símbolos ni
      separadores de miles.
    - Todas las fechas de `fecha_de_beneficio` usan un mismo formato, por
      ejemplo `AAAA-MM-DD`.
    - No hay registros incompletos. La única excepción es
      `comuna_ciudadano`: sus valores faltantes son parte de los datos
      originales y deben conservarse.
    - No hay registros duplicados.

    Ejemplo del formato del archivo:

        sexo;tipo_de_emprendimiento;idea_negocio;barrio;estrato;...
        femenino;comercio;almacen de ropa en;los cerros el vergel;2;...
        ...
    """

    df = pd.read_csv(
        "data/solicitudes_de_credito.csv.gz",
        sep=";",
        index_col=0,
        encoding="utf-8",
    )

    for columna in COLUMNAS_DE_TEXTO:
        df[columna] = _limpiar_texto(df[columna])

    df["estrato"] = df["estrato"].astype(int)
    df["fecha_de_beneficio"] = _limpiar_fecha(df["fecha_de_beneficio"])
    df["monto_del_credito"] = _limpiar_monto(df["monto_del_credito"])

    columnas = [
        "sexo",
        "tipo_de_emprendimiento",
        "idea_negocio",
        "barrio",
        "estrato",
        "comuna_ciudadano",
        "fecha_de_beneficio",
        "monto_del_credito",
        "línea_credito",
    ]
    df = df[columnas]

    # Eliminar registros incompletos (salvo comuna_ciudadano) y duplicados
    df = df.dropna(subset=[c for c in columnas if c != "comuna_ciudadano"])
    df = df.drop_duplicates()

    os.makedirs("submission", exist_ok=True)
    df.to_csv("submission/solicitudes_de_credito.csv", sep=";", index=False)
