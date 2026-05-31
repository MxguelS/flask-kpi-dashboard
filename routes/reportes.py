from flask import Blueprint, send_file, Response
from database.connection import db
import csv, io

reportes_bp = Blueprint('reportes', __name__)

@reportes_bp.route('/reporte/csv/<proyecto_id>')
def reporte_csv(proyecto_id):
    raw = list(db.kpis.find({'proyecto_id': proyecto_id}).sort('fecha', 1))
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['tipo', 'valor', 'fecha', 'extra'])
    for r in raw:
        fecha = r.get('fecha').isoformat() if r.get('fecha') else ''
        valor = r.get('valor', '')
        extra = r.get('tareas_pendientes', '') or ''
        writer.writerow([r.get('tipo', ''), valor, fecha, extra])
    mem = io.BytesIO()
    mem.write(output.getvalue().encode('utf-8'))
    mem.seek(0)
    return send_file(mem, mimetype='text/csv', download_name=f'reporte_{proyecto_id}.csv', as_attachment=True)

@reportes_bp.route('/reporte/pdf/<proyecto_id>')
def reporte_pdf(proyecto_id):
    try:
        from reportlab.lib.pagesizes import letter
        from reportlab.pdfgen import canvas
    except Exception:
        return Response('ReportLab no está instalado en el entorno del servidor.', status=500)
    raw = list(db.kpis.find({'proyecto_id': proyecto_id}).sort('fecha', 1))
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    c.setFont('Helvetica-Bold', 14)
    c.drawString(30, 750, f'Reporte KPI - Proyecto {proyecto_id}')
    y = 720
    c.setFont('Helvetica', 10)
    for r in raw:
        fecha = r.get('fecha').isoformat() if r.get('fecha') else ''
        valor = r.get('valor', '')
        line = f"{r.get('tipo', '')} | valor: {valor} | fecha: {fecha}"
        c.drawString(30, y, line[:100])
        y -= 14
        if y < 50:
            c.showPage()
            y = 750
    c.save()
    buffer.seek(0)
    return send_file(buffer, mimetype='application/pdf', download_name=f'reporte_{proyecto_id}.pdf', as_attachment=True)