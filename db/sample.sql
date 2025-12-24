-- Ajout d'utilisateurs
INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('client', 'client', 0);
INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('arthur', 'test', 1);

-- Ajout de catégories
INSERT INTO categories (label) VALUES ('fruits');

-- Ajout de produits
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Pomme', 'Tombé de larbre', 3.0, 1);
INSERT INTO produits (label, descr, prix, img_path) VALUES ('Panier', 'Pour mettre des choses', 50.0, 'img/panier.png');
INSERT INTO produits (label, descr, prix, img_path) VALUES ('Compte', 'Pour consulter son compte', 20.0, 'img/compte.png');
INSERT INTO produits (label, descr, prix, img_path) VALUES ('Filtres', 'Pour filtrer les produits', 20.0, 'img/filtres.png');
INSERT INTO produits (label, descr, prix, img_path) VALUES ('Loupe', 'Pour faire une recherche', 20.0, 'img/loupe.png');

-- Ajout de commandes
INSERT INTO commandes (fk_utilisateur, statut) VALUES (1, 0);

-- Ajout des lignes de commandes
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (1, 1, 3);