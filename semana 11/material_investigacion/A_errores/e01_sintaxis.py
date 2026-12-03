"""E01 — Sintaxis

SE PIDE
    1) Ejecute el programa y anote el mensaje (o lo que sale mal).
    2) Clasifique el error, explique la causa con sus palabras y corríjalo.
    3) Compruebe que la salida coincide con la ESPERADA y anótelo en la bitácora.
    Ejecute desde la carpeta material_investigacion:  python A_errores/e01_sintaxis.py

SALIDA ESPERADA
    Aprobado
"""
nota = 85
if nota >= 70:
    print("Aprobado")
else:
    print("Reprobado")

#1) Mensaje de error: SyntaxError: expected ':'
#2) Clasificación: este es un error de sintaxis (SyntaxErrorS), y la causa es que hace falta agregar los dos puntos a la par del 70 
#3) Corregido, sale como Aprobado