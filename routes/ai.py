import requests
from flask import Blueprint, jsonify
from database.connection import db

ai_bp = Blueprint('ai', __name__)

_LM_URL = 'http://localhost:1234/v1/chat/completions'


@ai_bp.route('/api/analizar/<proyecto_id>')
def analizar_proyecto(proyecto_id):
    raw = list(db.kpis.find(
        {'proyecto_id': proyecto_id},
        {'tipo': 1, 'valor': 1, '_id': 0}
    ).sort('fecha', -1).limit(100))

    if not raw:
        return jsonify({'ok': False, 'message': 'Sin datos para analizar'}), 404

    resumen_por_tipo = {}
    for doc in raw:
        tipo = doc.get('tipo', 'Desconocido')
        valor = doc.get('valor')
        if isinstance(valor, (int, float)):
            resumen_por_tipo.setdefault(tipo, []).append(valor)

    lineas = [f"- {tipo}: {vals}" for tipo, vals in resumen_por_tipo.items()]
    resumen_texto = '\n'.join(lineas) if lineas else 'Sin valores numéricos disponibles.'

    prompt = (
        f"Eres un analista ágil experto. Analiza los siguientes KPIs de un proyecto de software:\n\n"
        f"{resumen_texto}\n\n"
        f"Proporciona exactamente 3 insights accionables en español, concisos y basados en los datos. "
        f"Máximo 150 palabras en total."
    )

    try:
        resp = requests.post(
            _LM_URL,
            json={
                'model': 'local-model',
                'messages': [{'role': 'user', 'content': prompt}],
                'temperature': 0.7,
                'max_tokens': 50000,
            },
            timeout=30,
        )
        resp.raise_for_status()
        data = resp.json()
        texto = data['choices'][0]['message']['content']
        return jsonify({'ok': True, 'analisis': texto})
    except requests.exceptions.ConnectionError:
        return jsonify({'ok': False, 'message': 'LM Studio no está activo en localhost:1234'}), 503
    except requests.exceptions.Timeout:
        return jsonify({'ok': False, 'message': 'LM Studio tardó demasiado en responder'}), 504
    except Exception as e:
        return jsonify({'ok': False, 'message': f'Error al consultar LM Studio: {str(e)}'}), 500
