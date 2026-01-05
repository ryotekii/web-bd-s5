from flask import Flask
from flask_login import LoginManager, UserMixin
import os

class User(UserMixin):
    def __init__(self, id, username, is_admin):
        self.id = id
        self.username = username
        self.is_admin = is_admin
    
    def get_id(self):
        return str(self.id)

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'JHGTF57886GFR5GG6UBTY6GT6GBT'
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    @login_manager.user_loader
    def load_user(user_id):
        from .db import all_users
        users = all_users([str(user_id)])
        if users and len(users) > 0:
            u = users[0]
            return User(id=str(u[0]), username=u[1], is_admin=bool(u[3]))
        return None
    from .routes.public import public_bp
    from .routes.auth import auth_bp
    from .routes.admin import app as admin_app
    app.register_blueprint(public_bp)
    app.register_blueprint(auth_bp)
    for rule in admin_app.url_map.iter_rules():
        if rule.endpoint != 'static':
            app.add_url_rule(
                rule.rule,
                endpoint=rule.endpoint,
                view_func=admin_app.view_functions[rule.endpoint],
                methods=rule.methods
            )
    
    return app