"""E03 — Texto y números

SE PIDE
    1) Ejecute el programa y anote el mensaje (o lo que sale mal).
    2) Clasifique el error, explique la causa con sus palabras y corríjalo.
    3) Compruebe que la salida coincide con la ESPERADA y anótelo en la bitácora.
    Ejecute desde la carpeta material_investigacion:  python A_errores/e03_tipo.py

SALIDA ESPERADA
    Hola Ana, tienes 17 años
"""
nombre = "Ana"
edad = 17
print(f"Hola {nombre}, tienes {edad} años")

#1) Mensaje de error: TypeError: can only concatenate str (not "int") to str
#2) Clasificación: este es un TypeError, es un error en la concatenación, lo que provoca que el 
# programa entienda que el string (el texto) es un entero (int) y los intenta concatenar, además de agregar 
# el simbolo de + después de cada palabra
#3) Corregido, sale como Hola Ana, tienes 17 años