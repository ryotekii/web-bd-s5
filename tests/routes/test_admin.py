"""
Tests des routes admin.
"""


# ========================================
# TESTS LOGIN ADMIN
# ========================================

def test_admin_login_accessible(client):
    reponse = client.get('/admin/login')
    assert reponse.status_code == 200


def test_admin_login_est_html(client):
    reponse = client.get('/admin/login')
    assert 'text/html' in reponse.content_type


def test_admin_login_mauvais_identifiants(client):
    reponse = client.post('/admin/login', data={
        'username': 'mauvais',
        'password': 'mauvais'
    })
    assert reponse.status_code == 200


# ========================================
# TESTS PROTECTION DASHBOARD
# ========================================

def test_dashboard_protege(client):
    reponse = client.get('/admin/dashboard')
    assert reponse.status_code == 302
    assert 'login' in reponse.location


def test_graphs_protege(client):
    reponse = client.get('/admin/dashboard/graphs')
    assert reponse.status_code == 302


# ========================================
# TESTS PROTECTION PRODUITS
# ========================================

def test_liste_produits_protegee(client):
    reponse = client.get('/admin/products')
    assert reponse.status_code == 302


def test_ajout_produit_protege(client):
    reponse = client.get('/admin/products/add')
    assert reponse.status_code == 302


def test_edition_produit_protegee(client):
    reponse = client.get('/admin/products/1/edit')
    assert reponse.status_code == 302


def test_suppression_produit_protegee(client):
    reponse = client.post('/admin/products/1/delete')
    assert reponse.status_code == 302


def test_mise_a_jour_produit_protegee(client):
    reponse = client.post('/admin/products/1/update', data={
        'label': 'Test',
        'descr': 'Test',
        'prix': '10.00'
    })
    assert reponse.status_code == 302


# ========================================
# TESTS PROTECTION CATEGORIES
# ========================================

def test_liste_categories_protegee(client):
    reponse = client.get('/admin/categories')
    assert reponse.status_code == 302


def test_ajout_categorie_protege(client):
    reponse = client.get('/admin/categories/add')
    assert reponse.status_code == 302


def test_edition_categorie_protegee(client):
    reponse = client.get('/admin/categories/1/edit')
    assert reponse.status_code == 302


def test_suppression_categorie_protegee(client):
    reponse = client.post('/admin/categories/1/delete')
    assert reponse.status_code == 302


# ========================================
# TESTS DECONNEXION ADMIN
# ========================================

def test_admin_logout_redirige(client):
    reponse = client.get('/admin/logout')
    assert reponse.status_code == 302
