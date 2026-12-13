from flask import Blueprint, render_template

# Erstelle ein Blueprint für ANIMATED_BACKGROUND_1
animated_background_1_route = Blueprint('ui_templates/animated_background_1', __name__, template_folder='app/templates',    # Muss angegeben werden, weil templates nicht  auf der Selben ebene wie app.py liegt, sondern in dem Ordner app
                            static_folder='app/static')

# Route für ANIMATED_BACKGROUND_1
@animated_background_1_route.route('/ui_templates/animated_background_1')
def animated_background_1():
    return render_template('ui_templates/animated_background_1.html')

# Erstelle ein Blueprint für ANIMATED_BACKGROUND_2
animated_background_2_route = Blueprint('ui_templates/animated_background_2', __name__, template_folder='app/templates',    # Muss angegeben werden, weil templates nicht  auf der Selben ebene wie app.py liegt, sondern in dem Ordner app
                            static_folder='app/static')

# Route für ANIMATED_BACKGROUND_2
@animated_background_2_route.route('/ui_templates/animated_background_2')
def animated_background_2():
    return render_template('ui_templates/animated_background_2.html')

# Erstelle ein Blueprint für BASE_BACKGROUND
base_background_route = Blueprint('ui_templates/base_background', __name__, template_folder='app/templates',    # Muss angegeben werden, weil templates nicht  auf der Selben ebene wie app.py liegt, sondern in dem Ordner app
                            static_folder='app/static')

# Route für BASE_BACKGROUND
@base_background_route.route('/ui_templates/base_background')
def base_background():
    return render_template('ui_templates/base_background.html')

# Erstelle ein Blueprint für GIF_BACKGROUND
gif_background_route = Blueprint('ui_templates/gif_background', __name__, template_folder='app/templates',    # Muss angegeben werden, weil templates nicht  auf der Selben ebene wie app.py liegt, sondern in dem Ordner app
                            static_folder='app/static')

# Route für GIF_BACKGROUND
@gif_background_route.route('/ui_templates/gif_background')
def gif_background():
    return render_template('ui_templates/gif_background.html')

# Erstelle ein Blueprint für STATIC_BACKGROUND
static_background_route = Blueprint('ui_templates/static_background', __name__, template_folder='app/templates',    # Muss angegeben werden, weil templates nicht  auf der Selben ebene wie app.py liegt, sondern in dem Ordner app
                            static_folder='app/static')

# Route für STATIC_BACKGROUND
@static_background_route.route('/ui_templates/static_background')
def base_background():
    return render_template('ui_templates/static_background.html')
