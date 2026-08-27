from flask import Blueprint, request, jsonify, session, render_template, redirect, url_for
from functools import wraps
from app.models import db, JournalEntry

routes_bp = Blueprint('routes', __name__)

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

@routes_bp.route('/')
@login_required
def index():
    user_id = session['user_id']
    entries = JournalEntry.query.filter_by(user_id=user_id).order_by(JournalEntry.created_at.desc()).all()
    return render_template('index.html', entries=entries)

@routes_bp.route('/add_entry', methods=['POST'])
@login_required
def add_entry():
    content = request.form.get('entry')

    if content:
        user_id = session['user_id']
        new_entry = JournalEntry(content=content, user_id=user_id)
        db.session.add(new_entry)
        db.session.commit()

    return redirect(url_for('routes.index'))

@routes_bp.route('/api/entries', methods=['GET'])
@login_required
def get_entries_json():
    user_id = session['user_id']
    entries = JournalEntry.query.filter_by(user_id=user_id).all()
    return jsonify([{'id': entry.id, 'content': entry.content} for entry in entries])
