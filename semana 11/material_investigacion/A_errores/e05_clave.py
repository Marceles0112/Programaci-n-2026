"""E05 — Diccionarios

SE PIDE
    1) Ejecute el programa y anote el mensaje (o lo que sale mal).
    2) Clasifique el error, explique la causa con sus palabras y corríjalo.
    3) Compruebe que la salida coincide con la ESPERADA y anótelo en la bitácora.
    Ejecute desde la carpeta material_investigacion:  python A_errores/e05_clave.py

SALIDA ESPERADA
    Nombre: Luis
    Grupo: B
"""
estudiante = {"nombre": "Luis", "edad": 18, "grupo": "B"}
print("Nombre:", estudiante["nombre"])
print("Grupo:", estudiante["grupo"])

#1) Mensaje de error: KeyError: 'Grupo'
#2) Clasificación: este es un KeyError, es un error en el print de la linea 15, ya que se escribió Grupo
# con mayúscula, y en el diccionario (linea 13) esa misma palabra se encuentra escrita con minúscula (grupo)
#3) Corregido, sale como: 
# Nombre: Luis
# Grupo: B