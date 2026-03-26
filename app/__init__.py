from flask import Flask, redirect
from flask_cors import CORS
from config import Config
from pymongo import MongoClient

app_db = None

def create_app():
    global app_db
    app = Flask(__name__)
    app.config.from_object(Config)
    CORS(app)

    from .routes.auth import bp as auth_bp
    app.register_blueprint(auth_bp)

    from .routes.dashboard import bp as dashboard_bp
    app.register_blueprint(dashboard_bp)

    from .routes.lookup import bp as lookup_bp
    app.register_blueprint(lookup_bp)

    from .routes.ai import bp as ai_bp
    app.register_blueprint(ai_bp)

    from .routes.profile import bp as profile_bp
    app.register_blueprint(profile_bp)

    from .routes.feeds import bp as feeds_bp
    app.register_blueprint(feeds_bp)

    from .routes.export import bp as export_bp
    app.register_blueprint(export_bp)

    from apscheduler.schedulers.background import BackgroundScheduler
    from .routes.feeds import pull_feeds
    scheduler = BackgroundScheduler()
    scheduler.add_job(func=pull_feeds, trigger="interval", hours=1)
    scheduler.start()

    def init_db():
        global app_db
        if app_db is None:
            try:
                client = MongoClient(app.config['MONGO_URI'], serverSelectionTimeoutMS=1000)
                app_db = client.cti_db
                # Test connection
                app_db.command('ping')
                client.close()
            except Exception as e:
                print(f"MongoDB connection failed: {e}")
                app_db = None
        app.db = app_db
    app.before_request(init_db)

    return app
