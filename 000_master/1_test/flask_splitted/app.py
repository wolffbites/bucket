from flask import Flask, render_template
from app.project.new import new_route
from app.project.open import open_route
from app.project.duplicate import duplicate_route
from app.home import home_route
from app.settings import settings_route
from app.translations import translations_route

app = Flask(__name__,
            template_folder='app/templates',    # Muss angegeben werden, weil templates nicht  auf der Selben ebene wie app.py liegt, sondern in dem Ordner app
            static_folder='app/static')         # Muss angegeben werden, weil static nicht  auf der Selben ebene wie app.py liegt, sondern in dem Ordner app


# Error 404 freundlicher darstellen
@app.errorhandler(404)
def page_not_found(error):
    return render_template('error/404.html'), 404

# Fehlerbehandlungsfunktion für TemplateNotFound
def handle_template_not_found(error):
    # Hier kannst du eine benutzerdefinierte Fehlerseite oder Nachricht anzeigen
    return render_template('error/under_construction.html', error_message="Das angeforderte Template wurde nicht gefunden.")



# Routen importieren
app.add_url_rule('/', 'home', home_route)       # Geht direkt, weil im Hauptordner liegt
app.add_url_rule('/einstellungen', 'settings', settings_route)
app.add_url_rule('/translations', 'translations', translations_route)

# Project-spezifische Routen importieren
app.add_url_rule('/project/new', 'new', new_route)      # Ordnerpfad angeben, wenn verschachtelt aufgebaut
app.add_url_rule('/project/open', 'open', open_route)
app.add_url_rule('/project/duplicate', 'duplicate', duplicate_route)






if __name__ == '__main__':
    app.run(debug=True)
