"""FILTRO 3 · RETO — Su propio año
Cargue el CSV en datos y cree:

  MI_ANIO              su año de nacimiento (número entre 1950 y 2024)
  desde_mi_anio        registros desde MI_ANIO en adelante (incluido)
  muchas_defunciones   registros con más de 25000 defunciones
  registro_mi_anio        el registro del año 2020

Muestre cada tabla y su cantidad de filas.
RESULTADO ESPERADO: muchas_defunciones tiene 5 filas.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r3
"""

# Escriba TODO su código debajo de esta línea
import pandas as pd

from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

datos = pd.read_csv(RUTA)

MI_ANIO = 2006
filtro = datos["Año"] >= MI_ANIO
desde_mi_anio = datos[filtro]

filtro = datos["Defunciones"] > 25000
muchas_defunciones = datos[filtro]

filtro = datos["Año"] == 2020
registro_2020 = datos[filtro]

print("Tabla desde mi año:\n", desde_mi_anio)
print("-" * 50)
print("Cantidad de filas desde 2006:", len(desde_mi_anio))
print("-" * 50)
print("Datos con más de 25000 defunciones:\n", muchas_defunciones)
print("-" * 50)
print("Cantidad de filas con más de 25000 defunciones:", len(muchas_defunciones))
print("-" * 50)
print("Registros del año 2020:", len(registro_2020))
print("-" * 50)
print("Cantidad de filas del año 2020:", len(registro_2020))