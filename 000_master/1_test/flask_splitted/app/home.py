from flask import render_template

def home_route():
    # Hier kannst du spezifische Logik für die Home-Seite einfügen, falls nötig
    return render_template('home.html')
