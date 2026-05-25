from flask import Flask, request, redirect, session

app = Flask(__name__)
app.secret_key = "suit-store-secret-key"

users = {}

products = [

    {
        "id": 1,
        "name": "ASUS Gaming Laptop",
        "price": 95,
        "image": "https://images.unsplash.com/photo-1603302576837-37561b2e2302?q=80&w=1200&auto=format&fit=crop"
    },

    {
        "id": 2,
        "name": "Apple AirPods Pro",
        "price": 40,
        "image": "https://images.unsplash.com/photo-1606220945770-b5b6c2c55bf1?q=80&w=1200&auto=format&fit=crop"
    },

    {
        "id": 3,
        "name": "Samsung Smart TV",
        "price": 85,
        "image": "https://images.unsplash.com/photo-1593784991095-a205069470b6?q=80&w=1200&auto=format&fit=crop"
    },

    {
        "id": 4,
        "name": "RTX Gaming PC",
        "price": 100,
        "image": "https://images.unsplash.com/photo-1587202372775-e229f172b9d7?q=80&w=1200&auto=format&fit=crop"
    },

    {
        "id": 5,
        "name": "PlayStation 5",
        "price": 90,
        "image": "https://images.unsplash.com/photo-1606813907291-d86efa9b94db?q=80&w=1200&auto=format&fit=crop"
    },

    {
        "id": 6,
        "name": "Gaming Keyboard",
        "price": 30,
        "image": "https://images.unsplash.com/photo-1511467687858-23d96c32e4ae?q=80&w=1200&auto=format&fit=crop"
    },

    {
        "id": 7,
        "name": "Gaming Mouse",
        "price": 20,
        "image": "https://images.unsplash.com/photo-1527814050087-3793815479db?q=80&w=1200&auto=format&fit=crop"
    },

    {
        "id": 8,
        "name": "Smart Watch",
        "price": 45,
        "image": "https://images.unsplash.com/photo-1546868871-7041f2a55e12?q=80&w=1200&auto=format&fit=crop"
    }

]


@app.route("/")
def home():

    if "email" not in session:
        return redirect("/login")

    if "cart" not in session:
        session["cart"] = []

    total = sum(item["price"] for item in session["cart"])

    products_html = ""

    for product in products:

        products_html += f"""

        <div class="card">

            <img src="{product['image']}">

            <div class="content">

                <h2>{product['name']}</h2>

                <div class="price">
                    ${product['price']}
                </div>

                <form action="/add" method="POST">

                    <input type="hidden" name="id" value="{product['id']}">

                    <button type="submit">
                        Add To Cart
                    </button>

                </form>

            </div>

        </div>

        """

    cart_html = ""

    for item in session["cart"]:

        cart_html += f"""

        <div class="cart-item-small">

            <span>{item['name']}</span>

            <span>${item['price']}</span>

        </div>

        """

    return f"""

    <!DOCTYPE html>

    <html>

    <head>

        <title>Suit Store</title>

        <style>

            * {{
                margin:0;
                padding:0;
                box-sizing:border-box;
                font-family:Arial;
            }}

            body {{
                background:#0f172a;
                color:white;
                padding:30px;
            }}

            .navbar {{
                background:#111827;
                padding:20px;
                border-radius:20px;
                display:flex;
                justify-content:space-between;
                align-items:center;
                margin-bottom:30px;
                border:1px solid #374151;
            }}

            .logo {{
                font-size:32px;
                font-weight:bold;
                color:#60a5fa;
            }}

            .user-box {{
                display:flex;
                gap:20px;
                align-items:center;
            }}

            .balance {{
                background:#0f172a;
                padding:12px 20px;
                border-radius:12px;
                color:#22c55e;
                font-weight:bold;
                border:1px solid #374151;
            }}

            .logout {{
                color:#60a5fa;
                text-decoration:none;
            }}

            .hero {{
                background:linear-gradient(135deg,#2563eb,#1e293b);
                padding:50px;
                border-radius:25px;
                margin-bottom:40px;
                border:1px solid #374151;
            }}

            .hero h1 {{
                font-size:55px;
            }}

            .hero p {{
                margin-top:15px;
                font-size:20px;
                color:#cbd5e1;
            }}

            .products {{
                display:grid;
                grid-template-columns:repeat(auto-fit,minmax(260px,1fr));
                gap:25px;
            }}

            .card {{
                background:#111827;
                border-radius:20px;
                overflow:hidden;
                border:1px solid #374151;
                transition:0.2s;
            }}

            .card:hover {{
                transform:translateY(-5px);
            }}

            img {{
                width:100%;
                height:230px;
                object-fit:cover;
            }}

            .content {{
                padding:20px;
            }}

            .price {{
                font-size:30px;
                color:#22c55e;
                margin:15px 0;
                font-weight:bold;
            }}

            button {{
                width:100%;
                padding:14px;
                border:none;
                border-radius:12px;
                background:#2563eb;
                color:white;
                font-weight:bold;
                cursor:pointer;
            }}

            button:hover {{
                background:#1d4ed8;
            }}

            .cart {{
                margin-top:50px;
                background:#111827;
                padding:30px;
                border-radius:25px;
                border:1px solid #374151;
            }}

            .cart-top {{
                display:flex;
                justify-content:space-between;
                margin-bottom:20px;
            }}

            .cart-item-small {{
                background:#0f172a;
                padding:15px;
                border-radius:12px;
                margin-top:10px;
                border:1px solid #374151;
                display:flex;
                justify-content:space-between;
            }}

            .open-cart {{
                display:block;
                margin-top:20px;
                background:#2563eb;
                padding:14px;
                border-radius:12px;
                text-align:center;
                text-decoration:none;
                color:white;
                font-weight:bold;
            }}

        </style>

    </head>

    <body>

        <div class="navbar">

            <div class="logo">
                Suit Store
            </div>

            <div class="user-box">

                <div class="balance">
                    ${session["balance"]}
                </div>

                <div>
                    {session["email"]}
                </div>

                <a class="logout" href="/logout">
                    Logout
                </a>

            </div>

        </div>

        <div class="hero">

            <h1>Welcome To Suit Store</h1>

            <p>
                Fake E-Commerce Website For Burp Suite Practice
            </p>

        </div>

        <div class="products">

            {products_html}

        </div>

        <div class="cart">

            <div class="cart-top">

                <h2>Shopping Cart</h2>

                <h2 style="color:#22c55e;">
                    ${total}
                </h2>

            </div>

            {cart_html if cart_html else "<p style='color:gray;'>Cart is empty</p>"}

            <a class="open-cart" href="/cart">
                Open Full Cart
            </a>

        </div>

    </body>

    </html>

    """


