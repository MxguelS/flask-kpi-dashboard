from flask import Flask
from routes.proyectos import proyectos_bp
from routes.kpis import kpis_bp
from routes.reportes import reportes_bp
from routes.ai import ai_bp
from errors import register_errors

app = Flask(__name__)

app.register_blueprint(proyectos_bp)
app.register_blueprint(kpis_bp)
app.register_blueprint(reportes_bp)
app.register_blueprint(ai_bp)

register_errors(app)

if __name__ == '__main__':
    app.run(debug=True, port=5000)