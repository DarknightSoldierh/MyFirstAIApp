from flask import Flask, jsonify
from app import db

app = Flask(__name__)

@app.route('/healthz', methods=['GET'])
def healthz():
    try:
        db.session.execute("SELECT 1")
        return jsonify({'status': 'UP'}), 200
    except Exception as e:
        return jsonify({'status': 'DOWN', 'error': str(e)}), 500
