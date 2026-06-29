from flask import jsonify, render_template, request
from bson.errors import InvalidId

def register_errors(app):

    def _is_api():
        return request.path.startswith('/api/')

    @app.errorhandler(404)
    def not_found(e):
        if _is_api():
            return jsonify({'ok': False, 'message': 'Recurso no encontrado'}), 404
        return render_template('index.html', error="Página no encontrada."), 404

    @app.errorhandler(500)
    def server_error(e):
        if _is_api():
            return jsonify({'ok': False, 'message': 'Error interno del servidor'}), 500
        return render_template('index.html', error="Error interno del servidor."), 500

    @app.errorhandler(InvalidId)
    def invalid_id(e):
        if _is_api():
            return jsonify({'ok': False, 'message': 'ID no válido'}), 400
        return render_template('index.html', error="El ID del proyecto no es válido."), 400