@app.route("/cart")
def cart():

    if "email" not in session:
        return redirect("/login")

    total = sum(item["price"] for item in session["cart"])

    cart_html = ""

    for index, item in enumerate(session["cart"]):

        cart_html += f"""

        <div class="cart-item">

            <div class="left">

                <h2>{item["name"]}</h2>

                <p class="premium">
                    Premium Product
                </p>

            </div>

            <div class="right">

                <h2 class="price">
                    ${item["price"]}
                </h2>

                <form action="/remove/{index}" method="POST">

                    <button class="remove-btn">
                        Remove
                    </button>

                </form>

            </div>

        </div>

        """

    return f"""

    <html>

    <head>

        <title>Shopping Cart</title>

        <style>

            * {{
                margin:0;
                padding:0;
                box-sizing:border-box;
                font-family:Arial;
            }}

            body {{
                background:#0f172a;
                color:white;
                padding:40px;
            }}

            .container {{
                max-width:1100px;
                margin:auto;
            }}

            .top {{
                display:flex;
                justify-content:space-between;
                align-items:center;
                margin-bottom:35px;
            }}

            .back {{
                background:#2563eb;
                padding:12px 22px;
                border-radius:12px;
                color:white;
                text-decoration:none;
                font-weight:bold;
            }}

            .cart-box {{
                background:#111827;
                padding:35px;
                border-radius:30px;
                border:1px solid #374151;
            }}

            .cart-item {{
                background:#0f172a;
                border:1px solid #374151;
                border-radius:20px;
                padding:25px;
                margin-top:20px;
                display:flex;
                justify-content:space-between;
                align-items:center;
            }}

            .premium {{
                color:#9ca3af;
                margin-top:8px;
            }}

            .right {{
                text-align:right;
            }}

            .price {{
                color:#22c55e;
                margin-bottom:12px;
            }}

            .remove-btn {{
                background:#dc2626;
                border:none;
                padding:10px 18px;
                border-radius:12px;
                color:white;
                cursor:pointer;
                font-weight:bold;
            }}

            .remove-btn:hover {{
                background:#b91c1c;
            }}

            .total-box {{
                margin-top:35px;
                background:linear-gradient(135deg,#16a34a,#065f46);
                padding:30px;
                border-radius:25px;
                display:flex;
                justify-content:space-between;
                align-items:center;
            }}

            .total-text {{
                font-size:28px;
                font-weight:bold;
            }}

            .total-price {{
                font-size:40px;
                font-weight:bold;
            }}

            .checkout {{
                width:100%;
                margin-top:30px;
                padding:18px;
                border:none;
                border-radius:18px;
                background:#2563eb;
                color:white;
                font-size:20px;
                font-weight:bold;
                cursor:pointer;
            }}

        </style>

    </head>

    <body>

        <div class="container">

            <div class="top">

                <h1>Your Shopping Cart</h1>

                <a class="back" href="/">
                    Back To Store
                </a>

            </div>

            <div class="cart-box">

                {cart_html if cart_html else "<h2 style='color:gray;'>Your cart is empty</h2>"}

                <div class="total-box">

                    <div class="total-text">
                        Total Price
                    </div>

                    <div class="total-price">
                        ${total}
                    </div>

                </div>

                <form action="/checkout" method="POST">

                    <button class="checkout">
                        Complete Purchase
                    </button>

                </form>

            </div>

        </div>

    </body>

    </html>

    """


