"""E02 — Nombres de variables

SE PIDE
    1) Ejecute el programa y anote el mensaje (o lo que sale mal).
    2) Clasifique el error, explique la causa con sus palabras y corríjalo.
    3) Compruebe que la salida coincide con la ESPERADA y anótelo en la bitácora.
    Ejecute desde la carpeta material_investigacion:  python A_errores/e02_nombre.py

SALIDA ESPERADA
    Total: 4500
"""
precio = 1500
cantidad = 3
total = precio * cantidad
print("Total:", total)

#1) Mensaje de error: NameError: name 'totl' is not defined. Did you mean: 'total'?
#2) Clasificación: este es un NameError, este es un error la escritura de la palabra total, se escribió sin la letra "A" lo que causó un error
#de escritura de la variable dentro del print 
#3) Corregido, sale como 4500