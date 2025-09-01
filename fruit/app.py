from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = "fruitshop_secret"   # for session handling

# Data
owner = {'name': 'owner', 'password': '12345'}
fruits = [
    {'name': 'pomegranate', 'quantity': 5, 'price': 100},
    {'name': 'mango', 'quantity': 15, 'price': 150},
    {'name': 'papaya', 'quantity': 10, 'price': 90},
    {'name': 'grape', 'quantity': 12, 'price': 70},
    {'name': 'oranges', 'quantity': 7, 'price': 120},
    {'name': 'banana', 'quantity': 3, 'price': 110},
    {'name': 'apple', 'quantity': 10, 'price': 140},
    {'name': 'pineapple', 'quantity': 13, 'price': 150},
    {'name': 'kiwi', 'quantity': 15, 'price': 100}
]
cart = []

# Home Page
@app.route('/')
def home():
    return render_template("home.html")

# Owner Login
@app.route('/owner_login', methods=['GET', 'POST'])
def owner_login():
    if request.method == 'POST':
        name = request.form['username']
        password = request.form['password']
        if name == owner['name'] and password == owner['password']:
            session['owner'] = True
            return redirect(url_for('owner_dashboard'))
        else:
            flash("Invalid credentials!")
    return render_template("owner_login.html")

# Owner Dashboard
@app.route('/owner_dashboard')
def owner_dashboard():
    if not session.get('owner'):
        return redirect(url_for('owner_login'))
    return render_template("owner_dashboard.html", fruits=fruits)

# Add Fruit
@app.route('/add_fruit', methods=['POST'])
def add_fruit():
    if session.get('owner'):
        name = request.form['name']
        qty = int(request.form['quantity'])
        price = int(request.form['price'])
        fruits.append({'name': name, 'quantity': qty, 'price': price})
        flash(f"{name} added successfully!")
    return redirect(url_for('owner_dashboard'))

# Update Quantity
@app.route('/update_quantity', methods=['POST'])
def update_quantity():
    if session.get('owner'):
        name = request.form['name']
        qty = int(request.form['quantity'])
        for f in fruits:
            if f['name'] == name:
                f['quantity'] = qty
                flash(f"{name} quantity updated!")
                break
    return redirect(url_for('owner_dashboard'))

# Update Price
@app.route('/update_price', methods=['POST'])
def update_price():
    if session.get('owner'):
        name = request.form['name']
        price = int(request.form['price'])
        for f in fruits:
            if f['name'] == name:
                f['price'] = price
                flash(f"{name} price updated!")
                break
    return redirect(url_for('owner_dashboard'))

# Remove Fruit
@app.route('/remove_fruit', methods=['POST'])
def remove_fruit():
    if session.get('owner'):
        name = request.form['name']
        for f in fruits:
            if f['name'] == name:
                fruits.remove(f)
                flash(f"{name} removed!")
                break
    return redirect(url_for('owner_dashboard'))

# Customer Dashboard
@app.route('/customer')
def customer():
    return render_template("customer.html", fruits=fruits, cart=cart)

# Add to Cart
@app.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    name = request.form['name']
    qty = int(request.form['quantity'])
    for f in fruits:
        if f['name'] == name:
            if f['quantity'] >= qty:
                cart.append({'name': f['name'], 'quantity': qty, 'price': f['price']})
                f['quantity'] -= qty
                flash(f"{qty} Kg {name} added to cart")
            else:
                flash("Not enough stock!")
            break
    return redirect(url_for('customer'))

# Remove from Cart
@app.route('/remove_from_cart', methods=['POST'])
def remove_from_cart():
    name = request.form['name']
    for item in cart:
        if item['name'] == name:
            cart.remove(item)
            flash(f"{name} removed from cart")
            break
    return redirect(url_for('customer'))

# View Bill
@app.route('/bill')
def bill():
    total = sum(item['quantity'] * item['price'] for item in cart)
    return render_template("bill.html", cart=cart, total=total)

# Logout Owner
@app.route('/logout')
def logout():
    session.pop('owner', None)
    return redirect(url_for('home'))


if __name__ == "__main__":
    app.run(debug=True)
