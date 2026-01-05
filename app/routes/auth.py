from flask import Blueprint, render_template, request, redirect, url_for, flash, make_response
from flask_login import login_user, logout_user, current_user
from app.db import get_user, add_user, is_admin

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

class User:
    def __init__(self, id, username, is_admin):
        self.id = id
        self.username = username
        self.is_admin = is_admin
        self.is_authenticated = True
        self.is_active = True
        self.is_anonymous = False
    
    def get_id(self):
        return str(self.id)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Page de connexion"""
    if current_user.is_authenticated:
        return redirect(url_for('public.home'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        remember = request.form.get('remember', False)
        
        if not username or not password:
            flash('Veuillez remplir tous les champs', 'error')
            return render_template('auth/login.html')
        user_data = get_user(username)
        if user_data and len(user_data) > 0:
            u = user_data[0]
            if u[2] == password:
                user = User(id=str(u[0]), username=u[1], is_admin=bool(u[3]))
                login_user(user, remember=bool(remember))
                resp = make_response(redirect(url_for('public.home')))
                if remember:
                    resp.set_cookie('username', username, max_age=30*24*60*60)
                flash(f'Bienvenue {username} !', 'success')
                return resp
        flash('Identifiants incorrects', 'error')
    return render_template('auth/login.html')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """Page d'inscription"""
    if current_user.is_authenticated:
        return redirect(url_for('public.home'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        password_confirm = request.form.get('password_confirm')
        
        if not username or not password or not password_confirm:
            flash('Veuillez remplir tous les champs', 'error')
            return render_template('auth/register.html')
        
        if password != password_confirm:
            flash('Les mots de passe ne correspondent pas', 'error')
            return render_template('auth/register.html')
        existing_user = get_user(username)
        if existing_user and len(existing_user) > 0:
            flash('Ce nom d\'utilisateur est déjà pris', 'error')
            return render_template('auth/register.html')
        add_user(username, password, 0)
        flash('Compte créé avec succès ! Vous pouvez maintenant vous connecter.', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('auth/register.html')

@auth_bp.route('/logout')
def logout():
    """Déconnexion"""
    resp = make_response(redirect(url_for('public.home')))
    resp.set_cookie('username', '', max_age=0)
    logout_user()
    flash('Vous avez été déconnecté', 'info')
    return resp