from flask import Flask, request, jsonify
from app import db
from app.models import JournalEntry

app = Flask(__name__)

@app.route('/entries', methods=['GET'])
def get_entries():
    entries = JournalEntry.query.all()
    return jsonify([{'id': entry.id, 'content': entry.content} for entry in entries])

@app.route('/entries', methods=['POST'])
def add_entry():
    data = request.get_json()
    content = data.get('content')

    new_entry = JournalEntry(content=content)
    db.session.add(new_entry)
    db.session.commit()

    return jsonify({'id': new_entry.id, 'content': new_entry.content}), 201
