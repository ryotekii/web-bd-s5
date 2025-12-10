import db

# Jeux de tests prévus pour fonctionner avec le contenu de sample.sql

def test_ajout_panier():
    # Données pour les tests
    id_user = 1
    id_prod = 1
    id_comm = 1
    qte = 2
    sql = "SELECT cd.rowid, cd.fk_commande, cd.fk_produit, cd.qte FROM commandes_det AS cd LEFT JOIN WHERE cd.fk_commande = " + id_comm + " AND c.statut = 0;"
    c = db.get_db().cursor()

    c.execute(sql)
    nb_prod = len(c.fetchall())

    db.ajout_panier(id_user, id_prod, qte)

    c.execute(sql)
    r = c.fetchall()
    assert nb_prod + 1 == len(r)
    assert r[len(r) - 1][2] == id_prod
    assert r[len(r) - 1][3] == qte

def test_retrait_panier():
    # Données pour les tests
    id_user = 1
    id_prod = 1
    id_comm = 1
    qte = 1
    sql = "SELECT cd.rowid, cd.fk_commande, cd.fk_produit, cd.qte FROM commandes_det AS cd LEFT JOIN WHERE cd.fk_commande = " + id_comm + " AND c.statut = 0;"
    c = db.get_db().cursor()

    c.execute(sql)
    nb_prod = len(c.fetchall())

    db.retrait_panier(id_user, id_prod, qte)

    c.execute(sql)
    r = c.fetchall()
    assert nb_prod - 1 == len(r)
    assert r[len(r) - 1][2] == id_prod
    assert r[len(r) - 1][3] == qte

def test_change_admin_status():
    # Données pour les tests
    id_user = 1
    sql = "SELECT u.rowid, u.identifiant, u.mdp, u.administrateur FROM utilisateurs AS u WHERE u.rowid = ", id_user, ";"
    c = db.get_db().cursor()
    c.execute(sql)
    r = c.fetchall()
    admin = r[0][3]

    db.change_admin_statut(id_user)
    
    c.execute(sql)
    r = c.fetchall()
    assert r[0][3] == admin * (-1) + 1

# def test_get_product():
#     id_user = 1
#     id_prod = 1
#     qte = 5
#     c = db.get_db().cursor()

#     db.ajout_panier(id_user, id_prod, qte)
#     c.execute("SELECT p.rowid, p.label, p.descr, p.prix, p.img_path FROM produits AS p WHERE p.rowid")
#     r = c.fetchall()