from flask import Blueprint, jsonify, current_app
from ..models import save_threat_ioc
import requests
from datetime import datetime

bp = Blueprint('feeds', __name__, url_prefix='/feeds')

def pull_feeds():
    db = current_app.db
    if db is None:
        print("No MongoDB connection - skipping feeds pull")
        return {'error': 'MongoDB not available - install and start MongoDB service'}
    # Demo feeds
    demo_ips = ['1.2.3.4', 'malicious.example.com']
    for ioc in demo_ips:
        typ = 'ip' if ioc.count('.') == 3 else 'domain'
        try:
            save_threat_ioc(db, typ, ioc, 'med', 'demo_feed')
        except Exception as e:
            print(f"Failed to save IOC {ioc}: {e}")

@bp.route('/pull')
def manual_pull():
    result = pull_feeds()
    return jsonify(result or {'status': 'Feeds pulled successfully (demo data)'})


# Open CTI sources example
def fetch_open_feeds():
    # e.g., AbuseIPDB blacklist download or AlienVault OTX
    pass

