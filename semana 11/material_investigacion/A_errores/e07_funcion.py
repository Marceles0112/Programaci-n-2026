"""E07 — Funciones: error SIN mensaje

SE PIDE
    1) Ejecute el programa y anote el mensaje (o lo que sale mal).
    2) Clasifique el error, explique la causa con sus palabras y corríjalo.
    3) Compruebe que la salida coincide con la ESPERADA y anótelo en la bitácora.
    Ejecute desde la carpeta material_investigacion:  python A_errores/e07_funcion.py

SALIDA ESPERADA
    Promedio: 80.0
"""
def calcular_promedio(a, b, c):
    promedio = (a + b + c) / 3
    return promedio

resultado = calcular_promedio(80, 90, 70)
print("Promedio:", resultado)

#1) Mensaje de error: Promedio: None
#2) Clasificación: Error lógico, ya que en la función calcular_promedio está incompleta y no tiene un return
#3) Corregido, sale como: Promedio: 80.0