from flask import Blueprint, render_template

# Erstelle ein Blueprint für diese Route
settings_route = Blueprint('settings', __name__, template_folder='app/templates',    # Muss angegeben werden, weil templates nicht  auf der Selben ebene wie app.py liegt, sondern in dem Ordner app
                            static_folder='app/static')

# Route für Seite 1
@settings_route.route('/settings')
def settings():
    return render_template('settings.html')
