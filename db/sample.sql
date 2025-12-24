-- Ajout d'utilisateurs (20 utilisateurs)
INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('admin', 'admin123', 1);
INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('arthur', 'test', 1);
INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('client1', 'pass1', 0);
INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('client2', 'pass2', 0);
INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('marie', 'marie123', 0);
INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('pierre', 'pierre123', 0);
INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('sophie', 'sophie123', 0);
INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('lucas', 'lucas123', 0);
INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('emma', 'emma123', 0);
INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('thomas', 'thomas123', 0);
INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('lea', 'lea123', 0);
INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('hugo', 'hugo123', 0);
INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('chloe', 'chloe123', 0);
INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('nathan', 'nathan123', 0);
INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('julie', 'julie123', 0);
INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('maxime', 'maxime123', 0);
INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('camille', 'camille123', 0);
INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('antoine', 'antoine123', 0);
INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('sarah', 'sarah123', 0);
INSERT INTO utilisateurs (identifiant, mdp, administrateur) VALUES ('romain', 'romain123', 0);

-- Ajout de catégories (8 catégories)
INSERT INTO categories (label) VALUES ('Fruits');
INSERT INTO categories (label) VALUES ('Légumes');
INSERT INTO categories (label) VALUES ('Viandes');
INSERT INTO categories (label) VALUES ('Poissons');
INSERT INTO categories (label) VALUES ('Produits laitiers');
INSERT INTO categories (label) VALUES ('Boulangerie');
INSERT INTO categories (label) VALUES ('Boissons');
INSERT INTO categories (label) VALUES ('Épicerie');

-- Ajout de produits (30 produits)
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Pomme Gala', 'Pomme croquante et sucrée', 2.50, 1);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Banane', 'Banane mûre à point', 1.80, 1);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Orange', 'Orange juteuse', 2.00, 1);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Fraise', 'Barquette de fraises fraîches', 4.50, 1);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Raisin', 'Raisin blanc sans pépins', 3.50, 1);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Carotte', 'Carottes bio', 1.50, 2);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Tomate', 'Tomates grappe', 3.00, 2);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Salade', 'Salade verte croquante', 1.20, 2);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Courgette', 'Courgettes fraîches', 2.00, 2);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Poivron', 'Poivrons multicolores', 3.50, 2);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Poulet', 'Poulet fermier', 12.00, 3);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Boeuf haché', 'Viande hachée 100% boeuf', 9.50, 3);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Côte de porc', 'Côtes de porc marinées', 8.00, 3);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Saucisse', 'Saucisses de Toulouse', 6.50, 3);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Jambon', 'Jambon blanc tranché', 4.00, 3);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Saumon', 'Pavé de saumon frais', 15.00, 4);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Cabillaud', 'Filet de cabillaud', 12.00, 4);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Crevettes', 'Crevettes décortiquées', 10.00, 4);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Lait', 'Lait demi-écrémé 1L', 1.20, 5);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Beurre', 'Beurre doux 250g', 2.50, 5);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Fromage', 'Comté AOP 6 mois', 18.00, 5);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Yaourt', 'Pack de yaourts nature', 3.00, 5);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Baguette', 'Baguette tradition', 1.20, 6);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Croissant', 'Croissant au beurre', 1.50, 6);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Pain de mie', 'Pain de mie complet', 2.50, 6);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Eau minérale', 'Pack 6x1.5L', 3.00, 7);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Jus d''orange', 'Jus 100% pur jus 1L', 2.50, 7);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Café', 'Café moulu 250g', 5.00, 8);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Pâtes', 'Spaghetti 500g', 1.50, 8);
INSERT INTO produits (label, descr, prix, fk_cate) VALUES ('Riz', 'Riz basmati 1kg', 3.00, 8);

-- Ajout de commandes (35 commandes : 25 finalisées, 10 paniers abandonnés)
-- Commandes finalisées (statut = 1)
INSERT INTO commandes (fk_utilisateur, statut) VALUES (3, 1);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (4, 1);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (5, 1);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (6, 1);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (7, 1);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (8, 1);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (9, 1);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (10, 1);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (11, 1);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (12, 1);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (3, 1);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (5, 1);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (7, 1);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (9, 1);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (11, 1);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (13, 1);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (14, 1);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (15, 1);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (16, 1);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (17, 1);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (18, 1);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (19, 1);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (20, 1);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (3, 1);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (6, 1);
-- Paniers abandonnés (statut = 0)
INSERT INTO commandes (fk_utilisateur, statut) VALUES (4, 0);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (8, 0);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (10, 0);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (12, 0);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (14, 0);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (16, 0);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (18, 0);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (20, 0);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (5, 0);
INSERT INTO commandes (fk_utilisateur, statut) VALUES (7, 0);

-- Ajout des lignes de commandes (détails des 25 commandes finalisées)
-- Commande 1
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (1, 1, 3);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (1, 6, 2);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (1, 19, 1);
-- Commande 2
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (2, 11, 1);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (2, 7, 2);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (2, 23, 4);
-- Commande 3
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (3, 16, 2);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (3, 21, 1);
-- Commande 4
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (4, 1, 5);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (4, 2, 3);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (4, 3, 2);
-- Commande 5
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (5, 23, 6);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (5, 24, 4);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (5, 19, 2);
-- Commande 6
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (6, 11, 2);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (6, 12, 1);
-- Commande 7
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (7, 1, 4);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (7, 26, 1);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (7, 27, 2);
-- Commande 8
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (8, 28, 1);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (8, 29, 2);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (8, 30, 1);
-- Commande 9
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (9, 1, 2);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (9, 2, 2);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (9, 4, 1);
-- Commande 10
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (10, 16, 1);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (10, 17, 1);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (10, 18, 1);
-- Commande 11
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (11, 23, 5);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (11, 19, 3);
-- Commande 12
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (12, 1, 3);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (12, 6, 2);
-- Commande 13
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (13, 11, 1);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (13, 13, 2);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (13, 14, 2);
-- Commande 14
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (14, 21, 1);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (14, 22, 2);
-- Commande 15
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (15, 1, 2);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (15, 7, 3);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (15, 8, 1);
-- Commande 16
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (16, 23, 3);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (16, 25, 1);
-- Commande 17
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (17, 1, 4);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (17, 2, 3);
-- Commande 18
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (18, 11, 1);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (18, 16, 1);
-- Commande 19
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (19, 19, 4);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (19, 20, 1);
-- Commande 20
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (20, 1, 2);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (20, 23, 2);
-- Commande 21
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (21, 5, 1);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (21, 9, 2);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (21, 10, 1);
-- Commande 22
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (22, 1, 3);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (22, 27, 1);
-- Commande 23
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (23, 11, 2);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (23, 15, 3);
-- Commande 24
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (24, 23, 4);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (24, 24, 2);
-- Commande 25
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (25, 1, 5);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (25, 2, 4);
INSERT INTO commandes_det (fk_commande, fk_produit, qte) VALUES (25, 3, 3);