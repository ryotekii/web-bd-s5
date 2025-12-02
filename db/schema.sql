CREATE TABLE clients(
    rowid INTEGER PRIMARY KEY,
    identifiant TEXT NOT NULL, 
    mdp TEXT NOT NULL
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
    FOREIGN KEY(fk_cate) REFERENCES categories(rowid)
);
CREATE TABLE commandes(
    rowid INTEGER PRIMARY KEY,
    fk_client INTEGER,
    statut INTEGER NOT NULL,
    FOREIGN KEY(fk_client) REFERENCES clients(rowid)
);
CREATE TABLE commandes_det(
    rowid INTEGER PRIMARY KEY,
    fk_commande INTEGER,
    fk_produit INTEGER,
    qte INTEGER,
    FOREIGN KEY(fk_commande) REFERENCES commandes(rowid),
    FOREIGN KEY(fk_produit) REFERENCES produits(rowid)
);

INSERT INTO clients (identifiant, mdp) VALUES ('client', 'client');
INSERT INTO clients (identifiant, mdp) VALUES ('arthur', 'test');
INSERT INTO categories (label) VALUES ('fruits');
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('pomme', 'Tombé de larbre', 3.0, 1);
INSERT INTO commandes (fk_client, statut) VALUES (1, 0);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (1, 1, 3);