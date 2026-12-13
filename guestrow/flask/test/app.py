

import os
from flask import redirect, url_for
from flask import Flask, render_template, request, jsonify
from flask import redirect, url_for
#from flask_login import UserMixin, login_user, LoginManager, login_required, logout_user





app = Flask(__name__)


@app.route('/einstellungen')
def settings():
    return render_template('settings.html')



# Variablen für Dateiupload initialisieren
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


# Pandas Dataframe
import pandas as pd

@app.route('/display_dataframe')
def display_dataframe():
    data = {
        "Name": ["Max", "Anna", "Tom"],
        "Alter": [30, 25, 35],
        "Beruf": ["Entwickler", "Designerin", "Manager"]
    }
    df = pd.DataFrame(data)
    return render_template('dataframe_display.html', tables=[df.to_html(classes='data')], titles=df.columns.values)


# Karussell
from matplotlib import pyplot as plt
import io
import base64

@app.route('/carousel')
def carousel():
    # Daten für das Karussell (3 Interaktionen, 3 Bilder/Text)
    data = {
        'elements': [
            {'type': 'chart', 'title': 'Matplotlib Grafik 1'},
            {'type': 'image', 'src': 'image1.jpg', 'title': 'Bild 1'},
            {'type': 'text', 'content': 'Dies ist ein scrollbarer Text 1.'},
            {'type': 'chart', 'title': 'Matplotlib Grafik 2'},
            {'type': 'image', 'src': 'image2.jpg', 'title': 'Bild 2'},
            {'type': 'text', 'content': 'Dies ist ein scrollbarer Text 2.'}
        ]
    }
    
    # Matplotlib Diagramm als Base64-String (für interaktive Charts)
    fig, ax = plt.subplots()
    ax.plot([1, 2, 3], [1, 4, 9])
    ax.set_title('Interaktive Grafik')

    img = io.BytesIO()
    fig.savefig(img, format='png')
    img.seek(0)
    chart_base64 = base64.b64encode(img.getvalue()).decode('utf-8')

    return render_template('carousel.html', data=data, chart_base64=chart_base64)


# Liste anzeigen
@app.route('/display_list')
def display_list():
    data_list = ["Apfel", "Banane", "Kirsche", "Orange", "Pfirsich"]
    return render_template('list_display.html', data_list=data_list)








"""

# Flask-Login Setup
login_manager = LoginManager()
login_manager.init_app(app)


class User(UserMixin):
    def __init__(self, id):
        self.id = id

users = {'admin': {'password': 'password123'}}  # Einfache Benutzer-Datenbank

@login_manager.user_loader
def load_user(user_id):
    return User(user_id)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = users.get(username)
        if user and user['password'] == password:
            login_user(User(username))
            return redirect(url_for('dashboard'))
        return "Ungültige Anmeldedaten"
    return render_template('login.html')

@app.route('/dashboard')
@login_required
def dashboard():
    return "Willkommen im Dashboard!"

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))


"""










# DropDown
@app.route('/submit_form_2', methods=['POST'])
def submit_form_2():
    category = request.form['category']
    return f"Du hast die Kategorie '{category}' gewählt."

# Farbauswahl
@app.route('/submit_color', methods=['POST'])
def submit_color():
    color = request.form['color']
    return f"Du hast die Farbe {color} gewählt!"

# Autocomplete
@app.route('/submit_autocomplete', methods=['POST'])
def submit_autocomplete():
    city = request.form['city']
    return f"Du hast die Stadt {city} ausgewählt."



# Route für die Startseite
@app.route('/')
def index():
    return render_template('index.html')

# Route, die das Formular verarbeitet
@app.route('/submit_form', methods=['POST'])
def submit_form():
    username = request.form['username']
    email = request.form['email']
    # Hier könnte man die Daten weiterverarbeiten (z. B. in einer Datenbank speichern)
    return f"Formular empfangen! Benutzername: {username}, E-Mail: {email}"

# Route, die eine Aktion ausführt
@app.route('/trigger_action', methods=['GET'])
def trigger_action():
    # Hier könnte man eine beliebige Aktion ausführen (z. B. eine Berechnung)
    return jsonify({'message': 'Die Aktion wurde erfolgreich ausgeführt!'})

# Route für die Ajax-Anfrage
@app.route('/get_data', methods=['GET'])
def get_data():
    # Hier könnte man beliebige Daten zurückgeben
    data = {'value': 'Dies sind die abgerufenen Daten.'}
    return jsonify(data)

# Route für Dateiupload
@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    if file:
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(file_path)
        return f"Datei {file.filename} wurde erfolgreich hochgeladen!"
    return "Fehler beim Hochladen der Datei."

# Route für Dynamischee Formularfelder
@app.route('/submit_dynamic_form', methods=['POST'])
def submit_dynamic_form():
    user_type = request.form['user_type']
    admin_code = request.form.get('admin_code')  # optional, wird nur bei Admin angezeigt
    if user_type == 'admin' and admin_code != '1234':  # Beispielvalidierung
        return "Ungültiger Admin-Code."
    return f"Benutzertyp: {user_type}, Admin-Code: {admin_code}"



"""
Benutzerdefinierte Fehlermeldungen und Fehlerbehandlung
Anstatt den Benutzer mit einer allgemeinen Fehlerseite zu konfrontieren, 
kannst du benutzerdefinierte Fehlerseiten mit detaillierteren Rückmeldungen anzeigen.
"""
@app.errorhandler(404)
def page_not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_server_error(error):
    return render_template('500.html'), 500

@app.route("/420")
def page_420():
    return render_template('420.html'), 420


#Benutzereingaben validieren und zurückmelden
@app.route('/validate_form', methods=['POST'])
def validate_form():
    username = request.form['username']
    email = request.form['email']
    
    if len(username) < 5:
        return "Benutzername muss mindestens 5 Zeichen lang sein!"
    
    if '@' not in email:
        return "Bitte gib eine gültige E-Mail-Adresse ein."
    
    # Weitere Logik wie das Speichern der Daten
    return f"Formular empfangen! Benutzername: {username}, E-Mail: {email}"



if __name__ == '__main__':
    app.run(debug=True)
