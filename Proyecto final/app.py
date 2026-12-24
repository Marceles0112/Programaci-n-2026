"""app.py: menú interactivo en consola que une datos.py, analisis.py y graficos.py."""

from pathlib import Path
import matplotlib.pyplot as plt

from datos import preparar_datos
from analisis import (
    resumen,
    filtrar_periodo,
    saldo_menor_limite,
    buscar_colaborador,
    disponibilidad_departamentos,
    comparar_anios,
)
from graficos import (
    graficar_ausencias_mes,
    graficar_motivos,
    graficar_saldos,
    graficar_comparativa,
    graficar_disponibilidad,
    graficar_historico,
)

CARPETA = Path(__file__).parent


def main():
    resultado = preparar_datos()
    if resultado is None:
        input("No se pudieron cargar los datos. Presione Enter para salir...")
        return

    solicitudes, colaboradores, historico = resultado

    while True:
        print("\n---- SISTEMA DE ANÁLISIS DE AUSENCIAS ----")
        print("1 - Resumen general de ausentismo en el año 2026")
        print("2 - Consultar solicitudes por periodo")
        print("3 - Colaboradores con saldo de disponibilidad de días menor a un límite")
        print("4 - Buscar historial de un colaborador")
        print("5 - Disponibilidad por departamento")
        print("6 - Comparativa de ausencias entre dos años")
        print("7 - Gráfico de ausencias por mes")
        print("8 - Gráfico de motivos principales de ausencia")
        print("9 - Gráfico de saldos disponibles")
        print("10 - Gráfico comparativo entre dos años")
        print("11 - Gráfico de disponibilidad por departamento")
        print("12 - Gráfico histórico por colaborador")
        print("0 - Salir")

        opcion = input("\nIngrese una opción: ").strip()

        if opcion == "1":
            datos_resumen = resumen(solicitudes)
            print("\n--- Resumen General ---")
            for indicador, valor in datos_resumen.items():
                print(f"{indicador}: {valor}")

        elif opcion == "2":
            try:
                anio = int(input("Ingrese el año: "))
                mes_inicio = int(input("Ingrese el mes inicial (1-12): "))
                mes_fin = int(input("Ingrese el mes final (1-12): "))
            except ValueError:
                print("Error: Debe ingresar números enteros válidos.")
                continue

            tabla = filtrar_periodo(solicitudes, anio, mes_inicio, mes_fin)
            if tabla.empty:
                print("No se encontraron solicitudes en ese periodo.")
            else:
                print(tabla[["ID de solicitud", "Nombre", "Tipo de permiso", "Fecha de inicio", "Días de ausencia", "Estado"]])

        elif opcion == "3":
            try:
                limite = int(input("Ingrese el límite máximo de días disponibles: "))
            except ValueError:
                print("Error: Debe ingresar un número entero válido.")
                continue

            tabla = saldo_menor_limite(colaboradores, limite)
            if tabla.empty:
                print(f"No hay colaboradores con saldo menor a {limite} días.")
            else:
                print(tabla)

        elif opcion == "4":
            texto = input("Ingrese el nombre o apellido del colaborador: ").strip()
            tabla = buscar_colaborador(solicitudes, texto)
            if tabla.empty:
                print(f"No se encontraron solicitudes para '{texto}'.")
            else:
                print(tabla)

        elif opcion == "5":
            try:
                anio = int(input("Ingrese el año a consultar: "))
            except ValueError:
                print("Error: Debe ingresar un año válido.")
                continue

            print(disponibilidad_departamentos(colaboradores, solicitudes, anio))

        elif opcion == "6":
            try:
                anio = int(input("Ingrese el año actual a comparar: "))
                anio_anterior = int(input("Ingrese el año anterior: "))
            except ValueError:
                print("Error: Debe ingresar años válidos.")
                continue

            print(comparar_anios(solicitudes, anio, anio_anterior))

        elif opcion == "7":
            try:
                anio = int(input("Ingrese el año para el gráfico: "))
            except ValueError:
                print("Error: Debe ingresar un año válido.")
                continue

            ruta = CARPETA / f"grafico_meses_{anio}.png"
            graficar_ausencias_mes(solicitudes, anio, ruta)
            print(f"Gráfico guardado en: {ruta.name}")
            plt.show()

        elif opcion == "8":
            ruta = CARPETA / "grafico_motivos.png"
            graficar_motivos(solicitudes, ruta)
            print(f"Gráfico guardado en: {ruta.name}")
            plt.show()

        elif opcion == "9":
            ruta = CARPETA / "grafico_saldos.png"
            graficar_saldos(colaboradores, ruta)
            print(f"Gráfico guardado en: {ruta.name}")
            plt.show()

        elif opcion == "10":
            try:
                anio = int(input("Ingrese el año actual a comparar: "))
                anio_anterior = int(input("Ingrese el año anterior: "))
            except ValueError:
                print("Error: Debe ingresar años válidos.")
                continue

            ruta = CARPETA / f"grafico_comparativa_{anio}_vs_{anio_anterior}.png"
            graficar_comparativa(solicitudes, anio, anio_anterior, ruta)
            print(f"Gráfico guardado en: {ruta.name}")
            plt.show()

        elif opcion == "11":
            try:
                anio = int(input("Ingrese el año para el gráfico: "))
            except ValueError:
                print("Error: Debe ingresar un año válido.")
                continue

            ruta = CARPETA / f"grafico_disponibilidad_{anio}.png"
            graficar_disponibilidad(colaboradores, solicitudes, anio, ruta)
            print(f"Gráfico guardado en: {ruta.name}")
            plt.show()

        elif opcion == "12":
            ruta = CARPETA / "grafico_historico.png"
            graficar_historico(historico, ruta)
            print(f"Gráfico guardado en: {ruta.name}")
            plt.show()

        elif opcion == "0":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción no válida. Por favor, elija un número del 0 al 12.")


if __name__ == "__main__":
    main()