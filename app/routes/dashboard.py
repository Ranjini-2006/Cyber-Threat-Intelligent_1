from flask import Blueprint, render_template, current_app
from ..models import get_trends

bp = Blueprint('dashboard', __name__, url_prefix='/dashboard')

@bp.route('/')
def index():
    trends = []
    iocs = []
    try:
        trends = get_trends(current_app.db)
        iocs = list(current_app.db.iocs.find().sort('timestamp', -1).limit(20))
    except:
        pass  # No DB
    return render_template('dashboard.html', trends=trends, iocs=iocs)

