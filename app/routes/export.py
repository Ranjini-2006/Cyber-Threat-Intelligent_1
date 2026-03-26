from flask import Blueprint, send_file, current_app, render_template
import pandas as pd
from io import BytesIO
from ..models import get_trends

bp = Blueprint('export', __name__, url_prefix='/export')

@bp.route('/')
def index():
    return render_template('export.html')

@bp.route('/iocs.csv')
def export_iocs():
    if current_app.db is None:
        return "No DB connection", 503
    iocs = list(current_app.db.iocs.find({}, {'_id': 0}).sort('timestamp', -1).limit(1000))
    if not iocs:
        return "No IOCs found. Do lookups first.", 404
    df = pd.DataFrame(iocs)
    output = BytesIO()
    df.to_csv(output, index=False)
    output.seek(0)
    return send_file(output, mimetype='text/csv', as_attachment=True, download_name='cti_iocs.csv')

@bp.route('/trends.csv')
def export_trends():
    try:
        trends = get_trends(current_app.db)
    except:
        trends = []
    df = pd.DataFrame(trends)
    output = BytesIO()
    df.to_csv(output, index=False)
    output.seek(0)
    return send_file(output, mimetype='text/csv', as_attachment=True, download_name='cti_trends.csv')

