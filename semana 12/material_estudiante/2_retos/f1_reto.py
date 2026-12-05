"""FILTRO 1 · RETO — Ahora usted
Cargue el CSV en la variable datos y cree estas variables:

  total_filas   cantidad de registros
  primer_anio   el año más antiguo
  ultimo_anio   el año más reciente
  ultimos       tabla con los últimos 5 registros

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Muestre las cuatro con print. Calcule todo: no escriba los números a mano.
RESULTADO ESPERADO: total_filas es 75.

Compruebe: python verificar.py r1
"""

# Escriba TODO su código debajo de esta línea

import pandas as pd

from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

datos = pd.read_csv(RUTA)

total_filas = len(datos)
primer_anio = min(datos["Año"])
ultimo_anio = max(datos["Año"])
ultimos = datos.tail(5)

print(f"\nTotal de filas:", "\n", total_filas)
print(f"\nPrimer año:", "\n", primer_anio)
print(f"\nÚltimo año:", "\n", ultimo_anio)
print(f"\nÚltimos 5 años:", "\n", ultimos)
