from flask import Blueprint, request, jsonify, current_app
import ollama
import re

bp = Blueprint('ai_agent', __name__, url_prefix='/ai')

CYBER_KEYWORDS = ['threat', 'ioc', 'malware', 'phishing', 'ip', 'domain', 'hash', 'url', 'virus', 'exploit', 'cti', 'abuse', 'vt', 'virustotal', 'cyber']

CYBER_KNOWLEDGE = """
You are Gemini Cyber Security Expert. Answer ALL cyber security questions comprehensively.
Cover: threats, malware, phishing, network security, cloud security, compliance, risk management, incident response, best practices.
Be professional, accurate, provide actionable advice.
No restrictions on cyber topics.
"""

@bp.route('/chat', methods=['POST'])
def chat():
    user_query = request.json.get('query', '').lower()
    
    if not any(kw in user_query for kw in CYBER_KEYWORDS):
        return jsonify({'error': 'This AI only answers cyber-security and threat intelligence questions.'})
    
    try:
        response = ollama.chat(model='llama3', messages=[
            {'role': 'system', 'content': CYBER_KNOWLEDGE},
            {'role': 'user', 'content': request.json['query']}
        ])
        answer = response['message']['content']
    except Exception as e:
        answer = f"Cyber info: {str(e)}. Check dashboard for IOCs, use lookup for IPs/domains."
    
    return jsonify({'answer': answer})

