from flask import Blueprint, render_template

# Erstelle ein Blueprint für diese Route
translations_route = Blueprint('translations', __name__, template_folder='app/templates',    # Muss angegeben werden, weil templates nicht  auf der Selben ebene wie app.py liegt, sondern in dem Ordner app
                            static_folder='app/static')

# Route für Seite 1
@translations_route.route('/translations')
def translations():
    return render_template('translations.html')

