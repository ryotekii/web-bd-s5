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