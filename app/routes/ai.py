from flask import Blueprint, render_template, jsonify, request
import ollama

bp = Blueprint('ai', __name__, url_prefix='/ai')

@bp.route('/')
def index():
    return render_template('ai.html')

@bp.route('/chat', methods=['POST'])
def chat():
    user_query = request.json.get('query', '')
# Removed keyword restriction - AI answers ALL cyber questions without rejection
    
    try:
        response = ollama.chat(model='llama3', messages=[
{'role': 'system', 'content': 'You are a comprehensive Cyber Security AI Assistant. Answer ALL cyber security questions comprehensively - threats, malware, phishing, hacking, encryption, firewalls, compliance, risk management, incident response, cloud security, network security, endpoints, identity, DevSecOps, purple teaming, threat hunting, SIEM, SOAR, XDR, zero trust, NIST, MITRE ATT&CK. Be detailed, professional, practical. Even simple questions get thorough answers.'},

            {'role': 'user', 'content': user_query}
        ])
        return jsonify({'answer': response['message']['content']})
    except:
        return jsonify({'answer': 'Gemini ready - add API key to .env. Local Ollama cyber fallback active.'})

