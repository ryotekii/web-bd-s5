"""
Tests des routes d'authentification.
"""


# ========================================
# TESTS PAGE LOGIN
# ========================================

def test_login_accessible(client):
    reponse = client.get('/auth/login')
    assert reponse.status_code == 200


def test_login_est_html(client):
    reponse = client.get('/auth/login')
    assert 'text/html' in reponse.content_type


def test_login_champs_vides(client):
    reponse = client.post('/auth/login', data={
        'username': '',
        'password': ''
    })
    assert reponse.status_code == 200


def test_login_mauvais_identifiants(client):
    reponse = client.post('/auth/login', data={
        'username': 'mauvais_utilisateur',
        'password': 'mauvais_mot_de_passe'
    })
    assert reponse.status_code == 200


# ========================================
# TESTS DECONNEXION
# ========================================

def test_logout_redirige(client):
    reponse = client.get('/auth/logout')
    assert reponse.status_code == 302
