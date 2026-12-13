from flask import Blueprint

base_bp = Blueprint("base", __name__,
                    static_folder = "static",
                    template_folder = "templates")

from app.base import start_route