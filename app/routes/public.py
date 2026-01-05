from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from flask_login import current_user
from app.db import (
    all_products, all_categs, get_product, 
    ajout_panier, retrait_panier, all_commandes, 
    get_commande_det, valider_panier
)

public_bp = Blueprint('public', __name__)

@public_bp.route('/')
def home():
    """Page d'accueil avec liste des produits"""
    cat_filter = request.args.getlist('categ')
    products = all_products(cat_filter)
    categories = all_categs()
    produits = []
    for p in products:
        produits.append({
            'id': p[0],
            'lien_image': f"/static/{p[5]}" if p[5] else url_for('static', filename='img/compte.png'),
            'prix': f"{p[3]:.2f}",
            'label': p[1],
            'categorie': next((c[1] for c in categories if c[0] == p[4]), 'Sans catégorie'),
            'description': p[2],
            'route_article': url_for('public.article', id=p[0])
        })
    
    return render_template('pages/home.html', produits=produits, categories=categories)

@public_bp.route('/article/<int:id>')
def article(id):
    """Page détail d'un article"""
    p = get_product(str(id))
    if not p or len(p) == 0:
        flash('Produit introuvable', 'error')
        return redirect(url_for('public.home'))
    
    prod = p[0]
    categories = all_categs()
    
    produit = {
        'id': prod[0],
        'lien_image': f"/static/{prod[5]}" if prod[5] else url_for('static', filename='img/compte.png'),
        'prix': f"{prod[3]:.2f}",
        'label': prod[1],
        'categorie': next((c[1] for c in categories if c[0] == prod[4]), 'Sans catégorie'),
        'description': prod[2]
    }
    
    return render_template('pages/article.html', produit=produit)

@public_bp.route('/add_to_cart/<int:id>', methods=['POST'])
def add_to_cart(id):
    """Ajouter un produit au panier"""
    qty = int(request.form.get('qty', 1))
    if current_user.is_authenticated:
        user_id = str(current_user.id)
    else:
        if 'guest_id' not in session:
            import uuid
            session['guest_id'] = str(uuid.uuid4())
        user_id = session['guest_id']
    
    ajout_panier(user_id, str(id), qty)
    flash(f'{qty} article(s) ajouté(s) au panier', 'success')
    return redirect(url_for('public.panier'))

@public_bp.route('/remove_from_cart/<int:id>', methods=['POST'])
def remove_from_cart(id):
    """Retirer un produit du panier"""
    qty = int(request.form.get('qty', 1))
    
    if current_user.is_authenticated:
        user_id = str(current_user.id)
    else:
        user_id = session.get('guest_id', '0')
    commandes = all_commandes(user_id)
    if commandes:
        id_comm = commandes[0][0]
        retrait_panier(str(id_comm), str(id), qty)
        flash('Article retiré du panier', 'info')
    return redirect(url_for('public.panier'))

@public_bp.route('/panier')
def panier():
    """Page du panier"""
    if current_user.is_authenticated:
        user_id = str(current_user.id)
    else:
        user_id = session.get('guest_id', '0')
    commandes = all_commandes(user_id)
    produits = []
    total = 0
    if commandes:
        id_comm = commandes[0][0]
        details = get_commande_det(str(id_comm))
        categories = all_categs()
        
        for d in details:
            prod = get_product(str(d[2]))
            if prod and len(prod) > 0:
                p = prod[0]
                price = p[3] * d[3]
                produits.append({
                    'id': p[0],
                    'lien_image': f"/static/{p[5]}" if p[5] else url_for('static', filename='img/compte.png'),
                    'prix': f"{p[3]:.2f}",
                    'label': p[1],
                    'categorie': next((c[1] for c in categories if c[0] == p[4]), 'Sans catégorie'),
                    'description': p[2],
                    'qty': d[3],
                    'total_price': f"{price:.2f}"
                })
                total += price
    return render_template('pages/panier.html', produits=produits, total=f"{total:.2f}")

@public_bp.route('/checkout', methods=['GET', 'POST'])
def checkout():
    """Valider la commande"""
    if request.method == 'POST':
        if current_user.is_authenticated:
            user_id = str(current_user.id)
        else:
            user_id = session.get('guest_id', '0')
        commandes = all_commandes(user_id)
        if commandes:
            id_comm = commandes[0][0]
            valider_panier(str(id_comm))
            flash('Commande validée avec succès !', 'success')
            return redirect(url_for('public.home'))
    
    return render_template('pages/checkout.html')