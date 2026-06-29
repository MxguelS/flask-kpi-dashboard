import os
from flask import Blueprint, render_template, request, redirect
from datetime import datetime
from database.connection import db
from bson.objectid import ObjectId

proyectos_bp = Blueprint('proyectos', __name__)

def oid_to_str(doc):
    if not doc: return doc
    doc['_id'] = str(doc['_id'])
    return doc

@proyectos_bp.route('/')
def index():
    proyectos = list(db.proyectos.find())
    proyectos = [oid_to_str(p) for p in proyectos]
    return render_template('index.html', proyectos=proyectos,
                           db_name=os.getenv('MONGO_DB', 'kpi_dashboard'))

@proyectos_bp.route('/crear_proyecto', methods=['POST'])
def crear_proyecto():
    nombre = (request.form.get('nombre') or '').strip()
    descripcion = (request.form.get('descripcion') or '').strip()
    if not nombre:
        return redirect('/?error=El nombre no puede estar vacío')
    if not descripcion:
        return redirect('/?error=La descripción no puede estar vacía')
    now = datetime.utcnow()
    db.proyectos.insert_one({
        'nombre': nombre,
        'descripcion': descripcion,
        'fecha_inicio': now
    })
    return redirect('/')

@proyectos_bp.route('/dashboard/<proyecto_id>')
def dashboard(proyecto_id):
    proyecto = db.proyectos.find_one({'_id': ObjectId(proyecto_id)})
    proyecto = oid_to_str(proyecto)
    return render_template('dashboard.html', proyecto=proyecto)