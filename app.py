from flask import Flask, render_template, request, redirect, url_for, session
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# In-memory storage for journal entries
journal_entries = []

@app.route('/')
def index():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('index.html', entries=journal_entries)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        session['username'] = username
        return redirect(url_for('index'))
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

@app.route('/add_entry', methods=['POST'])
def add_entry():
    if 'username' not in session:
        return redirect(url_for('login'))
    entry = request.form['entry']
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    journal_entries.append({'entry': entry, 'timestamp': timestamp})
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
