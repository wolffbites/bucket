from flask import Blueprint, render_template

# Erstelle ein Blueprint für diese Route
project_duplicate_route = Blueprint('project/duplicate', __name__, template_folder='app/templates',    # Muss angegeben werden, weil templates nicht  auf der Selben ebene wie app.py liegt, sondern in dem Ordner app
                            static_folder='app/static')

# Route für Seite 1
@project_duplicate_route.route('/project/duplicate')
def project_duplicate():
    return render_template('project/duplicate.html')
