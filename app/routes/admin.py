from flask import Flask, jsonify, render_template, request, redirect, url_for
import os
from werkzeug.utils import secure_filename
from flask_login import (  # type: ignore
    LoginManager,
    UserMixin,
    login_user,
    login_required,
    logout_user,
    current_user,
)
from app.db import (
    add_article,
    update_article,
    rm_article,
    get_product,
    all_products,
    all_categs,
    add_categ,
    get_categ,
    update_categ,
    add_categ_to_article,
    add_img_to_article,
    is_admin,
    get_user,
    rm_categ,
    rm_categ_article,
    rm_img_article,
)


def is_user(username: str, password: str):
    user = get_user(username)
    if user and len(user) > 0:
        print(user, user[0][2] == password and is_admin(user[0][0]))
        return user[0][2] == password and is_admin(user[0][0])
    return False


base_dir = os.path.dirname(os.path.dirname(__file__))
app = Flask(
    __name__,
    template_folder=os.path.join(base_dir, "templates"),
    static_folder=os.path.join(base_dir, "static"),
)
app.secret_key = "LACLEFULTRASECRETEQUIVAFALLOIRCHANGER!!"

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"


class User(UserMixin):
    def __init__(self, id):
        self.id = id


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

        if is_user(username, password):
            user = User(username)
            login_user(user)
            return redirect(url_for("dashboard"))

        return render_template("admin/admin_base.html", error="Identifiants invalides")

    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    return render_template("admin/admin_base.html")


@app.route("/admin/logout", methods=["GET"])
@login_required
def logout():
    logout_user()
    return redirect(url_for("login"))


@app.route("/admin/dashboard", methods=["GET"])
@login_required
def dashboard():
    return render_template("admin/dashboard.html", user=current_user)


@app.route("/admin/products", methods=["GET"])
@login_required
def list_products():
    products = all_products()

    categories = all_categs()
    categ_dict = {str(cat[0]): cat[1] for cat in categories}

    products_data = []
    for prod in products:
        products_data.append(
            {
                "id": prod[0],
                "label": prod[1],
                "descr": prod[2],
                "prix": prod[3],
                "categ_id": prod[4],
                "categ_name": categ_dict.get(str(prod[4]), "Aucune")
                if prod[4]
                else "Aucune",
                "img_path": prod[5] if prod[5] else None,
            }
        )

    return render_template("admin/products.html", products=products_data)


@app.route("/admin/products/<id_article>/edit", methods=["GET"])
@login_required
def edit_product_page(id_article):
    product = get_product(id_article)

    if not product or len(product) == 0:
        return redirect(url_for("list_products"))

    prod_data = product[0]

    categories = all_categs()

    product_info = {
        "id": prod_data[0],
        "label": prod_data[1],
        "descr": prod_data[2],
        "prix": prod_data[3],
        "categ_id": prod_data[4],
        "img_path": prod_data[5] if prod_data[5] else None,
    }

    return render_template(
        "admin/edit_product.html", product=product_info, categories=categories
    )


@app.route("/admin/products/<id_article>/update", methods=["POST"])
@login_required
def update_product_route(id_article):
    label = request.form.get("label")
    descr = request.form.get("descr")
    prix = request.form.get("prix")
    categ_id = request.form.get("categ_id")
    image_file = request.files.get("image")

    if not label or not descr or not prix:
        return redirect(url_for("edit_product_page", id_article=id_article))

    try:
        prix = float(prix)
    except (ValueError, TypeError):
        return redirect(url_for("edit_product_page", id_article=id_article))

    update_article(id_article, label, descr, prix)

    if categ_id:
        add_categ_to_article(id_article, categ_id)
    else:
        rm_categ_article(id_article)

    if image_file and image_file.filename:
        filename = secure_filename(image_file.filename)
        image_path = f"img/products/{filename}"
        upload_path = os.path.join(app.static_folder, "img", "products", filename)
        os.makedirs(os.path.dirname(upload_path), exist_ok=True)
        image_file.save(upload_path)
        add_img_to_article(id_article, image_path)

    return redirect(url_for("list_products"))


