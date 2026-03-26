from flask import Blueprint, render_template, jsonify, current_app
import requests
from ..models import save_threat_ioc

bp = Blueprint('lookup', __name__, url_prefix='/lookup')

@bp.route('/')
def index():
    return render_template('lookup.html')

@bp.route('/ip/<ip>')
def check_ip(ip):
    abuse_data = {}
    if current_app.config['ABUSEIPDB_KEY'] != 'YOUR_ABUSEIPDB_KEY':
        abuse_url = f"https://api.abuseipdb.com/api/v2/check"
        params = {'ipAddress': ip, 'maxAgeInDays': 90}
        headers = {'Key': current_app.config['ABUSEIPDB_KEY'], 'Accept': 'application/json'}
        response = requests.get(abuse_url, params=params, headers=headers)
        if response.ok:
            abuse_data = response.json()
    vt_data = {}
    if current_app.config['VT_API_KEY'] != 'YOUR_VIRUSTOTAL_API_KEY':
        headers = {'x-apikey': current_app.config['VT_API_KEY']}
        vt_response = requests.get(f"https://www.virustotal.com/api/v3/ip_addresses/{ip}", headers=headers)
        if vt_response.ok:
            vt_data = vt_response.json()
    threat_level = 'high' if (abuse_data.get('data', {}).get('abuseConfidenceScore', 0) > 50 or vt_data.get('data')) else 'low'
    try:
        save_threat_ioc(current_app.db, 'ip', ip, threat_level, 'abuseipdb+vt', [])
    except:
        pass
    return jsonify({'ip': ip, 'abuseipdb': abuse_data, 'virustotal': vt_data, 'threat_level': threat_level})

@bp.route('/domain/<domain>')
def check_domain(domain):
    vt_data = {}
    if current_app.config['VT_API_KEY'] != 'YOUR_VIRUSTOTAL_API_KEY':
        vt_response = requests.get(f"https://www.virustotal.com/api/v3/domains/{domain}", 
                                   headers={'x-apikey': current_app.config['VT_API_KEY']})
        if vt_response.ok:
            vt_data = vt_response.json()
    threat_level = 'high' if vt_data.get('data') else 'low'
    try:
        save_threat_ioc(current_app.db, 'domain', domain, threat_level, 'vt', [])
    except:
        pass
    return jsonify({'domain': domain, 'virustotal': vt_data, 'threat_level': threat_level})

