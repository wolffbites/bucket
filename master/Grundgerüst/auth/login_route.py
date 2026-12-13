from flask import render_template
from app.auth import auth_bp

@auth_bp.route("/login")
def login_route():
    return render_template("auth/start.html")

@auth_bp.route("/login_copy")
def login_route_copy():
    return render_template("auth/start_copy.html")