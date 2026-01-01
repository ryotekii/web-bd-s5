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
    c.execute("SELECT c.rowid FROM commandes AS c WHERE c.fk_utilisateur = ? AND c.statut = 0;", (id_utilisateur,))
    r = c.fetchall()
    if len(r) == 0: # Pas de commande en cours, on rajoute la ligne dans la table commandes
        c.execute("INSERT INTO commandes (fk_utilisateur, statut) VALUES (?, 0);", (id_utilisateur,))
        get_db().commit()
    id_comm = r[0][0] # On récupère l'id de la commande en cours
    c.execute("SELECT cd.qte FROM commandes_det as cd WHERE cd.fk_commande = ? AND cd.fk_article = ?;", (id_comm, id_article))
    r = c.fetchall()
    if len(r) > 0: # On gère le cas où la ligne du produit existe déjà et on ajoute la quantité donnée
        q = qte + r[0][0]
        c.execute("UPDATE commandes_det SET qte = ? WHERE fk_commande = ? AND fk_article = ?;", (q, id_comm, id_article))
    else: # On ajoute la ligne du produit dans les détails de la commande existante ou fraîchement créée
        c.execute("INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (?, ?, ?);", (id_comm, id_article, qte))
    get_db().commit()

# Fonction pour retirer un article du panier
def retrait_panier(id_commande: str, id_article: str, qte: int):
    c = get_db().cursor()
    c.execute("SELECT cd.qte FROM commandes_det AS cd WHERE cd.fk_commande = ? AND cd.fk_article = ?;", (id_commande, id_article))
    r = c.fetchall()
    if int(r[0][0]) >= qte: # La quantité à supprimer est égale à la quantité dans la commande, on supprime la ligne
        c.execute("DELETE FROM commandes_det WHERE fk_produit = ? AND fk_commande = ?;", (id_commande, id_article))
    else: # Les quantités sont différentes, on met à jour la quantité
        q = int(r[0][0]) - qte
        c.execute("UPDATE commandes_det SET qte = ? WHERE fk_commande = ? AND fk_article = ?;", (q, id_commande, id_article))
    get_db().commit()

# Fonction pour valider une commande
def valider_panier(id_commande: str):
    c = get_db().cursor()
    c.execute("UPDATE commandes SET statut = 1 WHERE rowid = ?", (id_commande,))
    get_db().commit()

## Fonctions spécifiques administrateurs

# Fonction pour savoir si l'utilisateur est administrateur
def is_admin(id_user: str):
    c = get_db().cursor()
    c.execute("SELECT u.administrateur FROM utilisateurs AS u WHERE u.rowid = ?;", (id_user,))
    r = c.fetchall()
    return r[0][0] == 1

# Fonction pour changer le rôle de l'utilisateur, s'il est administrateur, on lui retire le statut d'admin, sinon on lui attribue le statut d'admin
def change_admin_statut(id_user: str):
    c = get_db().cursor()
    c.execute("SELECT u.administrateur FROM utilisateurs AS u WHERE u.rowid = ?;", (id_user,))
    r = c.fetchall()
    if len(r) != 0:
        c.execute("UPDATE utilisateurs SET administrateur = ? WHERE rowid = ?;", (int(r[0])* -1 + 1, id_user))
        get_db().commit()
    else:
        return ValueError("L'id donné n'existe pas")

# Ajout d'un utilisateur dans la base de données
# Renvoie les informations de l'utilisateur créé au format [ id user, login, mdp, statut admin ]
def add_user(identifiant: str, mdp: str, admin: int):
    c = get_db().cursor()
    c.execute("INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES (?, ?, ?);", (identifiant, mdp, admin))
    get_db().commit()
    
    c.execute("SELECT u.rowid, u.identifiant, u.mdp, u.administrateur FROM utilisateurs AS u WHERE u.identifiant = ?;", (identifiant,))
    r = c.fetchall()
    return r[0]

# Suppression d'un article de la base de données
def rm_user(id_user: str):
    c = get_db().cursor()
    c.execute("DELETE FROM utilisateurs WHERE rowid = ?;", (id_user,))
    get_db().commit()

