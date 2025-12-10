from flask import Flask, render_template, request, redirect, url_for, session
from ..db import *

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html", categories=all_categs())

@app.route("/catalog")
def catalog():
    cat_filter = request.args.getlist("categ")
    products = all_products(cat_filter)
    return render_template("catalog.html", products=products, categories=all_categs())

@app.route("/product/<int:id>")
def product(id):
    p = get_product(str(id))
    if not p:
        return "Produit introuvable", 404
    return render_template("product.html", product=p[0])

@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    if request.method == "POST":
        session.pop("cart", None)
        return render_template("checkout.html", done=True)
    return render_template("checkout.html", done=False)

@app.route("/add_to_cart/<int:id>", methods=["POST"])
def add_to_cart_route(id):
    qty = int(request.form.get("qty", 1))
    user_id = session.get("user_id", "0")
    ajout_panier(user_id, str(id), qty)
    return redirect(url_for("cart"))

@app.route("/remove_from_cart/<int:id>", methods=["POST"])
def remove_from_cart_route(id):
    qty = int(request.form.get("qty", 1))
    user_id = session.get("user_id", "0")
    commandes = all_commandes(user_id)
    if commandes:
        id_comm = commandes[0][0]
        retrait_panier(str(id_comm), str(id), qty)
    return redirect(url_for("cart"))

@app.route("/cart")
def cart():
    user_id = session.get("user_id", "0")
    commandes = all_commandes(user_id)
    items = []
    total = 0
    if commandes:
        id_comm = commandes[0][0]
        details = get_commande_det(str(id_comm))
        for d in details:
            prod = get_product(str(d[2]))[0]
            price = prod[3] * d[3]
            items.append({"product": prod, "qty": d[3], "price": price})
            total += price
    return render_template("cart.html", items=items, total=total)
