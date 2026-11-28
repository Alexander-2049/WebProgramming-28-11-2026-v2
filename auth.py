# auth.py
from flask import Blueprint, render_template

# 'auth' is the blueprint's name used by url_for()
auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

@auth_bp.route('/login')
def login():
    return "Login Page"

@auth_bp.route('/logout')
def logout():
    return "Logout Page"
