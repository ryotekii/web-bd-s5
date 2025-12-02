from flask import g, Flask

import sqlite3

DATABASE = 'db/database.db'

app = Flask(__name__)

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