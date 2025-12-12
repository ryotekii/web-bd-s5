-- Ajout d'utilisateurs
INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('client', 'client', 0);
INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('arthur', 'test', 1);

-- Ajout de catégories
INSERT INTO categories (label) VALUES ('fruits');

-- Ajout de produits
INSERT INTO produits (label, descr, prix, fk_cate, img_path) VALUES ('pomme', 'Tombé de larbre', 3.0, 1, "img/pomme.jpg");

-- Ajout de commandes
INSERT INTO commandes (fk_utilisateur, statut) VALUES (1, 0);

-- Ajout des lignes de commandes
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (1, 1, 3);