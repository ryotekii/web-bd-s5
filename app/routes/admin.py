from flask import (
    Blueprint,
    jsonify,
    render_template,
    request,
    redirect,
    url_for,
    current_app,
)
import os
from werkzeug.utils import secure_filename
from flask_login import (  # type: ignore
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
    all_commandes,
    all_users,
    get_commande_det,
)

from app import User

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


def is_user(username: str, password: str):
    user = get_user(username)
    if user and len(user) > 0:
        print(user, user[0][2] == password and is_admin(user[0][0]))
        return user[0][2] == password and is_admin(user[0][0])
    return False


def admin_required(f):
    from functools import wraps

    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            return redirect(url_for("admin.login"))
        if not hasattr(current_user, "is_admin") or not current_user.is_admin:
            return redirect(url_for("admin.login"))
        return f(*args, **kwargs)

    return decorated_function


@admin_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if is_user(username, password):
            user_data = get_user(username)
            u = user_data[0]
            user = User(id=str(u[0]), username=u[1], is_admin=bool(is_admin(u[0])))
            login_user(user)
            return redirect(url_for("admin.dashboard"))

        return render_template("admin/admin_base.html", error="Identifiants invalides")

    if current_user.is_authenticated:
        return redirect(url_for("admin.dashboard"))

    return render_template("admin/admin_base.html")


@admin_bp.route("/logout", methods=["GET"])
@login_required
def logout():
    logout_user()
    return redirect(url_for("admin.login"))


@admin_bp.route("/dashboard", methods=["GET"])
@login_required
def dashboard():
    return render_template("admin/dashboard.html", user=current_user)


@admin_bp.route("/dashboard/graphs", methods=["GET"])
@login_required
def dashboard_graphs():
    commandes = all_commandes()
    users = all_users()
    products = all_products()

    commandes_finalisees = [c for c in commandes if c[2] == 1]
    total_commandes = len(commandes_finalisees)
    paniers_abandonnes = len([c for c in commandes if c[2] == 0])

    clients = [u for u in users if u[3] == 0 or u[3] is None]
    total_clients = len(clients)

    total_produits = len(products)

    produits_dict = {p[0]: {"label": p[1], "prix": p[3]} for p in products}

    ventes_par_produit = {}
    totaux_commandes = []
    revenu_par_client = {}

    for cmd in commandes_finalisees:
        details = get_commande_det(str(cmd[0]))
        total_cmd = 0
        if details:
            for det in details:
                produit_id = det[2]
                qte = det[3]
                prix = produits_dict.get(produit_id, {}).get("prix", 0)
                total_cmd += prix * qte
                ventes_par_produit[produit_id] = (
                    ventes_par_produit.get(produit_id, 0) + qte
                )

        totaux_commandes.append(total_cmd)

        client_id = cmd[1]
        revenu_par_client[client_id] = revenu_par_client.get(client_id, 0) + total_cmd

    panier_moyen = (
        round(sum(totaux_commandes) / len(totaux_commandes), 2)
        if totaux_commandes
        else 0
    )

    revenu_moyen_client = (
        round(sum(revenu_par_client.values()) / len(revenu_par_client), 2)
        if revenu_par_client
        else 0
    )

    commandes_par_client = {}
    for cmd in commandes_finalisees:
        client_id = cmd[1]
        commandes_par_client[client_id] = commandes_par_client.get(client_id, 0) + 1

    nb_moyen_commandes_client = (
        round(sum(commandes_par_client.values()) / len(commandes_par_client), 1)
        if commandes_par_client
        else 0
    )

    top_produits = sorted(ventes_par_produit.items(), key=lambda x: x[1], reverse=True)[
        :5
    ]
    top_produits_labels = [
        produits_dict.get(p[0], {}).get("label", f"Produit {p[0]}")
        for p in top_produits
    ]
    top_produits_ventes = [p[1] for p in top_produits]

    revenu_total = round(sum(totaux_commandes), 2)

    categories = all_categs()
    categs_dict = {c[0]: c[1] for c in categories}
    ventes_par_categ = {}
    for produit_id, qte in ventes_par_produit.items():
        categ_id = None
        for p in products:
            if p[0] == produit_id:
                categ_id = p[4]
                break
        categ_name = (
            categs_dict.get(categ_id, "Sans catégorie")
            if categ_id
            else "Sans catégorie"
        )
        ventes_par_categ[categ_name] = ventes_par_categ.get(categ_name, 0) + qte

    ventes_categ_labels = list(ventes_par_categ.keys())
    ventes_categ_values = list(ventes_par_categ.values())

    users_dict = {u[0]: u[1] for u in users}
    top_clients = sorted(revenu_par_client.items(), key=lambda x: x[1], reverse=True)[
        :5
    ]
    top_clients_labels = [users_dict.get(c[0], f"Client {c[0]}") for c in top_clients]
    top_clients_revenus = [round(c[1], 2) for c in top_clients]

    stats = {
        "total_commandes": total_commandes,
        "paniers_abandonnes": paniers_abandonnes,
        "total_clients": total_clients,
        "total_produits": total_produits,
        "top_produits_labels": top_produits_labels,
        "top_produits_ventes": top_produits_ventes,
        "panier_moyen": panier_moyen,
        "revenu_moyen_client": revenu_moyen_client,
        "nb_moyen_commandes_client": nb_moyen_commandes_client,
        "revenu_total": revenu_total,
        "ventes_categ_labels": ventes_categ_labels,
        "ventes_categ_values": ventes_categ_values,
        "top_clients_labels": top_clients_labels,
        "top_clients_revenus": top_clients_revenus,
    }

    return render_template("admin/graphs.html", stats=stats)


