"""datos.py: Es la puerta de entrada de los datos que forma parte del Excel al código, aquí se leen los CSV."""

# Parte 1: se importan las librerias que se van a utilizar que son, pathlib y pandas.
from pathlib import Path

import pandas as pd

# Parte 2: se crean las variables globales a utilizar, osea se definen las rutas que se van a utilizar a los largo del proyecto.
CARPETA = Path(__file__).parent
RUTA_SOLICITUDES = CARPETA / "solicitudes.csv" # Aquí están las socilitudes de vacaciones de los colaboradores, estas fueron realizadas durante este año.
RUTA_COLABORADORES = CARPETA / "registro de colaboradores.csv"  # Aquí está el registro de la información de cada colaborador
RUTA_HISTORICO = CARPETA / "historico.csv" # Aquí están los registros históricos de vacaciones de cada colaborador, desde el año 2019
SALDO_ALTO = 20   # días disponibles a partir de los cuales el saldo es alto
SALDO_BAJO = 5    # días disponibles por debajo de los cuales el saldo es bajo

def cargar_datos(ruta):
    #Lee el CSV y devuelve la tabla. Si no existe la tabla, avisa y devuelve None.
    try:
        datos = pd.read_csv(ruta, sep=";", decimal=",")
        return datos
    except FileNotFoundError:
        print(f"No se encontró el archivo {ruta}")
        return None
    except (pd.errors.EmptyDataError, pd.errors.ParserError):
        print(f"El archivo está vacío o mal formado: {ruta}")
        return None


def limpiar_solicitudes(df):
    #Hace una copia limpia de los datos, elimina los datos duplicados y hace una conversión de fechas y números.
    copia = df.drop_duplicates(subset="ID de solicitud").copy()
    # Conversión 1: texto a fecha
    for columna in ["Fecha de inicio", "Fecha de fin", "Fecha de solicitud"]:
        copia[columna] = pd.to_datetime(copia[columna], dayfirst=True, errors="coerce")
    # Conversión 2: texto a número (lo vacío queda en 0)
    copia["Horas solicitadas"] = pd.to_numeric(copia["Horas solicitadas"], errors="coerce").fillna(0)
    return copia.dropna(subset=["ID", "Fecha de inicio", "Fecha de fin"])


def agregar_alerta(df):
    #Hace una COPIA de colaboradores y crea la columna "Alerta" según los días disponibles. 
    # (Esta columna funciona para conocer quienes tienen más días de vacaciones disponibles y quienes no)
    # Se trabaja sobre la copia limpia de los datos por mayor seguridad.
    copia = df.copy()
    alertas = []
    for dias in copia["Días disponibles 2026"]:
        if dias >= SALDO_ALTO:
            alertas.append("Saldo alto")
        elif dias <= SALDO_BAJO:
            alertas.append("Saldo bajo")
        else:
            alertas.append("Normal")
    copia["Alerta"] = alertas
    return copia


def preparar_datos():
    #Devuelve (solicitudes, colaboradores, historico) listos, o None si algo falló.
    solicitudes = cargar_datos(RUTA_SOLICITUDES)
    colaboradores = cargar_datos(RUTA_COLABORADORES)
    historico = cargar_datos(RUTA_HISTORICO)
    if solicitudes is None or colaboradores is None or historico is None:
        return None
    return limpiar_solicitudes(solicitudes), agregar_alerta(colaboradores), historico


if __name__ == "__main__":
    print("Este es datos.py: la única puerta de entrada a los datos")
    resultado = preparar_datos()
    if resultado is not None:
        solicitudes, colaboradores, historico = resultado
        print(solicitudes.head())
        print(colaboradores[["Nombre", "Días disponibles 2026", "Alerta"]].head())
    cargar_datos("archivo_no_existe")