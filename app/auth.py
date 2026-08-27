import bcrypt
import re
from flask import Blueprint, request, jsonify, session, render_template, redirect, url_for, current_app
from flask_mail import Message
from itsdangerous import URLSafeTimedSerializer
from app.models import db, User

auth_bp = Blueprint('auth', __name__)

def hash_password(password):
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def check_password(password, hashed_password):
    return bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8'))

def validate_password(password):
    if len(password) < 6:
        return 'Password must be at least 6 characters'
    if not re.search(r'[A-Z]', password):
        return 'Password must contain at least one uppercase letter'
    if not re.search(r'[0-9]', password):
        return 'Password must contain at least one number'
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return 'Password must contain at least one symbol'
    return None

def get_serializer():
    return URLSafeTimedSerializer(current_app.config['SECRET_KEY'])

def send_confirmation_email(user_email):
    from app import mail
    token = get_serializer().dumps(user_email, salt='email-confirm')
    confirm_url = url_for('auth.confirm_email', token=token, _external=True)

    msg = Message('Confirm your Private Journal account',
                   recipients=[user_email])
    msg.body = f'Click this link to confirm your email: {confirm_url}\n\nThis link expires in 1 hour.'
    mail.send(msg)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'GET':
        return render_template('register.html')

    username = request.form.get('username')
    email = request.form.get('email')
    password = request.form.get('password')

    if not username or not email or not password:
        return render_template('register.html', error='All fields are required')

    password_error = validate_password(password)
    if password_error:
        return render_template('register.html', error=password_error)

    if User.query.filter_by(username=username).first():
        return render_template('register.html', error='Username already exists')

    if User.query.filter_by(email=email).first():
        return render_template('register.html', error='Email already registered')

    hashed_password = hash_password(password)
    new_user = User(username=username, email=email, password_hash=hashed_password)
    db.session.add(new_user)
    db.session.commit()

    try:
        send_confirmation_email(email)
    except Exception as e:
        print(f"Email send failed: {e}")

    return render_template('check_email.html', email=email)

@auth_bp.route('/confirm/<token>')
def confirm_email(token):
    try:
        email = get_serializer().loads(token, salt='email-confirm', max_age=3600)
    except Exception:
        return "This confirmation link is invalid or has expired.", 400

    user = User.query.filter_by(email=email).first()
    if user:
        user.email_confirmed = True
        db.session.commit()
        return redirect(url_for('auth.login'))

    return "User not found.", 404

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')

    username = request.form.get('username')
    password = request.form.get('password')

    user = User.query.filter_by(username=username).first()

    if user and check_password(password, user.password_hash):
        if not user.email_confirmed:
            return render_template('login.html', error='Please confirm your email before logging in')
        session['user_id'] = user.id
        session['username'] = user.username
        return redirect(url_for('routes.index'))
    else:
        return render_template('login.html', error='Invalid credentials')

@auth_bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('auth.login'))
