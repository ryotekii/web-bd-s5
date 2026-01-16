"""
Tests des routes publiques.
"""


# ========================================
# TESTS PAGE D'ACCUEIL
# ========================================

def test_accueil_accessible(client):
    reponse = client.get('/')
    assert reponse.status_code == 200


def test_accueil_est_html(client):
    reponse = client.get('/')
    assert 'text/html' in reponse.content_type


def test_accueil_avec_filtre(client):
    reponse = client.get('/?categ=1')
    assert reponse.status_code == 200


# ========================================
# TESTS PAGE ARTICLE
# ========================================

def test_article_accessible(client):
    reponse = client.get('/article/1')
    assert reponse.status_code in [200, 302]


def test_article_methode_post_interdite(client):
    reponse = client.post('/article/1')
    assert reponse.status_code == 405


# ========================================
# TESTS PAGE PANIER
# ========================================

def test_panier_accessible(client):
    reponse = client.get('/panier')
    assert reponse.status_code == 200


def test_panier_est_html(client):
    reponse = client.get('/panier')
    assert 'text/html' in reponse.content_type


# ========================================
# TESTS ERREURS
# ========================================

def test_page_inexistante(client):
    reponse = client.get('/page_qui_nexiste_pas_xyz')
    assert reponse.status_code == 404
