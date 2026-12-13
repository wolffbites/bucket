from flask import Blueprint, render_template

# Erstelle ein Blueprint für diese Route
project_new_route = Blueprint('project/new', __name__, template_folder='app/templates',    # Muss angegeben werden, weil templates nicht  auf der Selben ebene wie app.py liegt, sondern in dem Ordner app
                            static_folder='app/static')

# Route für Seite 1
@project_new_route.route('/project/new')
def project_new():
    return render_template('project/new.html')
