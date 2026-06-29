KPI Dashboard
=============

Aplicación Flask para registrar y visualizar KPIs de proyectos en MongoDB. Soporta siete tipos de métrica: satisfacción del cliente, burn chart, velocidad del equipo, riesgos abiertos, tasa de defectos, cobertura de pruebas y tiempo de entrega. Cada proyecto tiene su propio panel con gráficos e historial.

## Tecnologías

- Python / Flask
- MongoDB (pymongo), base de datos: HospitalDB
- Chart.js (área, barras, pie, radar)
- LM Studio para análisis con IA local
- Exportación CSV y PDF (reportlab opcional para PDF)

## Instalación

Requiere Python 3.8+ y MongoDB corriendo localmente o usar cluster de Mongo Atlas.

```bash
python -m venv venv
source venv/bin/activate      # macOS / Linux
venv\Scripts\activate         # Windows
pip install -r requirements.txt
```

El archivo `.env` en la raíz del proyecto define la conexión:

```
MONGO_URI= [colocas tu Localhost URL o Cluster]
MONGO_DB= [nombre de la base de datos]
```

Para ejecutar:

```bash
python app.py
```

Abrir http://127.0.0.1:5000 en el navegador.

## Análisis con IA

El botón "Analizar con AI" del dashboard envía los datos de KPIs a un servidor local de LM Studio. Hay que tener LM Studio abierto con un modelo cargado antes de usarlo. Si el servidor no está corriendo, el modal muestra el error sin romper el resto de la aplicación.

## Estructura

```
app.py               Punto de entrada Flask
routes/
  proyectos.py       CRUD de proyectos
  kpis.py            Registro, edición, estadísticas y filtros de KPIs
  ai.py              Integración con LM Studio
  reportes.py        Exportación CSV / PDF
database/
  connection.py      Conexión a MongoDB
  config.py          Carga el .env
templates/
  index.html         Lista de proyectos
  dashboard.html     Gráficos e historial de KPIs
static/css/
  index.css          Estilos de index.html
  dashboard.css      Estilos de dashboard.html
```

## Notas

Nació como demo de aula. Si se quiere extender, los pasos más naturales serían agregar autenticación, roles o actualizaciones en tiempo real con WebSockets.
