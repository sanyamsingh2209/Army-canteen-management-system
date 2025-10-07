# run_app.py

from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
import os
from config import DevelopmentConfig
from database_models import db, User, Product, Order  # ✅ Import from package

# ----------------------------
# Flask App Initialization
# ----------------------------
app = Flask(__name__)
app.config.from_object(DevelopmentConfig)

# ----------------------------
# Initialize Database
# ----------------------------
db.init_app(app)

# ----------------------------
# Flask-Login Initialization
# ----------------------------
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login_page"

# ----------------------------
# Login Manager
# ----------------------------
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# ----------------------------
# ROUTES
# ----------------------------
@app.route("/index")
def index_page():

    featured_products = Product.query.limit(8).all()  
    return render_template("index_page.html", featured_products=featured_products)


@app.route("/")
def home_page():
    return render_template("login_page.html")


@app.route("/login", methods=["GET", "POST"])
def login_page():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        user = User.query.filter_by(username=username, password=password).first()
        if user:
            login_user(user)
            if user.role == "admin":
                return redirect(url_for("admin_dashboard"))
            return redirect(url_for("shop_page"))
        flash("Invalid credentials. Try again.")
        return redirect(url_for("login_page"))
    return render_template("login_page.html")


@app.route("/logout")
@login_required
def logout_page():
    logout_user()
    flash("Logged out successfully!")
    return redirect(url_for("login_page"))



@app.route("/shop")
@login_required
def shop_page():
    products = Product.query.all()
    return render_template("shop_page.html", products=products)


@app.route("/admin")
@login_required
def admin_dashboard():
    if current_user.role != "admin":
        flash("Access denied! Admins only.")
        return redirect(url_for("shop_page"))
    products = Product.query.all()
    return render_template("admin_dashboard.html", products=products)


# ----------------------------
# RUN APP
# ----------------------------
if __name__ == "__main__":
    with app.app_context():
        # Create database tables if they do not exist
        db.create_all()
    app.run(debug=True)
