from flask import render_template

def duplicate_route():
    # Logik für die "Duplicate"-Route
    return render_template('project/duplicate.html')  # Hier kannst du die entsprechende HTML-Seite zurückgeben.
