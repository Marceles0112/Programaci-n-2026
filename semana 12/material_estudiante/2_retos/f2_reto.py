"""FILTRO 2 · RETO — Las defunciones
Cargue el CSV en datos y cree:

  tabla_defunciones      tabla con las columnas "Año" y "Defunciones"
  total_defunciones      suma de todas las defunciones
  promedio_defunciones   promedio
  max_defunciones        valor más alto
  min_defunciones        valor más bajo

Muestre los resultados con un mensaje claro para cada uno.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r2
"""

# Escriba TODO su código debajo de esta línea
import pandas as pd

from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

datos = pd.read_csv(RUTA)

filtro = ["Año", "Defunciones"]

defunciones = datos[filtro]
total_defunciones = defunciones["Defunciones"].sum()
promedio_defunciones = defunciones["Defunciones"].mean()
max_defunciones = defunciones["Defunciones"].max()
min_defunciones = defunciones["Defunciones"].min()

print(f"\nTotal de defunciones: {total_defunciones}")
print("-" * 50)
print(f"\nPromedio de defunciones: {promedio_defunciones:.2f}")
print("-" * 50)
print(f"\nCantidad maxima de defunciones: {max_defunciones}")
print("-" * 50)
print(f"\nCantidad minima de defunciones: {min_defunciones}")
