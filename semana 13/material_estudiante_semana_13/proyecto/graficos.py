"""PROYECTO · PARTE 3 — graficos.py: mostrar las respuestas
Cada función RECIBE la tabla, DIBUJA, GUARDA la imagen en "archivo" y DEVUELVE los ejes
(lo que devuelve el método plot de la tabla).
Dentro de las funciones: no use input ni muestre la ventana; eso lo hace app.py.

ANTES DE EMPEZAR
  - Importe pyplot de matplotlib con el alias plt.
  - Importe filtrar_periodo desde analisis: no vuelva a escribir el filtro.

FUNCIÓN GUIADA
  1. graficar_tendencia(datos, archivo)
       - Dibuje un gráfico de LÍNEAS con "Nacimientos" y "Defunciones" según "Año".
       - Póngale título, rótulo al eje X y rótulo al eje Y.
       - Ajuste el diseño para que no se corten los rótulos.
       - Guarde la imagen en archivo y devuelva los ejes.

RETOS
  2. graficar_periodo(datos, inicio, fin, archivo)
       - Igual que el anterior, pero solo con los años entre inicio y fin.
       - Obtenga esos años con su función filtrar_periodo.
       - El título debe mostrar los dos años (por ejemplo, con una f-string).

  3. graficar_saldo(datos, inicio, fin, archivo)
       - Gráfico de BARRAS de la columna "Saldo", una barra por año del periodo.
       - Con título y rótulo en el eje Y. Sin leyenda.

PRUEBAS
  4. Al final, dentro de  if __name__ == "__main__":
       - Pida la tabla a datos.py (importe preparar_datos). Si es None, no siga.
       - Llame a las tres funciones y abra las imágenes que se guardaron.

Ejecute:  python proyecto/graficos.py
Compruebe: python verificar.py graficos

© 2026 Prof. Andrés Mena Abarca · TD10 Programación · Material de uso educativo.
"""
import matplotlib.pyplot as plt

from datos import preparar_datos, filtrar_periodo

# Escriba TODO su código debajo de esta línea
# Este es un gráfico de líneas, que muestra la evolución de los nacimientos y
# defunciones en Costa Rica a lo largo de los años, permite observar la tendencia
# general a largo plazo, y permite entender el comportamiento de los nacimientos y defunciones.

def graficar_tendencias(datos, archivo):
    serie_x = "Año"
    filtro = ["Nacimientos", "Defunciones"]
    grafico = datos.plot(x = serie_x, y = filtro,
                        title = "Nacimientos y defunciones en Costa Rica",
                        xlabel="Año", ylabel="Cantidad",
                        figsize=(10, 6))
    plt.savefig(archivo)
    plt.show()
    plt.close()

# Este es un gráfico de líneas, que muestra una comparación entre dos variables, 
# pero centradas en el año de inicio y el año de fin, mediante la función filtrar_periodo
# tiene como función analizar a mayor detalle lo ocurrido en una época en específico
# esto permite comprender a detalle los datos.

def graficar_periodo(datos, inicio, fin, archivo):
  datos_periodo = filtrar_periodo(datos, inicio, fin)
  serie_x = "Año"
  filtro = ["Nacimientos", "Defunciones"]
  grafico = datos_periodo.plot(x = serie_x, y = filtro,
                title = f"Nacimientos y defunciones por periodo ({inicio} - {fin})",
                xlabel="Año", ylabel="Cantidad",
                figsize=(10, 6))
  plt.savefig(archivo)
  plt.show()
  plt.close()

# Este es un gráfico de barras, que presenta el saldo (diferencia entre nacimientos y defunciones),
# tiene como objetivo permitir comparar en que años hubo un mayor crecimiento de la población 
# y en cuales el crecimiento se redujo.

def graficar_saldo(datos, inicio, fin, archivo):
    datos_filtrados = filtrar_periodo(datos, inicio, fin)
    grafico = datos_filtrados.plot(kind="bar", x="Año", y="Saldo",
                                  title=f"Saldo demográfico ({inicio} - {fin})",
                                  ylabel="Saldo",
                                  legend=False,
                                  figsize=(10, 6))
    plt.savefig(archivo)
    plt.show()
    plt.close()


if __name__ == "__main__":
    df = preparar_datos()
    if df is not None:
        graficar_tendencias(df, "tendencias.png")
        graficar_periodo(df, 2000, 2020, "periodo.png")
        graficar_saldo(df, 2000, 2020, "saldo.png")
        print("Gráficos guardados correctamente.")