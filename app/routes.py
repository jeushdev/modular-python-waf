import hmac

from flask import Blueprint, current_app, render_template, request
from app.waf.telemetry import telemetry_warehouse

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    return render_template('index.html')

@main_bp.route('/submit', methods=['GET', 'POST'])
def submit():
    return "<h3>Success: Request passed through the firewall cleanly!</h3>", 200

@main_bp.route('/admin/dashboard')
def dashboard():
    # Basic auth with any username. Closed when no password is configured.
    password = current_app.config.get('DASHBOARD_PASSWORD')
    if not password:
        return "Set DASHBOARD_PASSWORD to enable the dashboard.", 403
    auth = request.authorization
    if not auth or not hmac.compare_digest((auth.password or '').encode(), password.encode()):
        return "Authentication required.", 401, {'WWW-Authenticate': 'Basic realm="dashboard"'}

    logs_list = telemetry_warehouse.logs

    total_attacks = len(logs_list)

    return render_template(
        'dashboard.html', 
        logs=logs_list, 
        total_attacks=total_attacks
    )