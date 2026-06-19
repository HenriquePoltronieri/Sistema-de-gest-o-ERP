from flask import Blueprint, render_template, redirect, url_for

views_bp = Blueprint("views", __name__)


@views_bp.get("/")
def index():
    return redirect(url_for("views.dashboard"))


@views_bp.get("/login")
def login():
    return render_template("login.html")


@views_bp.get("/register")
def register():
    return render_template("register.html")


@views_bp.get("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@views_bp.get("/products")
def products():
    return render_template("products.html")


@views_bp.get("/customers")
def customers():
    return render_template("customers.html")


@views_bp.get("/sales")
def sales():
    return render_template("sales.html")
