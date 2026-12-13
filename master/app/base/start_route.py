from flask import render_template
from app.base import base_bp

@base_bp.route("/")
def start_page():
    return render_template("base/start.html")