"""PROYECTO · PARTE 2 — analisis.py: responder preguntas
Cada función RECIBE la tabla por parámetro y DEVUELVE su respuesta con return.
Dentro de las funciones: no use print ni input, y no lea el CSV.
La tabla que reciben ya trae la columna "Saldo".

FUNCIÓN GUIADA
  1. filtrar_periodo(datos, inicio, fin)
       Devuelva solo las filas cuyo Año esté entre inicio y fin, ambos incluidos.

RETOS
  2. anios_saldo_menor(datos, limite)
       Devuelva las filas con Saldo menor que limite, mostrando solo las columnas
       "Año" y "Saldo".

  3. resumen(datos)
       Devuelva un diccionario con estas claves exactas:
         "anios"                → cantidad de registros
         "total_nacimientos"    → suma de los nacimientos
         "total_defunciones"    → suma de las defunciones
         "promedio_nacimientos" → promedio de los nacimientos

  4. anio_mayor(datos, columna)
       Busque la fila con el valor más alto en esa columna y devuelva una tupla
       (año, valor). Los dos deben ser números enteros.

  5. mi_pregunta(datos)                      ← LA INVENTA USTED
       Invente UNA pregunta propia sobre estos datos y respóndala con código.
       - Escriba la pregunta, en una oración, como docstring de la función.
       - Devuelva algo (tabla, número, diccionario o tupla); no use print.
       - No modifique la tabla recibida.
       - Debe funcionar con cualquier tabla de este formato.
       - No puede repetir una función que ya existe en el proyecto.

PRUEBAS
  6. Al final, dentro de  if __name__ == "__main__":
       - Pida la tabla a datos.py (importe preparar_datos). Si es None, no siga.
       - Llame a cada función y muestre lo que devuelve.

Ejecute:  python proyecto/analisis.py
Compruebe: python verificar.py analisis

© 2026 Prof. Andrés Mena Abarca · TD10 Programación · Material de uso educativo.
"""

# Escriba TODO su código debajo de esta línea
def resumen(df):
     resumen = {
          "Años" : len(df),
          "Total Nacimientos": int(df["Nacimientos"].sum())
     }
     return resumen

def filtrar_periodo(df, inicio, fin):
     """
          Esta función filtra los datos de un DataFrame según un rango de años especificado por el usuario.
          Parámetros:
               df (DataFrame): El DataFrame que contiene los datos a filtrar.
               inicio (int): El año de inicio del rango.
               fin (int): El año de fin del rango.
          Retorna:
               DataFrame: Un nuevo DataFrame que contiene solo las filas cuyo año está entre inicio y fin, ambos incluidos.
     """
     filtro = (df["Año"] >= inicio) & (df["Año"] <= fin)
     return df.loc[filtro]

def saldo_menor_limite(df, limite):
     return df[df["Saldo"] < limite]

def anios_record(df):
     anio_mayor_nacimientos = int(df.loc[df["Nacimientos"].idxmax(), "Año"])
     anio_mayor_defunciones = int(df.loc[df["Defunciones"].idxmax(), "Año"])
     anio_menor_nacimientos = int(df.loc[df["Nacimientos"].idxmin(), "Año"])
     anio_menor_defunciones = int(df.loc[df["Defunciones"].idxmin(), "Año"])
     return anio_mayor_nacimientos, anio_mayor_defunciones, anio_menor_nacimientos, anio_menor_defunciones

def mi_pregunta(df):
     """ Pregunta: ¿Cuál es el año con el mismo número de nacimientos y defunciones? """
     iguales = df[df["Nacimientos"] == df["Defunciones"]]
     return iguales ["Año"].tolist()

if __name__ == "__main__":
     from datos import preparar_datos
     df = preparar_datos()
     print("\nResumen:", resumen(df))