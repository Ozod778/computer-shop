from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
import json
import os

app = Flask(__name__)
app.secret_key = 'computer_shop_secret_key_2024'

# Ma'lumotlar bazasi o'rniga JSON fayldan foydalanamiz
PRODUCTS_FILE = 'data/products.json'
ORDERS_FILE = 'data/orders.json'

def load_products():
    with open(PRODUCTS_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def load_orders():
    if not os.path.exists(ORDERS_FILE):
        return []
    with open(ORDERS_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_orders(orders):
    with open(ORDERS_FILE, 'w', encoding='utf-8') as f:
        json.dump(orders, f, ensure_ascii=False, indent=2)

@app.route('/')
def index():
    products = load_products()
    categories = list(set(p['category'] for p in products))
    featured = [p for p in products if p.get('featured')][:4]
    return render_template('index.html', products=products, categories=categories, featured=featured)

@app.route('/products')
def products():
    all_products = load_products()
    category = request.args.get('category', '')
    search = request.args.get('search', '')
    sort = request.args.get('sort', '')

    filtered = all_products
    if category:
        filtered = [p for p in filtered if p['category'] == category]
    if search:
        filtered = [p for p in filtered if search.lower() in p['name'].lower() or search.lower() in p['description'].lower()]
    if sort == 'price_asc':
        filtered.sort(key=lambda x: x['price'])
    elif sort == 'price_desc':
        filtered.sort(key=lambda x: x['price'], reverse=True)
    elif sort == 'name':
        filtered.sort(key=lambda x: x['name'])

    categories = list(set(p['category'] for p in all_products))
    return render_template('products.html', products=filtered, categories=categories,
                           selected_category=category, search=search, sort=sort)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    products = load_products()
    product = next((p for p in products if p['id'] == product_id), None)
    if not product:
        return redirect(url_for('products'))
    related = [p for p in products if p['category'] == product['category'] and p['id'] != product_id][:3]
    return render_template('product_detail.html', product=product, related=related)

@app.route('/cart')
def cart():
    cart_items = session.get('cart', {})
    products = load_products()
    cart_products = []
    total = 0
    for pid, qty in cart_items.items():
        product = next((p for p in products if p['id'] == int(pid)), None)
        if product:
            item = product.copy()
            item['quantity'] = qty
            item['subtotal'] = product['price'] * qty
            total += item['subtotal']
            cart_products.append(item)
    return render_template('cart.html', cart_items=cart_products, total=total)

@app.route('/add_to_cart/<int:product_id>', methods=['POST'])
def add_to_cart(product_id):
    cart = session.get('cart', {})
    key = str(product_id)
    cart[key] = cart.get(key, 0) + 1
    session['cart'] = cart
    flash('Mahsulot savatga qo\'shildi!', 'success')
    return redirect(request.referrer or url_for('products'))

@app.route('/remove_from_cart/<int:product_id>')
def remove_from_cart(product_id):
    cart = session.get('cart', {})
    cart.pop(str(product_id), None)
    session['cart'] = cart
    return redirect(url_for('cart'))

@app.route('/update_cart', methods=['POST'])
def update_cart():
    cart = session.get('cart', {})
    product_id = request.form.get('product_id')
    quantity = int(request.form.get('quantity', 1))
    if quantity <= 0:
        cart.pop(product_id, None)
    else:
        cart[product_id] = quantity
    session['cart'] = cart
    return redirect(url_for('cart'))

@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if request.method == 'POST':
        cart_items = session.get('cart', {})
        if not cart_items:
            flash('Savat bo\'sh!', 'error')
            return redirect(url_for('cart'))

        products = load_products()
        order_items = []
        total = 0
        for pid, qty in cart_items.items():
            product = next((p for p in products if p['id'] == int(pid)), None)
            if product:
                subtotal = product['price'] * qty
                total += subtotal
                order_items.append({'name': product['name'], 'price': product['price'], 'qty': qty, 'subtotal': subtotal})

        orders = load_orders()
        order_id = len(orders) + 1
        order = {
            'id': order_id,
            'name': request.form['name'],
            'phone': request.form['phone'],
            'address': request.form['address'],
            'items': order_items,
            'total': total,
            'status': 'Yangi'
        }
        orders.append(order)
        save_orders(orders)
        session['cart'] = {}
        flash(f'Buyurtma #{order_id} muvaffaqiyatli qabul qilindi!', 'success')
        return redirect(url_for('order_success', order_id=order_id))

    cart_items = session.get('cart', {})
    products = load_products()
    cart_products = []
    total = 0
    for pid, qty in cart_items.items():
        product = next((p for p in products if p['id'] == int(pid)), None)
        if product:
            item = product.copy()
            item['quantity'] = qty
            item['subtotal'] = product['price'] * qty
            total += item['subtotal']
            cart_products.append(item)
    return render_template('checkout.html', cart_items=cart_products, total=total)

@app.route('/order_success/<int:order_id>')
def order_success(order_id):
    orders = load_orders()
    order = next((o for o in orders if o['id'] == order_id), None)
    return render_template('order_success.html', order=order)

@app.route('/about')
def about():
    return render_template('about.html')

@app.context_processor
def cart_count():
    cart = session.get('cart', {})
    count = sum(cart.values())
    return {'cart_count': count}

if __name__ == '__main__':
    app.run(debug=True)
