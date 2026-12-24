"""gráficos.py: genera los gráficos del proyecto"""


import matplotlib.pyplot as plt


# Se reutilizan los cálculos de analisis.py y las variables globales de datos.py

from analisis import (ausencias_por_mes, motivos_principales, comparar_anios,
                    disponibilidad_departamentos, promedio_historico,
                    disponibilidad_alta, disponibilidad_media)
from datos import SALDO_BAJO, SALDO_ALTO

# Variable global: estos colores representan el nivel de disponibilidad de los colaboradores

COLOR_PRINCIPAL = "#AA182C"
COLOR_SECUNDARIO = "#072152"
COLOR_GRIS = "#808080"
COLOR_CLARO = "#BDBFC7"
COLOR_NEGRO = "#000000"

PALETA_GRAFICOS = [
    COLOR_PRINCIPAL,
    COLOR_SECUNDARIO,
    COLOR_GRIS,
    COLOR_CLARO,
    COLOR_NEGRO,
]

colores_nivel = {"Alta": "#15803D", "Media": "#D97706", "Baja": "#B91C1C"}

# Gráfico 1: barras con los días de ausencia de cada mes de un año

def graficar_ausencias_mes(solicitudes, anio, archivo):
    por_mes = ausencias_por_mes(solicitudes, anio)   # diccionario {mes: días}
    figura, ejes = plt.subplots(figsize=(10, 6))
    ejes.bar(list(por_mes.keys()), list(por_mes.values()), color=COLOR_PRINCIPAL)
    ejes.set_title(f"Días de ausencia por mes, {anio}")
    ejes.set_xlabel("Mes")
    ejes.set_ylabel("Días de ausencia")
    plt.xticks(rotation=45)   # inclina los meses para que se lean
    plt.tight_layout()        # evita que se corten los rótulos
    plt.savefig(archivo)
    return ejes


# Gráfico 2: circular con los tipos de permiso más frecuentes

def graficar_motivos(solicitudes, archivo):
    motivos = motivos_principales(solicitudes)
    figura, ejes = plt.subplots(figsize=(8, 8))
    ejes.pie(list(motivos.values()), labels=list(motivos.keys()), autopct="%1.1f%%", colors=PALETA_GRAFICOS) # autopct muestra el porcentaje dentro de cada porción
    ejes.set_title("Tipos de permiso más frecuentes")
    plt.tight_layout()
    plt.savefig(archivo)
    return ejes


# Gráfico 3: barras horizontales con los días disponibles de cada colaborador

def graficar_saldos(colaboradores, archivo):
    datos = colaboradores.sort_values("Días disponibles 2026")   #va de menor a mayor
    figura, ejes = plt.subplots(figsize=(10, 6))
    ejes.barh(datos["Nombre"], datos["Días disponibles 2026"], color=COLOR_SECUNDARIO)
    ejes.axvline(SALDO_BAJO, color=colores_nivel["Baja"], linestyle="--", label="Saldo bajo")
    ejes.axvline(SALDO_ALTO, color=colores_nivel["Alta"], linestyle="--", label="Saldo alto")
    ejes.set_title("Días de vacaciones disponibles por colaborador")
    ejes.set_xlabel("Días disponibles")
    ejes.legend()
    plt.tight_layout()
    plt.savefig(archivo)
    return ejes

# Gráfico 4: barras agrupadas, estas comparan los días de ausencia de cada mes entre dos años (2025 y 2026)
def graficar_comparativa(solicitudes, anio, anio_anterior, archivo):
    tabla = comparar_anios(solicitudes, anio, anio_anterior)   # tabla que va mes por mes
    posiciones = range(len(tabla))
    ancho = 0.4
    figura, ejes = plt.subplots(figsize=(11, 6))
    ejes.bar([p - ancho / 2 for p in posiciones], tabla[f"Días {anio_anterior}"], ancho, label=str(anio_anterior), color=COLOR_GRIS)  
    # Las barras del año 2025 van a la izquierda y las del 2026 a la derecha
    ejes.bar([p + ancho / 2 for p in posiciones], tabla[f"Días {anio}"], ancho, label=str(anio), color=COLOR_PRINCIPAL)
    ejes.set_xticks(list(posiciones))
    ejes.set_xticklabels(tabla["Mes"], rotation=45)
    ejes.set_title(f"Días de ausencia por mes: {anio} frente a {anio_anterior}")
    ejes.set_ylabel("Días de ausencia")
    ejes.legend()
    plt.tight_layout()
    plt.savefig(archivo)
    return ejes

# Gráfico 5: barras con el porcentaje de ausentismo de cada departamento
def graficar_disponibilidad(colaboradores, solicitudes, anio, archivo):
    tabla = disponibilidad_departamentos(colaboradores, solicitudes, anio)
    # Ciclo for: se asigna a cada departamento el color de su nivel de disponibilidad
    colores = []
    for nivel in tabla["Disponibilidad"]:
        colores.append(colores_nivel[nivel])
    figura, ejes = plt.subplots(figsize=(10, 6))
    ejes.barh(tabla["Departamento"], tabla["% ausentismo"], color=colores)
    # Líneas con los límites de las variables globales de analisis.py
    ejes.axvline(disponibilidad_alta, color=colores_nivel["Alta"], linestyle="--", label="Límite disponibilidad alta")
    ejes.axvline(disponibilidad_media, color=colores_nivel["Baja"], linestyle="--", label="Límite disponibilidad media")
    ejes.invert_yaxis()   # el departamento con más ausentismo queda arriba
    ejes.set_title(f"Ausentismo por departamento, {anio}")
    ejes.set_xlabel("% de ausentismo")
    ejes.legend()
    plt.tight_layout()
    plt.savefig(archivo)
    return ejes

# Gráfico 6: es de líneas con el promedio de días utilizados por colaborador en cada año 
def graficar_historico(historico, archivo):
    tabla = promedio_historico(historico)
    figura, ejes = plt.subplots(figsize=(10, 5))
    ejes.plot(tabla.index, tabla["Promedio por colaborador"], marker="o", color=COLOR_SECUNDARIO)
    ejes.set_title("Promedio de días utilizados por colaborador (histórico)")
    ejes.set_xlabel("Año")
    ejes.set_ylabel("Días por colaborador")
    plt.tight_layout()
    plt.savefig(archivo)
    return ejes

# Prueba
if __name__ == "__main__":
    from pathlib import Path
    from datos import preparar_datos
    resultado = preparar_datos()
    if resultado is not None:
        solicitudes, colaboradores, historico = resultado
        carpeta = Path(__file__).parent
        graficar_ausencias_mes(solicitudes, 2026, carpeta / "grafico_meses.png")
        graficar_motivos(solicitudes, carpeta / "grafico_motivos.png")
        graficar_saldos(colaboradores, carpeta / "grafico_saldos.png")
        graficar_comparativa(solicitudes, 2026, 2025, carpeta / "grafico_comparativa.png")
        graficar_disponibilidad(colaboradores, solicitudes, 2026, carpeta / "grafico_disponibilidad.png")
        graficar_historico(historico, carpeta / "grafico_historico.png")
        print("Gráficos guardados")
        plt.show()