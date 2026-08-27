from flask import Blueprint, request, jsonify, session
from functools import wraps
from app.models import db, JournalEntry

routes_bp = Blueprint('routes', __name__)

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return jsonify({'error': 'Authentication required'}), 401
        return f(*args, **kwargs)
    return decorated_function

@routes_bp.route('/entries', methods=['GET'])
@login_required
def get_entries():
    user_id = session['user_id']
    entries = JournalEntry.query.filter_by(user_id=user_id).all()
    return jsonify([{'id': entry.id, 'content': entry.content} for entry in entries])

@routes_bp.route('/entries', methods=['POST'])
@login_required
def add_entry():
    data = request.get_json() or {}
    content = data.get('content')

    if not content:
        return jsonify({'error': 'Content is required'}), 400

    user_id = session['user_id']
    new_entry = JournalEntry(content=content, user_id=user_id)
    db.session.add(new_entry)
    db.session.commit()

    return jsonify({'id': new_entry.id, 'content': new_entry.content}), 201
