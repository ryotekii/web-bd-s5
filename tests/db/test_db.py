"""
Tests des fonctions app/db.py

Ces tests utilisent une base de données temporaire.
"""
import sqlite3


# ========================================
# TESTS UTILISATEURS
# ========================================

def test_ajouter_utilisateur(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute(
        "INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES (?, ?, ?)",
        ('jean', 'motdepasse', 0)
    )
    connexion.commit()
    
    curseur.execute("SELECT * FROM utilisateurs WHERE identifiant = 'jean'")
    resultat = curseur.fetchone()
    connexion.close()
    
    assert resultat is not None
    assert resultat[1] == 'jean'


def test_recuperer_utilisateur(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("SELECT * FROM utilisateurs WHERE identifiant = 'admin'")
    resultat = curseur.fetchone()
    connexion.close()
    
    assert resultat is not None
    assert resultat[3] == 1


def test_utilisateur_inexistant(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("SELECT * FROM utilisateurs WHERE identifiant = 'utilisateur_qui_nexiste_pas'")
    resultat = curseur.fetchone()
    connexion.close()
    
    assert resultat is None


def test_supprimer_utilisateur(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("SELECT COUNT(*) FROM utilisateurs")
    nombre_avant = curseur.fetchone()[0]
    
    curseur.execute("DELETE FROM utilisateurs WHERE identifiant = 'client2'")
    connexion.commit()
    
    curseur.execute("SELECT COUNT(*) FROM utilisateurs")
    nombre_apres = curseur.fetchone()[0]
    connexion.close()
    
    assert nombre_apres == nombre_avant - 1


def test_modifier_statut_admin(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("UPDATE utilisateurs SET administrateur = 1 WHERE identifiant = 'client1'")
    connexion.commit()
    
    curseur.execute("SELECT administrateur FROM utilisateurs WHERE identifiant = 'client1'")
    resultat = curseur.fetchone()
    connexion.close()
    
    assert resultat[0] == 1


# ==============================================
# TESTS PRODUITS
# ==============================================

def test_ajouter_produit(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute(
        "INSERT INTO produits (label, descr, prix, fk_cate) VALUES (?, ?, ?, ?)",
        ('Tomate', 'Tomate rouge', 3.00, 2)
    )
    connexion.commit()
    
    curseur.execute("SELECT * FROM produits WHERE label = 'Tomate'")
    resultat = curseur.fetchone()
    connexion.close()
    
    assert resultat is not None
    assert resultat[3] == 3.00


def test_recuperer_produit(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("SELECT * FROM produits WHERE rowid = 1")
    resultat = curseur.fetchone()
    connexion.close()
    
    assert resultat is not None
    assert resultat[1] == 'Pomme'


def test_lister_tous_produits(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("SELECT * FROM produits")
    resultats = curseur.fetchall()
    connexion.close()
    
    assert len(resultats) == 4


def test_produits_par_categorie(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("SELECT * FROM produits WHERE fk_cate = 1")
    resultats = curseur.fetchall()
    connexion.close()
    
    assert len(resultats) == 2


def test_modifier_prix_produit(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("UPDATE produits SET prix = 3.50 WHERE rowid = 1")
    connexion.commit()
    
    curseur.execute("SELECT prix FROM produits WHERE rowid = 1")
    resultat = curseur.fetchone()
    connexion.close()
    
    assert resultat[0] == 3.50


def test_supprimer_produit(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("DELETE FROM produits WHERE rowid = 4")
    connexion.commit()
    
    curseur.execute("SELECT * FROM produits WHERE rowid = 4")
    resultat = curseur.fetchone()
    connexion.close()
    
    assert resultat is None


def test_ajouter_image_produit(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("UPDATE produits SET img_path = 'img/nouvelle_image.jpg' WHERE rowid = 1")
    connexion.commit()
    
    curseur.execute("SELECT img_path FROM produits WHERE rowid = 1")
    resultat = curseur.fetchone()
    connexion.close()
    
    assert resultat[0] == 'img/nouvelle_image.jpg'


# ==================================================
# TESTS CATEGORIES
# ==================================================

def test_ajouter_categorie(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("INSERT INTO categories (label) VALUES ('Boissons')")
    connexion.commit()
    
    curseur.execute("SELECT * FROM categories WHERE label = 'Boissons'")
    resultat = curseur.fetchone()
    connexion.close()
    
    assert resultat is not None


def test_lister_categories(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("SELECT * FROM categories")
    resultats = curseur.fetchall()
    connexion.close()
    
    assert len(resultats) == 3


def test_modifier_categorie(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("UPDATE categories SET label = 'Fruits frais' WHERE rowid = 1")
    connexion.commit()
    
    curseur.execute("SELECT label FROM categories WHERE rowid = 1")
    resultat = curseur.fetchone()
    connexion.close()
    
    assert resultat[0] == 'Fruits frais'


def test_supprimer_categorie(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("UPDATE produits SET fk_cate = NULL WHERE fk_cate = 3")
    curseur.execute("DELETE FROM categories WHERE rowid = 3")
    connexion.commit()
    
    curseur.execute("SELECT * FROM categories WHERE rowid = 3")
    resultat = curseur.fetchone()
    connexion.close()
    
    assert resultat is None


# ====================================================
# TESTS PANIER
# ====================================================

def test_recuperer_panier(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("SELECT * FROM commandes WHERE fk_utilisateur = 2 AND statut = 0")
    resultat = curseur.fetchone()
    connexion.close()
    
    assert resultat is not None
    assert resultat[2] == 0


def test_contenu_panier(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("SELECT * FROM commandes_det WHERE fk_commande = 1")
    resultats = curseur.fetchall()
    connexion.close()
    
    assert len(resultats) == 2


def test_ajouter_au_panier(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute(
        "INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (1, 2, 3)"
    )
    connexion.commit()
    
    curseur.execute("SELECT * FROM commandes_det WHERE fk_commande = 1 AND fk_produit = 2")
    resultat = curseur.fetchone()
    connexion.close()
    
    assert resultat is not None
    assert resultat[3] == 3


def test_modifier_quantite_panier(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("UPDATE commandes_det SET qte = qte + 2 WHERE fk_commande = 1 AND fk_produit = 1")
    connexion.commit()
    
    curseur.execute("SELECT qte FROM commandes_det WHERE fk_commande = 1 AND fk_produit = 1")
    resultat = curseur.fetchone()
    connexion.close()
    
    assert resultat[0] == 4


def test_retirer_du_panier(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("DELETE FROM commandes_det WHERE fk_commande = 1 AND fk_produit = 1")
    connexion.commit()
    
    curseur.execute("SELECT * FROM commandes_det WHERE fk_commande = 1 AND fk_produit = 1")
    resultat = curseur.fetchone()
    connexion.close()
    
    assert resultat is None


def test_valider_panier(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("UPDATE commandes SET statut = 1 WHERE rowid = 1")
    connexion.commit()
    
    curseur.execute("SELECT statut FROM commandes WHERE rowid = 1")
    resultat = curseur.fetchone()
    connexion.close()
    
    assert resultat[0] == 1


# ================================================================
# TESTS COMMANDES
# ================================================================

def test_lister_commandes(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("SELECT * FROM commandes")
    resultats = curseur.fetchall()
    connexion.close()
    
    assert len(resultats) == 3


def test_commandes_utilisateur(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("SELECT * FROM commandes WHERE fk_utilisateur = 2")
    resultats = curseur.fetchall()
    connexion.close()
    
    assert len(resultats) == 2


def test_commandes_validees(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("SELECT * FROM commandes WHERE statut = 1")
    resultats = curseur.fetchall()
    connexion.close()
    
    assert len(resultats) == 2


def test_calculer_total_commande(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("""
        SELECT SUM(cd.qte * p.prix) 
        FROM commandes_det cd
        JOIN produits p ON cd.fk_produit = p.rowid
        WHERE cd.fk_commande = 1
    """)
    resultat = curseur.fetchone()
    connexion.close()
    
    assert resultat[0] == 6.50


# ================================================================
# TESTS RECHERCHE
# ================================================================

def test_rechercher_produit(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("SELECT * FROM produits WHERE label LIKE '%Pom%'")
    resultats = curseur.fetchall()
    connexion.close()
    
    assert len(resultats) == 1
    assert 'Pomme' in resultats[0][1]


def test_recherche_sans_resultat(base_de_donnees):
    
    connexion = sqlite3.connect(base_de_donnees)
    curseur = connexion.cursor()
    
    curseur.execute("SELECT * FROM produits WHERE label LIKE '%xyz123%'")
    resultats = curseur.fetchall()
    connexion.close()
    
    assert len(resultats) == 0
