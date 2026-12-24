"""dashboard.py: dashboard interactivo con Streamlit.
No calcula nada por su cuenta: reutiliza datos.py y analisis.py.
Se ejecuta con:  streamlit run dashboard.py"""

import plotly.graph_objects as go
import streamlit as st

from datos import preparar_datos, SALDO_BAJO, SALDO_ALTO
from analisis import (resumen, ausencias_por_mes, motivos_principales, ranking_ausencias,
                    comparar_anios, disponibilidad_colaboradores, disponibilidad_departamentos,
                    saldo_menor_limite, sin_solicitudes, buscar_colaborador)

# Variables globales: colores del dashboard (cámbielos por los de su empresa)
# Variables globales: colores del dashboard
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

COLORES_NIVEL = {"Alta": "#15803D", "Media": "#D97706", "Baja": "#B91C1C"}

st.set_page_config(page_title="Ausencias y saldos", layout="wide")


# st.cache_data hace que los datos se carguen una sola vez y no en cada clic
@st.cache_data
def cargar():
    return preparar_datos()


resultado = cargar()
if resultado is None:
    st.error("No se pudieron cargar los datos. Revise los archivos CSV.")
    st.stop()
solicitudes, colaboradores, historico = resultado

# ----- Barra lateral: filtros que elige el usuario -----
st.sidebar.title("Filtros")
anios = sorted(solicitudes["Año"].unique())
anio = st.sidebar.selectbox("Año", anios, index=len(anios) - 1)
departamentos = sorted(colaboradores["Departamento"].unique())
elegidos = st.sidebar.multiselect("Departamentos", departamentos, default=departamentos)
limite = st.sidebar.slider("Alerta de saldo menor a (días)", 0, 25, int(SALDO_BAJO))

# Se filtran las tablas por departamento antes de llamar a las funciones de analisis.py
sol = solicitudes[solicitudes["Departamento"].isin(elegidos)]
col = colaboradores[colaboradores["Departamento"].isin(elegidos)]
del_anio = sol[sol["Año"] == anio]

st.title("Ausencias y saldos de vacaciones")
st.caption(f"Año {anio} · {len(elegidos)} departamento(s) seleccionado(s)")

# ----- Tarjetas de indicadores -----
ind = resumen(del_anio)
anterior = resumen(sol[sol["Año"] == anio - 1]) if (anio - 1) in anios else None
c1, c2, c3, c4 = st.columns(4)
c1.metric("Solicitudes aprobadas", ind["aprobadas"])
c2.metric("Días de ausencia", ind["días_ausencia"],
        delta=round(ind["días_ausencia"] - anterior["días_ausencia"], 1) if anterior else None)
c3.metric("Promedio por solicitud", ind["promedio_días"])
c4.metric("Colaboradores sin solicitudes", len(sin_solicitudes(col, del_anio)))

st.divider()

# ----- Fila 1: Ausencias por mes y Motivos principales -----
col1, col2 = st.columns(2)

with col1:
    st.subheader(f"Días de ausencia por mes ({anio})")
    por_mes = ausencias_por_mes(sol, anio)
    fig_mes = go.Figure(
        go.Bar(
            x=list(por_mes.keys()),
            y=list(por_mes.values()),
            marker_color=COLOR_PRINCIPAL,
        )
    )
    fig_mes.update_layout(xaxis_title="Mes", yaxis_title="Días de ausencia", height=380)
    st.plotly_chart(fig_mes, use_container_width=True)

with col2:
    st.subheader("Tipos de permiso más frecuentes")
    motivos = motivos_principales(del_anio)
    fig_motivos = go.Figure(
        go.Pie(
            labels=list(motivos.keys()),
            values=list(motivos.values()),
            hole=0.4,
        )
    )
    fig_motivos.update_layout(height=380)
    st.plotly_chart(fig_motivos, use_container_width=True)

# ----- Fila 2: Comparativa interanual y Disponibilidad por departamento -----
col3, col4 = st.columns(2)

