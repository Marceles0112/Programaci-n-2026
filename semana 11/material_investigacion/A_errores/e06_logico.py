"""E06 — Condiciones: error SIN mensaje

SE PIDE
    1) Ejecute el programa y anote el mensaje (o lo que sale mal).
    2) Clasifique el error, explique la causa con sus palabras y corríjalo.
    3) Compruebe que la salida coincide con la ESPERADA y anótelo en la bitácora.
    Ejecute desde la carpeta material_investigacion:  python A_errores/e06_logico.py

SALIDA ESPERADA
    Aprobados: 3
"""
notas = [70, 55, 90, 70, 40]
aprobados = 0
for nota in notas:
    if nota >= 70:
        aprobados += 1
print("Aprobados:", aprobados)

#1) Mensaje de error: Aprobados: 1
#2) Clasificación: Este es un error lógico, el error está en la condición if, ya que el programa 
# solo está contando las notas mayores (<) a 70, por lo que no está contando las notas que son iguales a 70
#3) Corregido, sale como: Aprobados: 3