@app.route("/admin/products/add", methods=["GET", "POST"])
@login_required
def add_product_route():
    if request.method == "GET":
        categories = all_categs()
        return render_template("admin/add_product.html", categories=categories)

    label = request.form.get("label")
    descr = request.form.get("descr")
    prix = request.form.get("prix")
    categ_id = request.form.get("categ_id")
    new_categ_label = request.form.get("new_categ_label")
    image_file = request.files.get("image")

    if not label or not descr or not prix:
        return redirect(url_for("add_product_route"))

    try:
        prix = float(prix)
    except (ValueError, TypeError):
        return redirect(url_for("add_product_route"))

    row_id = add_article(label, descr, prix)

    if new_categ_label:
        add_categ(new_categ_label)

    if categ_id:
        add_categ_to_article(str(row_id), categ_id)

    if image_file and image_file.filename:
        filename = secure_filename(image_file.filename)
        image_path = f"img/products/{filename}"
        upload_path = os.path.join(app.static_folder, "img", "products", filename)
        os.makedirs(os.path.dirname(upload_path), exist_ok=True)
        image_file.save(upload_path)

        add_img_to_article(str(row_id), image_path)

    return redirect(url_for("list_products"))


@app.route("/admin/products/<id_article>/delete", methods=["DELETE", "POST"])
@login_required
def delete_product_route(id_article):
    rm_article(id_article)
    return redirect(url_for("list_products"))


@app.route("/admin/products/<id_article>/category", methods=["POST"])
@login_required
def set_product_category(id_article):
    data = request.get_json() if request.is_json else request.form
    categ_id = data.get("categ_id")

    if not categ_id:
        return jsonify({"message": "categ_id requis"}), 400

    add_categ_to_article(id_article, categ_id)
    return jsonify({"message": "Catégorie assignée avec succès"}), 200


@app.route("/admin/products/<id_article>/category/remove", methods=["DELETE", "POST"])
@login_required
def remove_product_category(id_article):
    rm_categ_article(id_article)
    return jsonify({"message": "Catégorie supprimée du produit avec succès"}), 200


@app.route("/admin/products/<id_article>/image", methods=["POST"])
@login_required
def set_product_image(id_article):
    data = request.get_json() if request.is_json else request.form
    image_path = data.get("image_path")

    if not image_path:
        return jsonify({"message": "image_path requis"}), 400

    add_img_to_article(id_article, image_path)
    return jsonify({"message": "Image assignée avec succès"}), 200


@app.route("/admin/products/<id_article>/image/remove", methods=["DELETE", "POST"])
@login_required
def remove_product_image(id_article):
    rm_img_article(id_article)
    return jsonify({"message": "Image supprimée du produit avec succès"}), 200


@app.route("/admin/categories", methods=["GET"])
@login_required
def list_categories():
    categories = all_categs()

    categories_data = []
    for cat in categories:
        categories_data.append(
            {
                "id": cat[0],
                "label": cat[1],
            }
        )

    return render_template("admin/categories.html", categories=categories_data)


@app.route("/admin/categories/<id_categ>/edit", methods=["GET"])
@login_required
def edit_category_page(id_categ):
    category = get_categ(id_categ)

    if not category or len(category) == 0:
        return redirect(url_for("list_categories"))

    categ_data = category[0]

    category_info = {
        "id": categ_data[0],
        "label": categ_data[1],
    }

    return render_template("admin/edit_category.html", category=category_info)


@app.route("/admin/categories/<id_categ>/update", methods=["POST"])
@login_required
def update_category_route(id_categ):
    label = request.form.get("label")

    if not label:
        return redirect(url_for("edit_category_page", id_categ=id_categ))

    update_categ(id_categ, label)

    return redirect(url_for("list_categories"))


@app.route("/admin/categories/add", methods=["GET", "POST"])
@login_required
def add_category_route():
    if request.method == "GET":
        return render_template("admin/add_category.html")

    label = request.form.get("label")

    if not label:
        return redirect(url_for("add_category_route"))

    add_categ(label)

    return redirect(url_for("list_categories"))


@app.route("/admin/categories/<id_categ>/delete", methods=["DELETE", "POST"])
@login_required
def delete_category_route(id_categ):
    products_in_categ = all_products([id_categ])
    if len(products_in_categ) > 0:
        categories = all_categs()
        categories_data = [{"id": cat[0], "label": cat[1]} for cat in categories]
        return render_template(
            "admin/categories.html",
            categories=categories_data,
            error=f"Impossible de supprimer : {len(products_in_categ)} produit(s) utilisent cette catégorie.",
        )

    rm_categ(id_categ)
    return redirect(url_for("list_categories"))


if __name__ == "__main__":
    app.run(debug=True)
