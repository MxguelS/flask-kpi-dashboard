# KPI Dashboard
### Flask · MongoDB · Chart.js

> Aplicación web para gestión y visualización de KPIs de proyectos ágiles por sprint.

---

## Tecnologías
![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python) ![Flask](https://img.shields.io/badge/Flask-black?logo=flask) ![MongoDB](https://img.shields.io/badge/MongoDB-Atlas-green?logo=mongodb) ![Bootstrap](https://img.shields.io/badge/Bootstrap-5-purple?logo=bootstrap) ![ChartJS](https://img.shields.io/badge/Chart.js-pink?logo=chartdotjs)

---

## Funcionalidades
- Crear y gestionar proyectos
- Registrar KPIs por sprint
- Filtrar dashboard por sprint
- Gráficas de área, barras, pie y radar
- Exportar reportes en CSV y PDF
- Manejo centralizado de errores

## Estructura
```
proyecto/
├── app.py
├── errors.py
├── .env
├── .gitignore
├── database/
│   ├── config.py
│   └── connection.py
└── routes/
    ├── proyectos.py
    ├── kpis.py
    └── reportes.py
```

## Ejecución

Crea tu archivo `.env` en la raíz:
```env
MONGO_URI=mongodb+srv://usuario:password@cluster.mongodb.net/
MONGO_DB=nombre_base_de_datos
```

Ejecuta:
```bash
python app.py
```

Abre en tu navegador → `http://127.0.0.1:5000`


<!-- Updated documentation -->
