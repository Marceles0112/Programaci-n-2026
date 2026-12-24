# Análisis de ausencias y saldos de vacaciones

Proyecto final del curso **Fundamentos de Python** (Prof. Andrés Mena A.).

**Autora:** María Celeste Madrigal Vargas

## Descripción

Herramienta en Python que procesa los registros de solicitudes de ausencia y los saldos de vacaciones de los colaboradores de la empresa, y genera indicadores, alertas y gráficos para Recursos Humanos y los líderes de área.

Responde preguntas como:

- ¿En qué meses y semanas hay más ausencias, y por qué motivos?
- ¿Qué colaboradores se ausentan más o menos, y quiénes no han hecho solicitudes?
- ¿Quiénes tienen saldos de vacaciones altos o bajos?
- ¿Qué departamentos tienen mayor ausentismo?
- ¿Cómo se comparan las ausencias de un año con las del año anterior?

## Fuente de los datos

Registros de vacaciones y permisos de una empresa, exportados desde Excel a tres archivos CSV:

| Archivo | Contenido |
|---|---|
| `solicitudes.csv` | Solicitudes de ausencia de 2025 y 2026 (tipo de permiso, fechas, días de ausencia, estado) |
| `registro_de_colaboradores.csv` | Colaboradores, departamento, fecha de ingreso y días disponibles |
| `historico.csv` | Días de vacaciones utilizados por colaborador desde 2018 |


## Estructura del proyecto

| Archivo | Función |
|---|---|
| `datos.py` | Carga los CSV con manejo de errores, limpia los datos (duplicados y vacíos) y convierte fechas y números |
| `analisis.py` | Calcula los indicadores: resumen, ausencias por mes, semana pico, motivos, ranking, saldos, disponibilidad y comparativa entre años |
| `graficar.py` | Genera los gráficos con Matplotlib y los guarda como imágenes |
| `app.py` | Menú interactivo en consola que une todos los módulos |
| `dashboard.py` | Dashboard interactivo con Streamlit (complemento opcional) |

## Requisitos

- Librerías:
pip install pandas matplotlib


Para el dashboard (opcional):
pip install streamlit plotly


## Cómo ejecutar

1. Descargue o clone el repositorio y deje todos los archivos `.py` y `.csv` en la misma carpeta.
2. Abra una terminal en esa carpeta.
3. Ejecute el programa principal:

```
python app.py
```

Se muestra un menú. Escriba el número de la opción y presione Enter. Con `0` se sale del programa.

### Opciones del menú

| Opción | Qué hace |
|---|---|
| 1 | Resumen general de ausentismo |
| 2 | Solicitudes de un periodo (pide año, mes inicial y mes final) |
| 3 | Colaboradores con saldo de días disponibles menor a un límite |
| 4 | Historial de solicitudes de un colaborador (por nombre o apellido) |
| 5 | Disponibilidad por departamento (pide año) |
| 6 | Comparativa de ausencias entre dos años |
| 7 | Gráfico de ausencias por mes |
| 8 | Gráfico de motivos principales de ausencia |
| 9 | Gráfico de saldos disponibles |
| 10 | Gráfico comparativo entre dos años |
| 11 | Gráfico de disponibilidad por departamento |
| 12 | Gráfico histórico por año |

Si se escribe un dato inválido (por ejemplo, letras donde va un número), el programa avisa y vuelve al menú.

### Dashboard 
Paso 1: Escribir en la terminal cd "Proyecto final"
Paso 2: Escribir py -m streamlit run dashboard.py en la terminal, presionar Enter para abrir el dashboard


Se abre en el navegador, con filtros por año y departamento, indicadores, gráficos, tablas y un buscador de colaboradores. Funciona de forma local: los datos no salen del computador.

## Indicadores de disponibilidad

El porcentaje de ausentismo se calcula así:

% de ausentismo = días de ausencia aprobados / días laborables del año × 100

| Nivel | Criterio |
|---|---|
| Alta | menos de 5 % |
| Media | de 5 % a 8 % |
| Baja | más de 8 % |

Los límites (5 % y 8 %) y los 250 días laborables son supuestos de la herramienta y se pueden cambiar en las variables globales de `analisis.py`. Los saldos de vacaciones se consideran altos con 20 días o más y bajos con 5 días o menos (variables de `datos.py`).

## Consideraciones

- Los datos de solicitudes cubren solo 2025 y 2026.
- Los 250 días laborables son una aproximación. (La empresa utiliza esta aproximación)

## Metodología IteraFlex

El proceso completo (definir el problema, investigar, plantear una solución, desarrollar, probar y depurar) está documentado en el archivo de IteraFlex entregado con el proyecto.