@admin_bp.route("/products", methods=["GET"])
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


@admin_bp.route("/products/<id_article>/edit", methods=["GET"])
@login_required
def edit_product_page(id_article):
    product = get_product(id_article)

    if not product or len(product) == 0:
        return redirect(url_for("admin.list_products"))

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


@admin_bp.route("/products/<id_article>/update", methods=["POST"])
@login_required
def update_product_route(id_article):
    label = request.form.get("label")
    descr = request.form.get("descr")
    prix = request.form.get("prix")
    categ_id = request.form.get("categ_id")
    image_file = request.files.get("image")

    if not label or not descr or not prix:
        return redirect(url_for("admin.edit_product_page", id_article=id_article))

    try:
        prix = float(prix)
    except (ValueError, TypeError):
        return redirect(url_for("admin.edit_product_page", id_article=id_article))

    update_article(id_article, label, descr, prix)

    if categ_id:
        add_categ_to_article(id_article, categ_id)
    else:
        rm_categ_article(id_article)

    if image_file and image_file.filename:
        filename = secure_filename(image_file.filename)
        image_path = f"img/products/{filename}"
        upload_path = os.path.join(
            current_app.static_folder, "img", "products", filename
        )
        os.makedirs(os.path.dirname(upload_path), exist_ok=True)
        image_file.save(upload_path)
        add_img_to_article(id_article, image_path)

    return redirect(url_for("admin.list_products"))


@admin_bp.route("/products/add", methods=["GET", "POST"])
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
        return redirect(url_for("admin.add_product_route"))

    try:
        prix = float(prix)
    except (ValueError, TypeError):
        return redirect(url_for("admin.add_product_route"))

    row_id = add_article(label, descr, prix)

    if new_categ_label:
        add_categ(new_categ_label)

    if categ_id:
        add_categ_to_article(str(row_id), categ_id)

    if image_file and image_file.filename:
        filename = secure_filename(image_file.filename)
        image_path = f"img/products/{filename}"
        upload_path = os.path.join(
            current_app.static_folder, "img", "products", filename
        )
        os.makedirs(os.path.dirname(upload_path), exist_ok=True)
        image_file.save(upload_path)

        add_img_to_article(str(row_id), image_path)

    return redirect(url_for("admin.list_products"))


@admin_bp.route("/products/<id_article>/delete", methods=["DELETE", "POST"])
@login_required
def delete_product_route(id_article):
    rm_article(id_article)
    return redirect(url_for("admin.list_products"))


@admin_bp.route("/products/<id_article>/category", methods=["POST"])
@login_required
def set_product_category(id_article):
    data = request.get_json() if request.is_json else request.form
    categ_id = data.get("categ_id")

    if not categ_id:
        return jsonify({"message": "categ_id requis"}), 400

    add_categ_to_article(id_article, categ_id)
    return jsonify({"message": "Catégorie assignée avec succès"}), 200


@admin_bp.route("/products/<id_article>/category/remove", methods=["DELETE", "POST"])
@login_required
def remove_product_category(id_article):
    rm_categ_article(id_article)
    return jsonify({"message": "Catégorie supprimée du produit avec succès"}), 200


@admin_bp.route("/products/<id_article>/image", methods=["POST"])
@login_required
def set_product_image(id_article):
    data = request.get_json() if request.is_json else request.form
    image_path = data.get("image_path")

    if not image_path:
        return jsonify({"message": "image_path requis"}), 400

    add_img_to_article(id_article, image_path)
    return jsonify({"message": "Image assignée avec succès"}), 200


@admin_bp.route("/products/<id_article>/image/remove", methods=["DELETE", "POST"])
@login_required
def remove_product_image(id_article):
    rm_img_article(id_article)
    return jsonify({"message": "Image supprimée du produit avec succès"}), 200


@admin_bp.route("/categories", methods=["GET"])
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


@admin_bp.route("/categories/<id_categ>/edit", methods=["GET"])
@login_required
def edit_category_page(id_categ):
    category = get_categ(id_categ)

    if not category or len(category) == 0:
        return redirect(url_for("admin.list_categories"))

    categ_data = category[0]

    category_info = {
        "id": categ_data[0],
        "label": categ_data[1],
    }

    return render_template("admin/edit_category.html", category=category_info)


@admin_bp.route("/categories/<id_categ>/update", methods=["POST"])
@login_required
def update_category_route(id_categ):
    label = request.form.get("label")

    if not label:
        return redirect(url_for("admin.edit_category_page", id_categ=id_categ))

    update_categ(id_categ, label)

    return redirect(url_for("admin.list_categories"))


@admin_bp.route("/categories/add", methods=["GET", "POST"])
@login_required
def add_category_route():
    if request.method == "GET":
        return render_template("admin/add_category.html")

    label = request.form.get("label")

    if not label:
        return redirect(url_for("admin.add_category_route"))

    add_categ(label)

    return redirect(url_for("admin.list_categories"))


@admin_bp.route("/categories/<id_categ>/delete", methods=["DELETE", "POST"])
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
    return redirect(url_for("admin.list_categories"))
