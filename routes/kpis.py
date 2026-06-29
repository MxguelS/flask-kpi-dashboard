from flask import Blueprint, request, jsonify
from datetime import datetime
from database.connection import db
from bson.objectid import ObjectId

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

_CAMPOS_PERMITIDOS = {'proyecto_id', 'tipo', 'valor', 'sprint', 'tareas_pendientes', 'tareas_completadas'}
_CAMPOS_EDITABLES  = {'valor', 'sprint', 'tareas_pendientes', 'tareas_completadas'}


@kpis_bp.route('/api/registrar_kpi', methods=['POST'])
def registrar_kpi():
    payload = request.get_json()
    if not payload or 'tipo' not in payload or 'valor' not in payload:
        return jsonify({'ok': False, 'message': 'Faltan campos requeridos'}), 400
    if payload['tipo'] not in TIPOS_VALIDOS:
        return jsonify({'ok': False, 'message': 'Tipo de KPI no válido'}), 400
    doc = {k: v for k, v in payload.items() if k in _CAMPOS_PERMITIDOS}
    doc['fecha'] = datetime.utcnow()
    db.kpis.insert_one(doc)
    return jsonify({'ok': True, 'message': 'KPI registrado'})


@kpis_bp.route('/api/obtener_kpis/<proyecto_id>')
def obtener_kpis(proyecto_id):
    filtro = {'proyecto_id': proyecto_id}

    sprint = request.args.get('sprint')
    if sprint:
        try:
            filtro['sprint'] = int(sprint)
        except ValueError:
            return jsonify({'ok': False, 'message': 'Sprint inválido'}), 400

    fecha_desde = request.args.get('fecha_desde')
    fecha_hasta = request.args.get('fecha_hasta')
    if fecha_desde or fecha_hasta:
        filtro['fecha'] = {}
        if fecha_desde:
            try:
                filtro['fecha']['$gte'] = datetime.fromisoformat(fecha_desde)
            except ValueError:
                return jsonify({'ok': False, 'message': 'fecha_desde inválida'}), 400
        if fecha_hasta:
            try:
                filtro['fecha']['$lte'] = datetime.fromisoformat(fecha_hasta + 'T23:59:59')
            except ValueError:
                return jsonify({'ok': False, 'message': 'fecha_hasta inválida'}), 400

    try:
        limit = min(int(request.args.get('limit', 200)), 500)
        offset = int(request.args.get('offset', 0))
    except ValueError:
        return jsonify({'ok': False, 'message': 'limit/offset inválido'}), 400

    raw = list(db.kpis.find(filtro).sort('fecha', 1).skip(offset).limit(limit))
    result = []
    for r in raw:
        r['_id'] = str(r['_id'])
        r['fecha'] = r['fecha'].isoformat() if r.get('fecha') else None
        result.append(r)
    return jsonify(result)


@kpis_bp.route('/api/tipos_kpi')
def tipos_kpi():
    return jsonify(TIPOS_VALIDOS)


@kpis_bp.route('/api/sprints/<proyecto_id>')
def obtener_sprints(proyecto_id):
    sprints = db.kpis.distinct('sprint', {
        'proyecto_id': proyecto_id,
        'sprint': {'$exists': True, '$ne': None}
    })
    return jsonify(sorted(s for s in sprints if isinstance(s, (int, float))))


@kpis_bp.route('/api/kpi/<kpi_id>', methods=['DELETE'])
def eliminar_kpi(kpi_id):
    try:
        oid = ObjectId(kpi_id)
    except Exception:
        return jsonify({'ok': False, 'message': 'ID inválido'}), 400
    result = db.kpis.delete_one({'_id': oid})
    if result.deleted_count == 0:
        return jsonify({'ok': False, 'message': 'KPI no encontrado'}), 404
    return jsonify({'ok': True, 'message': 'KPI eliminado'})


@kpis_bp.route('/api/kpi/<kpi_id>', methods=['PATCH'])
def editar_kpi(kpi_id):
    try:
        oid = ObjectId(kpi_id)
    except Exception:
        return jsonify({'ok': False, 'message': 'ID inválido'}), 400
    payload = request.get_json()
    if not payload:
        return jsonify({'ok': False, 'message': 'Sin datos'}), 400
    update = {k: v for k, v in payload.items() if k in _CAMPOS_EDITABLES}
    if not update:
        return jsonify({'ok': False, 'message': 'Sin campos válidos para editar'}), 400
    result = db.kpis.update_one({'_id': oid}, {'$set': update})
    if result.matched_count == 0:
        return jsonify({'ok': False, 'message': 'KPI no encontrado'}), 404
    return jsonify({'ok': True, 'message': 'KPI actualizado'})


@kpis_bp.route('/api/stats_kpi/<proyecto_id>')
def stats_kpi(proyecto_id):
    tipos = [t for t in TIPOS_VALIDOS if t != 'Burn Chart']
    stats = {}
    for tipo in tipos:
        docs = list(db.kpis.find(
            {'proyecto_id': proyecto_id, 'tipo': tipo, 'valor': {'$type': 'number'}},
            {'valor': 1, '_id': 0}
        ).sort('fecha', 1))
        if not docs:
            continue
        valores = [d['valor'] for d in docs]
        tendencia = None
        if len(valores) >= 2:
            if valores[-1] > valores[-2]:
                tendencia = 'sube'
            elif valores[-1] < valores[-2]:
                tendencia = 'baja'
            else:
                tendencia = 'igual'
        stats[tipo] = {
            'avg': round(sum(valores) / len(valores), 2),
            'min': min(valores),
            'max': max(valores),
            'count': len(valores),
            'tendencia': tendencia
        }
    return jsonify(stats)
