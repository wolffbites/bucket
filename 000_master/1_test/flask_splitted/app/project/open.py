from flask import render_template

def open_route():
    # Logik für die "Open"-Route
    return render_template('project/open.html')  # Hier kannst du die entsprechende HTML-Seite zurückgeben.
