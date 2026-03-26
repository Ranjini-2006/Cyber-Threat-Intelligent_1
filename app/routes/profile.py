from flask import Blueprint, render_template, session, redirect, url_for

bp = Blueprint('profile', __name__, url_prefix='/profile')

@bp.route('/')
def index():
    if 'user' not in session:
        return redirect(url_for('auth.index'))
    return render_template('profile.html')

