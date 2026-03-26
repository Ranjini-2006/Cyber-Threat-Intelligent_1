import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-me'
    MONGO_URI = os.environ.get('MONGO_URI') or 'mongodb://localhost:27017/cti_db'
    VT_API_KEY = os.environ.get('VT_API_KEY') or 'YOUR_VIRUSTOTAL_API_KEY'
    ABUSEIPDB_KEY = os.environ.get('ABUSEIPDB_KEY') or 'YOUR_ABUSEIPDB_KEY'
    OLLAMA_BASE_URL = os.environ.get('OLLAMA_BASE_URL') or 'http://localhost:11434'

