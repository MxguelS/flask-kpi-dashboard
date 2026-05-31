KPI Dashboard - Flask + MongoDB
===============================

Proyecto demo para gestión y visualización de 2 KPI: Satisfacción del Cliente y Burn Chart.
Incluye:
 - Flask backend
 - MongoDB (pymongo)
 - Frontend con Chart.js
 - Exportar reportes en CSV (y PDF si reportlab está disponible)

Ejecución rápida (local):
1. Asegúrate de tener Python 3.8+ y MongoDB (local o Atlas).
2. Clona/descomprime el proyecto.
3. Crea un entorno virtual (recomendado) y instala dependencias:
   python -m venv venv
   source venv/bin/activate   # macOS / Linux
   venv\Scripts\activate    # Windows
   pip install -r requirements.txt
4. Si usas MongoDB local, asegúrate de que esté corriendo en mongodb://localhost:27017
   Si usas MongoDB Atlas, crea un archivo `.env` con MONGO_URI variable.
5. Ejecuta:
   python app.py
6. Abre en tu navegador: http://127.0.0.1:5000

Notas pedagógicas:
 - El proyecto es intencionalmente simple y está pensado como base para trabajo en aula.
 - Puedes extenderlo: autenticación, roles, más KPIs, dashboards por sprint, visualizaciones avanzadas, WebSockets para actualización en tiempo real.
