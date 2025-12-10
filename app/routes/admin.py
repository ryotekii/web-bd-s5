from flask import Flask, jsonify, render_template, request, redirect, url_for
from flask_login import (
    LoginManager,
    UserMixin,
    login_user,
    login_required,
    logout_user,
    current_user,
)
from app.db import add_product, is_admin

# FOnction temporaire
def is_user(username: str, password: str):
    return True

app = Flask(__name__)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"


class User(UserMixin):
    def __init__(self, id):
        self.id = id

# Un seul user: "admin"
@login_manager.user_loader
def load_user(user_id):
    return User(user_id)


@login_manager.unauthorized_handler
def unauthorized():
    return redirect(url_for("login"))


@app.route("/admin/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        # User + admin
        if is_user(username, password) and is_admin(username):
            user = User(username)
            login_user(user)
            return redirect(url_for("dashboard"))

        # Mauvais identifiants
        return render_template("admin.html", error="Identifiants invalides")

    # Si déjà connecté, on redirige vers le dashboard
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    return render_template("admin.html")


@app.route("/admin/logout", methods=["GET"])
@login_required
def logout():
    logout_user()
    return redirect(url_for("login"))


@app.route("/admin/dashboard", methods=["GET"])
@login_required
def dashboard():
    return render_template("dashboard.html", user=current_user)

@app.route("/admin/add_product/", methods=["GET", "POST"])
@login_required
def add_product_route():
    if request.method == "POST":
        data = request.get_json()
        label = data.get("label")
        id_product = data.get("id_product")
        descr = data.get("descr")
        prix = data.get("prix")
        categ = data.get("categ")
        image = data.get("image")
        categ_id = data.get("categ_id")
        categ = data.get("categ")
        if not label or not descr or not prix or not categ or not image or not id_product or not categ_id:
            return jsonify({"message": "Données invalides"}), 400
        add_product()
        return jsonify({"message": "Produit ajouté avec succès"}), 200
    return render_template("add_product.html")

if __name__ == "__main__":
    app.run(debug=True)
