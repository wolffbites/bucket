from flask import Blueprint, render_template

# Erstelle ein Blueprint für diese Route
project_open_route = Blueprint('project/open', __name__, template_folder='app/templates',    # Muss angegeben werden, weil templates nicht  auf der Selben ebene wie app.py liegt, sondern in dem Ordner app
                            static_folder='app/static')

# Route für Seite 1
@project_open_route.route('/project/open')
def project_open():
    return render_template('project/open.html')