@app.route("/remove/<int:index>", methods=["POST"])
def remove(index):

    cart = session["cart"]

    if 0 <= index < len(cart):
        cart.pop(index)

    session["cart"] = cart

    return redirect("/cart")


@app.route("/register", methods=["GET", "POST"])
def register():

    error = ""

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        if email in users:

            error = "Email already exists"

        else:

            users[email] = {
                "password": password,
                "balance": 100
            }

            return redirect("/login")

    return """
    <h1>Register Page</h1>
    """


@app.route("/login", methods=["GET", "POST"])
def login():

    error = ""

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        if email in users and users[email]["password"] == password:

            session["email"] = email
            session["balance"] = users[email]["balance"]
            session["cart"] = []

            return redirect("/")

        else:

            error = "Wrong email or password"

    return f"""

    <body style="
    background:#0f172a;
    color:white;
    font-family:Arial;
    display:flex;
    justify-content:center;
    align-items:center;
    height:100vh;
    ">

        <form method="POST"
        style="
        background:#111827;
        padding:40px;
        border-radius:25px;
        width:360px;
        border:1px solid #374151;
        ">

            <h1>Login</h1>

            <p style="color:red;margin-top:10px;">
                {error}
            </p>

            <input name="email" type="email" placeholder="Email"
            style="
            width:100%;
            padding:14px;
            margin-top:20px;
            border:none;
            border-radius:12px;
            " required>

            <input name="password" type="password" placeholder="Password"
            style="
            width:100%;
            padding:14px;
            margin-top:15px;
            border:none;
            border-radius:12px;
            " required>

            <button style="margin-top:20px;">
                Login
            </button>

            <a href="/register"
            style="
            display:block;
            margin-top:20px;
            color:#60a5fa;
            text-decoration:none;
            ">

                Create Account

            </a>

        </form>

    </body>

    """


@app.route("/add", methods=["POST"])
def add():

    product_id = int(request.form["id"])

    for product in products:

        if product["id"] == product_id:

            cart = session["cart"]

            cart.append({
                "name": product["name"],
                "price": product["price"]
            })

            session["cart"] = cart

    return redirect("/")


@app.route("/checkout", methods=["POST"])
def checkout():

    total = sum(item["price"] for item in session["cart"])

    if total > session["balance"]:
        return "<h1>Not enough balance</h1>"

    session["balance"] -= total
    session["cart"] = []

    return redirect("/")


@app.route("/admin", methods=["GET", "POST"])
def admin():

    allowed_ip = "127.0.0.1"

    if request.remote_addr != allowed_ip:
        return "<h1>Access Denied</h1>"

    if "notes" not in session:
        session["notes"] = ""

    if request.method == "POST":
        session["notes"] = request.form["notes"]

    users_html = ""

    for email in users:

        users_html += f"""

        <div style="
        background:#0f172a;
        padding:15px;
        border-radius:12px;
        margin-top:15px;
        border:1px solid #374151;
        ">

            <p>Email: {email}</p>

            <p>Password: {users[email]["password"]}</p>

            <p>Balance: ${users[email]["balance"]}</p>

        </div>

        """

    return f"""

    <body style="
    background:#0f172a;
    color:white;
    font-family:Arial;
    padding:40px;
    ">

        <h1>Admin Panel</h1>

        <div style="
        background:#111827;
        padding:30px;
        border-radius:25px;
        ">

            <h2>Registered Users</h2>

            {users_html}

        </div>

        <div style="
        background:#111827;
        padding:30px;
        border-radius:25px;
        margin-top:25px;
        ">

            <h2>Admin Notes</h2>

            <form method="POST">

                <textarea name="notes"
                style="
                width:100%;
                height:200px;
                background:#0f172a;
                color:white;
                border:1px solid #374151;
                border-radius:15px;
                padding:15px;
                margin-top:20px;
                resize:none;
                ">{session["notes"]}</textarea>

                <button style="
                margin-top:20px;
                padding:14px 20px;
                border:none;
                border-radius:12px;
                background:#2563eb;
                color:white;
                cursor:pointer;
                font-weight:bold;
                ">

                    Save Notes

                </button>

            </form>

        </div>

    </body>

    """


@app.route("/logout")
def logout():

    session.clear()

    return redirect("/login")


app.run(host="0.0.0.0", port=5001)
