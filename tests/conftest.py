"""
Configuration pour les tests.
"""
import os
import sys
import sqlite3
import tempfile
import pytest

# Ajout du dossier parent
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


@pytest.fixture
def app():
    from app import create_app
    
    application = create_app()
    application.config['TESTING'] = True
    
    return application


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def base_de_donnees():

    # Créer un fichier temporaire
    fichier = tempfile.mkstemp(suffix='.db')
    chemin = fichier[1]
    os.close(fichier[0])
    
    connexion = sqlite3.connect(chemin)
    curseur = connexion.cursor()
    
    # Créer les tables
    curseur.execute("""
        CREATE TABLE utilisateurs(
            rowid INTEGER PRIMARY KEY,
            identifiant TEXT NOT NULL UNIQUE, 
            mdp TEXT NOT NULL,
            administrateur INTEGER 
        )
    """)
    
    curseur.execute("""
        CREATE TABLE categories(
            rowid INTEGER PRIMARY KEY,
            label TEXT NOT NULL
        )
    """)
    
    curseur.execute("""
        CREATE TABLE produits(
            rowid INTEGER PRIMARY KEY,
            label TEXT NOT NULL,
            descr TEXT NOT NULL,
            prix FLOAT,
            fk_cate INTEGER,
            img_path TEXT
        )
    """)
    
    curseur.execute("""
        CREATE TABLE commandes(
            rowid INTEGER PRIMARY KEY,
            fk_utilisateur INTEGER,
            statut INTEGER NOT NULL
        )
    """)
    
    curseur.execute("""
        CREATE TABLE commandes_det(
            rowid INTEGER PRIMARY KEY,
            fk_commande INTEGER,
            fk_produit INTEGER,
            qte INTEGER
        )
    """)
    
    # Ajouter des données de test
    
    curseur.execute("INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('admin', 'admin123', 1)")
    curseur.execute("INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('client1', 'pass1', 0)")
    curseur.execute("INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('client2', 'pass2', 0)")
    
    curseur.execute("INSERT INTO categories (label) VALUES ('Fruits')")
    curseur.execute("INSERT INTO categories (label) VALUES ('Légumes')")
    curseur.execute("INSERT INTO categories (label) VALUES ('Viandes')")
    
    curseur.execute("INSERT INTO produits (label, descr, prix, fk_cate, img_path) VALUES ('Pomme', 'Pomme fraîche', 2.50, 1, 'img/pomme.png')")
    curseur.execute("INSERT INTO produits (label, descr, prix, fk_cate, img_path) VALUES ('Banane', 'Banane mûre', 1.80, 1, 'img/banane.png')")
    curseur.execute("INSERT INTO produits (label, descr, prix, fk_cate, img_path) VALUES ('Carotte', 'Carotte bio', 1.50, 2, 'img/carotte.png')")
    curseur.execute("INSERT INTO produits (label, descr, prix, fk_cate, img_path) VALUES ('Poulet', 'Poulet fermier', 12.00, 3, 'img/poulet.png')")
    
    curseur.execute("INSERT INTO commandes (fk_utilisateur, statut) VALUES (2, 0)") 
    curseur.execute("INSERT INTO commandes (fk_utilisateur, statut) VALUES (2, 1)") 
    curseur.execute("INSERT INTO commandes (fk_utilisateur, statut) VALUES (3, 1)") 
    
    curseur.execute("INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (1, 1, 2)")  
    curseur.execute("INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (1, 3, 1)")  
    curseur.execute("INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (2, 2, 3)")  
    curseur.execute("INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (3, 4, 1)")  
    
    connexion.commit()
    connexion.close()
    
    # Retourner le chemin de la base
    yield chemin
    
    # Supprimer le fichier après les tests
    os.unlink(chemin)