# Ajout d'un article dans la base de données
# Renvoie les informations du produit ajouté au format [ id produit, libellé, description, prix ]
def add_article(label: str, descr: str, prix: float):
    c = get_db().cursor()
    c.execute("INSERT INTO produits (label, descr, prix) VALUES (?, ?, ?);", (label, descr, prix))
    get_db().commit()
    c.execute("SELECT p.rowid, p.label, p.descr, p.prix FROM produits AS p WHERE p.rowid = (SELECT MAX(pb.rowid) FROM produits AS pb);")
    r = c.fetchall()
    return r[0]

# Fonction pour mettre à jour un produit
# Renvoie le produit modifié au format[ id produit, libellé, description, prix, id categorie, chemin image ]
def update_article(id_article: str = "", new_label: str = "", new_descr: str = "", new_price: float = -1.0):
    c = get_db().cursor()
    if new_label != "":
        c.execute("UPDATE produits SET label = ? WHERE rowid = ?;", (new_label, id_article))
    if new_descr != "":
        c.execute("UPDATE produits SET descr = ? WHERE rowid = ?;", (new_descr, id_article))
    if new_price != -1.0:
        c.execute("UPDATE produits SET prix = ? WHERE rowid = ?;", (new_price, id_article))
    get_db().commit()

    return c.lastrowid


# Suppression d'un article de la base de données
def rm_article(id_article: str):
    c = get_db().cursor()
    c.execute("DELETE FROM produits WHERE rowid = ?;", (id_article,))
    get_db().commit()

# Ajout d'une catégorie à un produit
# Renvoie le produit avec sa nouvelle catégorie au format [ id produit, libellé, description, prix, id catégorie ]
def add_categ_to_article(id_article: str, id_categ: str):
    c = get_db().cursor()
    c.execute("UPDATE produits SET fk_cate = ? WHERE rowid = ?;", (id_categ, id_article))
    get_db().commit()

    return c.lastrowid

# Suppression d'un article de la base de données
def rm_categ_article(id_article: str):
    c = get_db().cursor()
    c.execute("UPDATE produits SET fk_cate = null WHERE rowid = ?;", (id_article,))
    get_db().commit()

# Ajout d'une image à un produit
# Renvoie le produit avec sa nouvelle image au format [ id produit, libellé, description, prix, chemin relatif ]
def add_img_to_article(id_article: str, path: str):
    c = get_db().cursor()
    c.execute("UPDATE produits SET img_path = ? WHERE rowid = ?;", (path, id_article))
    get_db().commit()
    
    return c.lastrowid

# Suppression d'un article de la base de données
def rm_img_article(id_article: str):
    c = get_db().cursor()
    c.execute("UPDATE produits SET img_path = null WHERE rowid = ?;", (id_article,))
    get_db().commit()

# Ajout d'une catégorie dans la base de données
# Renvoie la catégorie créée au format [ id categorie, libellé ]
def add_categ(label: str):
    c = get_db().cursor()
    c.execute("INSERT INTO categories (label) VALUES (?);", (label,))
    get_db().commit()

    return c.lastrowid

# Suppression d'une catégorie de la base de données
def rm_categ(id_categ: str):
    c = get_db().cursor()
    c.execute("DELETE FROM categories WHERE rowid = ?;", (id_categ,))
    get_db().commit()

# Mise à jour d'une catégorie
# Renvoie la catégorie mise à jour
def update_categ(id_categ: str, label_categ: str):
    c = get_db().cursor()
    c.execute("UPDATE categories SET label = ? WHERE rowid = ?", (label_categ, id_categ))
    get_db().commit()

    return c.lastrowid

# Getter de tous les produits appartenant à une catégorie
# Renvoie la catégorie au format [ id, label ]
def get_categ(id_categ: str):
    c = get_db().cursor()
    c.execute("SELECT rowid, label FROM categories AS c WHERE c.rowid = ?", (id_categ,))
    return c.fetchall()

## Fonctions pour l'affichage

# Fonction pour récupérer les produits avec ou sans tag, id_categ peut-être vide ("") pour sélectionner l'ensemble des produits sans filtre
# Renvoie les produits sous forme de tableau avec les données au format [ id, label, description, prix, id catégorie, chemin image ]
def all_products(array_id_categ: list[str] = []):
    c = get_db().cursor()
    sql = "SELECT p.rowid, p.label, p.descr, p.prix, p.fk_cate, p.img_path FROM produits AS p"
    if array_id_categ != []:
        sql += " WHERE p.fk_cate IN ("
        for i in range(len(array_id_categ)):
            if i != 0:
                sql+= ", "
            sql+= array_id_categ[i]
        sql+= ")"
    sql += ";"
    c.execute(sql)
    return c.fetchall()

