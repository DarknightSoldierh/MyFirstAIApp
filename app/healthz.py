from flask import Blueprint, jsonify
from app.models import db

healthz_bp = Blueprint('healthz', __name__)

@healthz_bp.route('/healthz', methods=['GET'])
def healthz():
    try:
        db.session.execute('SELECT 1')
        return jsonify({'status': 'healthy', 'database': 'connected'}), 200
    except Exception as e:
        return jsonify({'status': 'unhealthy', 'error': str(e)}), 500
