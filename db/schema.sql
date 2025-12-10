-- Uncomment to clean the database
-- DROP TABLE utilisateurs;
-- DROP TABLE categories;
-- DROP TABLE produits;
-- DROP TABLE commandes;
-- DROP TABLE commandes_det;

CREATE TABLE utilisateurs(
    rowid INTEGER PRIMARY KEY,
    identifiant TEXT NOT NULL UNIQUE, 
    mdp TEXT NOT NULL,
    administrateur INTEGER 
);
CREATE TABLE categories(
    rowid INTEGER PRIMARY KEY,
    label TEXT NOT NULL
);
CREATE TABLE produits(
    rowid INTEGER PRIMARY KEY,
    label TEXT NOT NULL,
    descr TEXT NOT NULL,
    prix FLOAT,
    fk_cate INTEGER,
    img_path TEXT,
    FOREIGN KEY(fk_cate) REFERENCES categories(rowid)
);
CREATE TABLE commandes(
    rowid INTEGER PRIMARY KEY,
    fk_utilisateur INTEGER,
    statut INTEGER NOT NULL,
    FOREIGN KEY(fk_utilisateur) REFERENCES utilisateurs(rowid)
);
CREATE TABLE commandes_det(
    rowid INTEGER PRIMARY KEY,
    fk_commande INTEGER,
    fk_produit INTEGER,
    qte INTEGER,
    FOREIGN KEY(fk_commande) REFERENCES commandes(rowid),
    FOREIGN KEY(fk_produit) REFERENCES produits(rowid)
);