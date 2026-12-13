from flask import render_template

def new_route():
    # Logik für die "New"-Route
    return render_template('project/new.html')  # Hier kannst du die entsprechende HTML-Seite zurückgeben.
