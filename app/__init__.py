from flask import Flask, render_template, url_for

app = Flask(__name__)

@app.route('/')
def home():
    produits = [
        {"lien_image": url_for('static', filename='img/compte.png'), "prix": "20", "label": "Objet 1", "categorie": "categorie item", "description": "Ce super objet décorera parfaitement votre salon", "route_article": url_for('article',id=1)}
    ]
    return render_template('pages/home.html', produits=produits)

@app.route('/panier')
def panier():
    produits = [
        {"lien_image": url_for('static', filename='img/compte.png'), "prix": "20", "label": "Objet 1", "categorie": "categorie item", "description": "Ce super objet décorera parfaitement votre salon", "route_article": url_for('article',id=1)}
    ]
    return render_template('pages/panier.html', produits=produits)

@app.route("/article/<int:id>")
def article(id):
    # Attacher la fonction qui renvoie un produit à partir de son id dans la BDD.
    produit = {"lien_image": url_for('static', filename='img/compte.png'), "prix": "20", "label": "Objet 1", "categorie": "categorie item", "description": "Ce super objet décorera parfaitement votre salon. Blablablabla ceci est une description plus longue..."}
    return render_template('pages/article.html', produit=produit)


if __name__ == '__main__':
    app.run(debug=True)