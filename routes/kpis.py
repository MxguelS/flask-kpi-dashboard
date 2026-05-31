from flask import Blueprint, request, jsonify
from datetime import datetime
from database.connection import db

kpis_bp = Blueprint('kpis', __name__)

TIPOS_VALIDOS = [
    "Satisfacción del Cliente",
    "Burn Chart",
    "Velocidad del Equipo",
    "Riesgos Abiertos",
    "Tasa de Defectos",
    "Cobertura de Pruebas",
    "Tiempo de Entrega",
]

@kpis_bp.route('/api/registrar_kpi', methods=['POST'])
def registrar_kpi():
    payload = request.get_json()
    if not payload or 'tipo' not in payload or 'valor' not in payload:
        return jsonify({'ok': False, 'message': 'Faltan campos requeridos'}), 400
    if payload['tipo'] not in TIPOS_VALIDOS:
        return jsonify({'ok': False, 'message': 'Tipo de KPI no válido'}), 400
    payload['fecha'] = datetime.utcnow()
    db.kpis.insert_one(payload)
    return jsonify({'ok': True, 'message': 'KPI registrado'})

@kpis_bp.route('/api/obtener_kpis/<proyecto_id>')
def obtener_kpis(proyecto_id):
    filtro = {'proyecto_id': proyecto_id}

    # Filtro opcional por sprint
    sprint = request.args.get('sprint')
    if sprint:
        filtro['sprint'] = int(sprint)

    raw = list(db.kpis.find(filtro).sort('fecha', 1))
    kpis = []
    for r in raw:
        r['_id'] = str(r['_id'])
        r['fecha'] = r.get('fecha').isoformat() if r.get('fecha') else None
        kpis.append(r)
    return jsonify(kpis)

@kpis_bp.route('/api/tipos_kpi')
def tipos_kpi():
    return jsonify(TIPOS_VALIDOS)