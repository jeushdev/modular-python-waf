import os
import secrets

from app.waf.middleware import WAFMiddleware
from flask import Flask
from app.routes import main_bp

def create_app():
    app = Flask(__name__)

    app.secret_key = os.getenv('SECRET_KEY') or secrets.token_hex(32)
    app.config['DASHBOARD_PASSWORD'] = os.getenv('DASHBOARD_PASSWORD')

    app.register_blueprint(main_bp)

    WAFMiddleware(app)

    return app