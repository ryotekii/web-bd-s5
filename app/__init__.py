from flask import Flask, render_template, url_for

app = Flask(__name__)

@app.route('/')
def home():
    produits = [
        {"lien_image": url_for('static', filename='img/compte.png'), "prix": "20", "label": "Objet 1", "categorie": "categorie item", "description": "Ce super objet décorera parfaitement votre salon"}
    ]
    return render_template('pages/home.html', produits=produits)

@app.route('/panier')
def panier():
    produits = [
        {"lien_image": url_for('static', filename='img/compte.png'), "prix": "20", "label": "Objet 1", "categorie": "categorie item", "description": "Ce super objet décorera parfaitement votre salon"}
    ]
    return render_template('pages/panier.html', produits=produits)

if __name__ == '__main__':
    app.run(debug=True)