with col3:
    st.subheader(f"Comparativa: {anio} vs {anio - 1}")
    if (anio - 1) in anios:
        comp = comparar_anios(sol, anio, anio - 1)
        fig_comp = go.Figure()
        fig_comp.add_trace(
            go.Bar(name=str(anio - 1), x=comp["Mes"], y=comp[f"Días {anio - 1}"], marker_color=COLOR_GRIS)
        )
        fig_comp.add_trace(
            go.Bar(name=str(anio), x=comp["Mes"], y=comp[f"Días {anio}"], marker_color=COLOR_PRINCIPAL)
        )
        fig_comp.update_layout(barmode="group", yaxis_title="Días de ausencia", height=380)
        st.plotly_chart(fig_comp, use_container_width=True)

    elif (anio - 1) in historico["Año"].values:
        total_anterior = historico[historico["Año"] == (anio - 1)]["Días utilizados"].sum()
        total_actual = sum(ausencias_por_mes(sol, anio).values())
        fig_comp = go.Figure(
            go.Bar(
                x=[str(anio - 1), str(anio)],
                y=[total_anterior, total_actual],
                marker_color=[COLOR_GRIS, COLOR_PRINCIPAL],
                text=[round(total_anterior, 1), round(total_actual, 1)],
                textposition="auto",
            )
        )
        fig_comp.update_layout(yaxis_title="Total de días utilizados", height=380)
        st.plotly_chart(fig_comp, use_container_width=True)
        st.caption(f"Nota: Para {anio - 1} se muestra el total anual registrado en el histórico.")

    else:
        st.info(f"No hay datos registrados para {anio - 1} para comparar.")

with col4:
    st.subheader(f"Ausentismo y disponibilidad por departamento ({anio})")
    disp_dep = disponibilidad_departamentos(col, sol, anio)
    colores_barras = [COLORES_NIVEL[nivel] for nivel in disp_dep["Disponibilidad"]]
    fig_dep = go.Figure(
        go.Bar(
            x=disp_dep["% ausentismo"],
            y=disp_dep["Departamento"],
            orientation="h",
            marker_color=colores_barras,
            text="Disp. " + disp_dep["Disponibilidad"],
            textposition="auto",
        )
    )
    fig_dep.update_layout(
        xaxis_title="% de ausentismo",
        xaxis_ticksuffix="%",
        yaxis={"autorange": "reversed"},
        height=380,
    )
    st.plotly_chart(fig_dep, use_container_width=True)

st.divider()

# ----- Fila 3: Tablas de Ranking, Alertas de Saldo y Disponibilidad -----
col5, col6 = st.columns(2)

with col5:
    st.subheader("Top colaboradores con más ausencias")
    top_aus = ranking_ausencias(del_anio, cantidad=5, mayor=True)
    st.dataframe(top_aus.reset_index(), use_container_width=True, hide_index=True)

    st.subheader(f"Colaboradores con menos de {limite} días disponibles")
    bajos = saldo_menor_limite(col, limite)
    if bajos.empty:
        st.success("No hay colaboradores por debajo de ese límite.")
    else:
        st.dataframe(bajos, use_container_width=True, hide_index=True)

with col6:
    st.subheader("Disponibilidad por colaborador")
    disp_col = disponibilidad_colaboradores(col, sol, anio)
    st.dataframe(disp_col, use_container_width=True, hide_index=True)

st.divider()

# ----- Fila 4: Buscador individual -----
st.subheader("Buscar solicitudes por colaborador")
busqueda = st.text_input("Escriba el nombre o apellido del colaborador:")
if busqueda.strip():
    resultados_busqueda = buscar_colaborador(sol, busqueda)
    if resultados_busqueda.empty:
        st.warning(f"No se encontraron solicitudes para '{busqueda}'.")
    else:
        st.dataframe(resultados_busqueda, use_container_width=True, hide_index=True)