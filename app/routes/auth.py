from flask import Blueprint, render_template, request, redirect, url_for, session, flash
bp = Blueprint('auth', __name__, url_prefix='/')

@bp.route('/')
def index():
    if 'user' in session:
        return redirect(url_for('dashboard.index'))
    return render_template('login.html')

@bp.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    # Dummy check - user sets own credentials (no validation)
    session['user'] = username
    flash('Logged in successfully')
    return redirect(url_for('dashboard.index'))

@bp.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('auth.index'))

