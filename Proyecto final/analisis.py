"""analisis.py: responde a las preguntas planteadas en el proyecto. Cada función recibe la tabla y devuelve su respuesat con un return. """

#Variable global: esta variable lista con los nombres de los meses. Se utiliza para mostrar el mes de Enero, en lugar el número 1 en los resultados.

meses = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]

#Devuelve solo las solicitudes de vacaciones aprobadas, ya que las rechazadas no son ausencias
def solo_aprobadas(solicitudes):
    filtro = solicitudes ["Estado"] == "Aprobada"
    return solicitudes[filtro]

#Se crea un diccionario con los indicadores a analizar
# 1): Primero se van a separar las solicitudes aprobadas de los permisos de ausencia
# 2): Segundo, se crea el diccionario, cada clave va a ser el nombre del indicador y cada valor es el resultado

def resumen(solicitudes):
    aprobadas = solo_aprobadas(solicitudes)
    
    indicadores = {"solicitudes": len(solicitudes), 
                "aprobadas": len(aprobadas), 
                "días_ausencia": round(float(aprobadas["Días de ausencia"].sum()), 2), 
                "promedio_días": round(float(aprobadas["Días de ausencia"].mean()), 2)}
    return indicadores

# Se devuelven las solicitudes de un año que empiezan entre mes de inicio 
# y mes de fin (1 a 12).

def filtrar_periodo (solicitudes, anio, mes_inicio, mes_fin):
    meses = solicitudes["Fecha de inicio"].dt.month #(dt.month saca el número de mes (1 al 12) de cada fecha de inicio de vacaciones)
    filtro = (solicitudes["Año"] == anio) & ( meses >= mes_inicio) & ( meses <= mes_fin)
    return solicitudes[filtro]

#Se devuelve un diccionario con nombre del mes, días de ausencia de las vacaciones aprobadas de un año.
# 1) Se dejan solo las solicitudes del año que pidio ver el usuario
# 2) Se utiliza groupby para agrupar las filas por mes y sumar los días de ausencia de cada grupo
# 3) Se utiliza el Ciclo for para recorrer los meses del 1 al 12 para que todos aparezcan en el resultado

def ausencias_por_mes(solicitudes, anio):
    aprobadas = solo_aprobadas(solicitudes)
    del_anio = aprobadas[aprobadas["Año"] == anio]
    por_mes = del_anio.groupby(del_anio["Fecha de inicio"].dt.month)["Días de ausencia"].sum()
    resultado = {}

    for numero in range(1, 13):
        resultado[meses[numero - 1]] = round(float(por_mes.get(numero, 0)), 2) # .get va a devuelver 0 si ese mes no tuvo ausencias (así no da error)
    return resultado

# Se devuelve una tupla (semana del año, cantidad de solicitudes) con más ausencias.

def semana_pico(solicitudes):
    aprobadas = solo_aprobadas(solicitudes)
    semanas = aprobadas["Fecha de inicio"].dt.isocalendar().week #se utilizó isocalendar() para que de el número de semana (1 a 53) correspondiente a cada fecha
    conteo = semanas.value_counts() # se utilizó value_counts cuenta cuántas solicitudes hay en cada semana
    return int(conteo.idxmax()), int(conteo.max())

# Se creó un diccionario con los motivos (o tipos de permiso) más frecuentes.
# 1) Se cuenta cuántas veces aparece cada valor en la columna, de mayor a menor

def motivos_principales(solicitudes, columna="Tipo de permiso", cantidad=5):
    aprobadas = solo_aprobadas(solicitudes)
    conteo = aprobadas[columna].value_counts().head(cantidad)
    return conteo.to_dict() # Se utilizó to_dict() para conviertir el resultado en un diccionario 

# Devuelve los colaboradores con más (o menos) días de ausencia.
# 1) Se suman los días de ausencia de cada colaborador
# 2) Se creó una condicional: si es mayor es True devuelve los que más se ausentan, si no, los que menos

def ranking_ausencias(solicitudes, cantidad=5, mayor=True):
    aprobadas = solo_aprobadas(solicitudes)
    total = aprobadas.groupby("Nombre")["Días de ausencia"].sum().round(2)
    if mayor:
        return total.nlargest(cantidad)    # los valores más altos
    return total.nsmallest(cantidad)       # los valores más bajos

# Devuelve la lista de nombres de colaboradores que no tienen ninguna solicitud.
# 1) Se creó set() como un conjunto, para guardar cada ID una sola vez y permite buscar rápido
# 2) Se creó una condicional: si el ID no aparece entre los que hicieron solicitudes, se agrega a la lista

def sin_solicitudes(colaboradores, solicitudes):
    con_solicitud = set(solicitudes["ID"])
    nombres = []
    
    for _, fila in colaboradores.iterrows():
        if fila["ID"] not in con_solicitud:
            nombres.append(fila["Nombre"])
    return nombres

# Devuelve nombre y días disponibles de quienes tienen menos días que el límite.
# 1) Se agregó .loc[filtro, [columnas]] que elige las filas del filtro y solo las columnas de nombre y días disponibles

def saldo_menor_limite(colaboradores, limite):
    filtro = colaboradores["Días disponibles 2026"] < limite
    return colaboradores.loc[filtro, ["Nombre", "Días disponibles 2026"]]

# Devuelve las solicitudes de los colaboradores cuyo nombre contiene el texto.
# Se creó la función str.contains para buscar el texto dentro del nombre; case=False ignora mayúsculas y minúsculas,
# así "guido" encuentra a "Guido Alvarado Castro"

def buscar_colaborador(solicitudes, texto):
    filtro = solicitudes["Nombre"].str.contains(texto, case=False, na=False)
    return solicitudes.loc[filtro, ["Nombre", "Tipo de permiso", "Fecha de inicio",
                                    "Fecha de fin", "Días de ausencia", "Estado"]]


# Prueba
if __name__ == "__main__":
    from datos import preparar_datos
    resultado = preparar_datos()
    if resultado is not None:
        solicitudes, colaboradores, historico = resultado
        print("\n---- PRUEBA DE ANÁLISIS DE AUSENCIAS ----")
        print(f"\nResumen:", resumen(solicitudes))
        print("-" * 30)
        print(f"\nPor mes 2025:", ausencias_por_mes(solicitudes, 2025))
        print(" " * 30)
        print(f"\nSemana pico:", semana_pico(solicitudes))
        print(" " * 30)
        print(f"\nMotivos:", motivos_principales(solicitudes))
        print(" " * 30)
        print(ranking_ausencias(solicitudes, 3))
        print(" " * 30)
        print(f"\nSin solicitudes:", sin_solicitudes(colaboradores, solicitudes))
        print(" " * 30)
        print(saldo_menor_limite(colaboradores, 8))
        print("-" * 100)
        print(buscar_colaborador(solicitudes, "guido").head(3))