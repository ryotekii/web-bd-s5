from flask import g, Flask

import sqlite3

DATABASE = 'db/database.db'

app = Flask(__name__)


## Fonctions de bases pour connexion et déconnexion à la base de données
# Fonction de connexion à la base de données
def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
    return db

# Fermeture propre de la base de données
@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

## Fonctions spécifiques pour les interactions entre le client et le panier
# Fonction pour ajouter un article à la commande en cours, si pas de commande en cours, on crée la commande et l'article est ajouté
def ajout_panier(id_utilisateur: str, id_article: str, qte: int):
    c = get_db().cursor()
    c.execute("SELECT c.rowid FROM commandes AS c WHERE c.fk_utilisateur = ", id_utilisateur, " AND c.statut = 0;")
    r = c.fetchall()
    if len(r) == 0: # Pas de commande en cours, on rajoute la ligne dans la table commandes
        c.execute("INSERT INTO commandes (fk_utilisateur, statut) VALUES (", id_utilisateur, ", 0);")
        r = c.fetchall()
    id_comm = r[0] # On récupère l'id de la commande en cours
    c.execute("SELECT cd.qte FROM commandes_det as cd WHERE cd.fk_commande = ", id_comm, " AND cd.fk_article = ", id_article, ";")
    r = c.fetchall()
    if len(r) > 0: # On gère le cas où la ligne du produit existe déjà et on ajoute la quantité donnée
        q = qte + r[0]
        c.execute("UPDATE commandes_det as cd SET cd.qte = ", q, " WHERE cd.fk_commande = ", id_comm, " AND cd.fk_article = ", id_article, ";")
    else: # On ajoute la ligne du produit dans les détails de la commande existante ou fraîchement créée
        c.execute("INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (", id_comm, ", ", id_article, ", ", qte, ");")


# Fonction pour retirer un article du panier
def retrait_panier(id_commande: str, id_article: str, qte: int):
    c = get_db().cursor()
    c.execute("SELECT cd.qte FROM commandes_det as cd WHERE cd.fk_commande = ", id_commande, " AND cd.fk_article = ", id_article, ";")
    r = c.fetchall()
    if int(r[0]) >= qte: # La quantité à supprimer est égale à la quantité dans la commande, on supprime la ligne
        c.execute("DELETE FROM commandes_det AS cd WHERE cd.fk_produit = ", id_article, " AND cd.fk_commande = ", id_commande)
    else: # Les quantités sont différentes, on met à jour la quantité
        q = int(r[0]) - qte
        c.execute("UPDATE commandes_det as cd SET cd.qte = ", q, " WHERE cd.fk_commande = ", id_commande, " AND cd.fk_article = ", id_article, ";")

retrait_panier("1", "1", 1)