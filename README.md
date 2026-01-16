# Projet WebBD - Mini E-commerce

Application web e-commerce développée avec Flask et SQLite. Ce projet permet la gestion d'un catalogue de produits, d'un panier d'achats, d'une authentification utilisateur et d'un espace d'administration.

## Table des matières

- [Fonctionnalités](#-fonctionnalités)
- [Structure du projet](#-structure-du-projet)
- [Installation](#-installation)
- [Utilisation](#-utilisation)
- [Base de données](#-base-de-données)
- [Tests](#-tests)

## Fonctionnalités

### Partie publique
- **Page d'accueil** : Affichage du catalogue avec filtrage par catégorie
- **Fiche produit** : Détails complets d'un article
- **Panier** : Ajout/suppression d'articles, gestion des quantités
- **Checkout** : Validation de commande
- **Connexion** : Authentification utilisateur avec option "Se souvenir de moi"
- **Inscription** : Création de compte client
- **Déconnexion** : Fin de session sécurisée

### Partie administration
- **Comptes admin dédiés**: Page séparée d'authentification du compte admin
- **Dashboard** : Tableau de bord avec statistiques et graphiques
- **Gestion des produits** : CRUD complet (create, read, update, and delete)
- **Gestion des catégories** : Organisation des produits par catégories
- **Gestion des images** : Upload et association d'images aux produits

## Structure du projet 

```
grp1/
├── app/
│   ├── __init__.py          # Application Factory (create_app)
│   ├── config.py            # Configuration de l'application
│   ├── db.py                # Fonctions d'accès à la base de données
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── public.py        # Routes publiques (vue client)
│   │   ├── auth.py          # Routes authentification (login, se souvenir de moi etc)
│   │   └── admin.py         # Routes admin (login, dashboard etc)
│   ├── static/
│   │   ├── css/             # Feuilles de style
│   │   └── img/             # Images (produits, icônes)
│   └── templates/
│       ├── admin/           # Templates administration
│       ├── auth/            # Templates authentification
│       ├── pages/           # Templates pages publiques
│       ├── navbar.html      # Barre de navigation
│       └── template_base.html
├── db/
│   ├── database.db          # Base de données SQLite
│   ├── schema.sql           # Schéma de création des tables
│   ├── sample.sql           # Données de démonstration
│   ├── clean.sql            # Script de nettoyage
│   └── diagramme.png        # Diagramme ER
├── tests/
│   ├── conftest.py          # Configuration des tests
│   ├── db/
│   │   └── test_db.py       # Tests base de données
│   └── routes/              # Tests des routes
├── requirements.txt         # Dépendances Python
├── run.py                   # Lancer l'application
└── README.md               # Documentation (ce fichier)
```

## Installation

### Prérequis
Aucun (à part Python et pip)

### Étapes d'installation

1. **Cloner le projet**
   ```bash
   git clone https://gibson.telecomnancy.univ-lorraine.fr/projets/2526/web-fisa/grp1
   ```

2. **Créer un environnement virtuel**
   ```bash
   python -m venv venv
   source venv/bin/activate 
   ```

3. **Installer les dépendances**
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialiser la base de données**
   ```bash
   cd db
   sqlite3 database.db < schema.sql
   sqlite3 database.db < sample.sql   # Données de démonstration (optionnel)
   cd ..
   ```

## L'application

### Lancer l'application

```bash
python run.py
```

L'application sera accessible à : `http://localhost:5000`

### Comptes existants

| Type | Identifiant | Mot de passe |
|------|-------------|--------------|
| Admin | `admin` | `admin123` |
| Client | `client1` | `pass1` |

### Routes 

| Route | Blueprint | Description |
|-------|-----------|-------------|
| `/` | public | Page d'accueil avec catalogue |
| `/article/<id>` | public | Page d'un produit |
| `/panier` | public | Panier de l'utilisateur |
| `/checkout` | public | Validation de commande |
| `/auth/login` | auth | Se connecter (version client) |
| `/auth/register` | auth | S'inscrire (version client) |
| `/auth/logout` | auth | Se déconnecter |
| `/admin/login` | admin | Se connecter (admin) |
| `/admin/dashboard` | admin | Tableau de bord admin |
| `/admin/dashboard/graphs` | admin | Statistiques admin |
| `/admin/products` | admin | Gestion des produits |
| `/admin/categories` | admin | Gestion des catégories |


## Base de données

### Schéma

```
┌──────────────────┐        ┌──────────────────┐
│   utilisateurs   │        │    categories    │
├──────────────────┤        ├──────────────────┤
│ rowid (CP)       │        │ rowid (C)       │
│ identifiant      │        │ label            │
│ mdp              │        └────────┬─────────┘
│ administrateur   │                 │
└────────┬─────────┘                 │
         │                           │
         │        ┌──────────────────┴─────────┐
         │        │         produits           │
         │        ├────────────────────────────┤
         │        │ rowid (CP)                 │
         │        │ label                      │
         │        │ descr                      │
         │        │ prix                       │
         │        │ fk_cate (CE → categories)  │
         │        │ img_path                   │
         │        └────────────┬───────────────┘
         │                     │
┌────────┴─────────┐           │
│    commandes     │           │
├──────────────────┤           │
│ rowid (CP)       │           │
│ fk_utilisateur   │           │
│ statut           │           │
└────────┬─────────┘           │
         │                     │
         │     ┌───────────────┴───────────────┐
         │     │       commandes_det           │
         │     ├───────────────────────────────┤
         │     │ rowid (CP)                    │
         └─────┤ fk_commande (CE → commandes)  │
               │ fk_produit (CE → produits)    │
               │ qte                           │
               └───────────────────────────────┘
```
- __CE :__ Clé étrangère
- __CP :__ Clé primaire

### Statuts de commande
- `0` : Commande en cours (panier actif)
- `1` : Commande validée

## Tests 

### Lancer les tests

```bash
# Tous les tests
pytest tests/ -v

# Tests de la base de données uniquement
pytest tests/db/ -v

# Tests des routes uniquement
pytest tests/routes/ -v

```

### Structure des tests

```
tests/
├── conftest.py              # Fixtures pytest partagées
├── db/
│   └── test_db.py           # Tests des fonctions de base de données
└── routes/
    ├── test_public.py       # Tests des routes publiques
    ├── test_auth.py         # Tests des routes d'authentification
    └── test_admin.py        # Tests des routes administration
```

## Auteurs et répartition des tâches pendant le projet

| Nom | Responsabilités | Tâches |
|------|-------------|--------------|
| Lydéric SINGER  | Backend Flask                | Routes, Jinja2, panier 
| Arthur LENOBLE  | Base de données              | SQL, init base, fonctions DB 
| Salomé POIRSON  | Frontend public              | HTML, CSS, formulaires 
| Jules GOETZ     | Frontend et routes admin     | Formulaires et page admin
| Mehdi AOUAD     | Tests & README               | Lancement local, requirements, maintien et architecture du projet git 


Projet réalisé dans le cadre du cours WebBD.

---

*Mini E-commerce - Flask & SQLite*
