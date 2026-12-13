from flask import Flask, render_template
#from app.project.new import new_route
#from app.project.open import open_route
#from app.project.duplicate import duplicate_route
#from app.home import home_route
#from app.settings import settings_route
#from app.translations import translations_route

app = Flask(__name__,
            template_folder='app/templates',    # Muss angegeben werden, weil templates nicht  auf der Selben ebene wie app.py liegt, sondern in dem Ordner app
            static_folder='app/static')         # Muss angegeben werden, weil static nicht  auf der Selben ebene wie app.py liegt, sondern in dem Ordner app


# Error 404 freundlicher darstellen
@app.errorhandler(404)
def page_not_found(error):
    return render_template('error/404.html'), 404

@app.route('/404')
def page_404():
    return render_template('error/404.html')

@app.route('/under_construction')
def page_under_construction():
    return render_template('error/under_construction.html')

@app.route('/under_construction_rolling')
def page_under_construction_rolling():
    return render_template('error/under_construction_rolling.html')

# Fehlerbehandlungsfunktion für TemplateNotFound
# Funktioniert nicht!
"""
def handle_template_not_found(error):
    return render_template('error/under_construction.html', error_message="Das angeforderte Template wurde nicht gefunden.")
"""

# Blueprints der Seiten einlesen
from app.project.new import project_new_route
app.register_blueprint(project_new_route)

from app.project.open import project_open_route
app.register_blueprint(project_open_route)

from app.project.duplicate import project_duplicate_route
app.register_blueprint(project_duplicate_route)

from app.home import home_route
app.register_blueprint(home_route)

from app.settings import settings_route
app.register_blueprint(settings_route)

from app.translations import translations_route
app.register_blueprint(translations_route)



from app.ui_templates import animated_background_1_route
app.register_blueprint(animated_background_1_route)

from app.ui_templates import animated_background_2_route
app.register_blueprint(animated_background_2_route)

from app.ui_templates import base_background_route
app.register_blueprint(base_background_route)

from app.ui_templates import gif_background_route
app.register_blueprint(gif_background_route)

from app.ui_templates import static_background_route
app.register_blueprint(static_background_route)



if __name__ == '__main__':
    app.run(debug=True, port=42013)
