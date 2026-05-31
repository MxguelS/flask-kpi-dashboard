from flask import jsonify, render_template
from bson.errors import InvalidId

def register_errors(app):

    @app.errorhandler(404)
    def not_found(e):
        return render_template('index.html', error="Página no encontrada."), 404

    @app.errorhandler(500)
    def server_error(e):
        return render_template('index.html', error="Error interno del servidor."), 500

    @app.errorhandler(InvalidId)
    def invalid_id(e):
        return render_template('index.html', error="El ID del proyecto no es válido."), 400