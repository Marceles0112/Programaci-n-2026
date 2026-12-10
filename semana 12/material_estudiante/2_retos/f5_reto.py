"""FILTRO 5 · RETO — Preguntas sobre la población
Cargue el CSV en datos y cree:

  columna "Razon"   nacimientos divididos entre defunciones
  pocos             filas con Razon menor que 2, solo columnas "Año" y "Razon"
  top5              los 5 años con MÁS nacimientos, solo "Año" y "Nacimientos",
                    del mayor al menor
  anio_menor_saldo  el año donde (nacimientos - defunciones) fue más pequeño

Pista para el último: investigue idxmin.
RESULTADO ESPERADO: pocos tiene 4 filas.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r5
"""

# Escriba TODO su código debajo de esta línea
import pandas as pd

from pathlib import Path

def cargadatos(archivo = "nacimientos_defunciones.csv"):
  RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"
  datos = pd.read_csv(RUTA)
  return datos

datos = cargadatos()
datos["Razon"] = datos ["Nacimientos"] / datos["Defunciones"] #se crea una nueva columna llamada Razon
print("\n Datos de nacimientos en Costa Rica")
print(datos.head())

filtro = datos ["Razon"] < 2
columnas = ["Año", "Razon"]
pocos = datos.loc[filtro, columnas]
print(" " * 50)
print(f"\n Años con razon menor a 2:\n{pocos}")

filtro = datos["Nacimientos"].nlargest(5).index
top5 = datos.loc[filtro]
ordenados = top5.sort_values("Nacimientos", ascending=False)
print(" " * 50)
print(f"\n Los 5 años con más nacimientos:\n{ordenados [["Año", "Nacimientos"]].head()}")

datos = cargadatos()
datos["saldo"] = datos ["Nacimientos"] - datos["Defunciones"]
anio_menor_saldo = datos.loc[datos["saldo"].idxmin()]
print(" " * 50)
print(f"El año con menor saldo es: {anio_menor_saldo["Año"]}, con un saldo de: {anio_menor_saldo["saldo"]:,.0f}")



