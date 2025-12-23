from flask import Flask, render_template, url_for

app = Flask(__name__)

@app.route('/')
def home():
    produits = [
        {"lien_image": url_for('static', filename='img/compte.png'), "prix": "20"},
        {"lien_image": url_for('static', filename='img/panier.png'), "prix": "50"},
        {"lien_image": url_for('static', filename='img/filtres.png'), "prix": "50"},
        {"lien_image": url_for('static', filename='img/loupe.png'), "prix": "50"},
        {"lien_image": url_for('static', filename='img/compte.png'), "prix": "20"},
        {"lien_image": url_for('static', filename='img/panier.png'), "prix": "50"},
        {"lien_image": url_for('static', filename='img/filtres.png'), "prix": "50"},
        {"lien_image": url_for('static', filename='img/loupe.png'), "prix": "50"},
        {"lien_image": url_for('static', filename='img/panier.png'), "prix": "50"}
    ]
    return render_template('pages/home.html', produits=produits)


if __name__ == '__main__':
    app.run(debug=True)