# Fonction pour récupérer un produit ciblé
# Renvoie le produit concerné dans un tableau avec les données au format [ id, label, description, prix, id catégorie, chemin image ]
def get_product(id_article: str):
    c = get_db().cursor()
    c.execute("SELECT p.rowid, p.label, p.descr, p.prix, p.fk_cate, p.img_path FROM produits AS p WHERE p.rowid = ?;", (id_article,))
    return c.fetchall()

# Fonction pour récupérer tous les produits correspondants à une recherche sur le libellé, possible d'avoir des catégories sélectionnées
# Renvoie les produits concernés dans un tableau au format [ id, label, description, prix, id catégorie, chemin image ]
def recherche_produits(saisie: str, array_id_categ: list[str] = []):
    c = get_db().cursor()
    sql = "SELECT p.rowid, p.label, p.descr, p.prix, p.fk_cate, p.img_path FROM produits AS p WHERE"
    if array_id_categ != []:
        sql += " p.fk_cate IN ("
        for i in range(len(array_id_categ)):
            if i != 0:
                sql+= ", "
            sql+= array_id_categ[i]
        sql+= ") AND"

    sql += " p.label LIKE %" + saisie + "%;"
    c.execute(sql)
    return c.fetchall()

# Fonction pour récupérer la liste des catégories
# Renvoie la liste des catégories au format [id catégorie, label]
def all_categs():
    c = get_db().cursor()
    c.execute("SELECT c.rowid, c.label FROM categories AS c;")
    return c.fetchall()

# Fonction pour récupérer toutes les commandes
# Renvoie la liste des commandes au format [ id commande, id utilisateur, statut de la commande ]
def all_commandes(id_user: str = ""):
    c = get_db().cursor()
    sql = "SELECT c.rowid, c.fk_utilisateur, c.statut FROM commandes AS c"
    if id_user != "":
        sql += " WHERE c.fk_utilisateur = " + id_user
    sql += ";"
    c.execute(sql)
    return c.fetchall()

# Fonction pour récupérer les détails d'une commande donnée
# Renvoie les lignes d'une commande au format [ id ligne, id commande, id produit, quantité ]
def get_commande_det(id_comm: str):
    if id_comm != "":
        c = get_db().cursor()
        c.execute("SELECT cd.rowid, cd.fk_commande, cd.fk_produit, cd.qte FROM commandes_det AS cd WHERE cd.fk_commande = ?;", (id_comm,))
        return c.fetchall()

# Fonction pour récupérer tous les utilisateurs ou les utilisateurs précisés
# Renvoie la liste d'utilisateurs au format [ id user, identifiant, mdp, statut admin ]
def all_users(array_users: list[str] = []):
    c = get_db().cursor()
    sql = "SELECT u.rowid, u.identifiant, u.mdp, u.administrateur FROM utilisateurs AS u"
    if array_users != []:
        sql += " WHERE u.rowid IN ("
        for i in range(len(array_users)):
            for i in range(len(array_users)):
                if i != 0:
                    sql+= ", "
            sql+= array_users[i]
        sql+= ")"
    c.execute(sql)
    return c.fetchall()

# Fonction pour récupérer un utilisateur à partir de son identifiant
# Renvoie un tableau avec les données de l'utilisateur au format [ id user, identifiant, mdp, statut admin ]
def get_user(login: str):
    c = get_db().cursor()
    c.execute("SELECT u.rowid, u.identifiant, u.mdp, u.administrateur FROM utilisateurs AS u WHERE u.identifiant = ?;", (login,))
    return c.fetchall()

# Fonction pour récupérer les données concernant le panier d'un utilisateur
# Renvoie les données de la commande concernée au format [ id commande, id user, statut commande ]
def get_panier(id_user: str):
    c = get_db().cursor()
    c.execute("SELECT c.rowid, c.fk_utilisateur, c.statut FROM commandes AS c WHERE c.fk_utilisateur = ? AND c.statut = 0;", (id_user,))
    return c.fetchall()