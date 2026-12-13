import streamlit as st

# CSS für benutzerdefiniertes Styling
css = """
    <style>
        :root {
            --background-color: #ffffff;
            --text-color: #000000;
            --navbar-background: #000000;
            --navbar-text: #ffffff;
            --navbar-hover: #555555;
        }

        body {
            font-family: Arial, sans-serif;
            margin: 0;
            padding: 0;
            background-color: var(--background-color);
            color: var(--text-color);
            transition: background-color 0.3s, color 0.3s;
        }

        .navbar {
            background-color: var(--navbar-background);
            display: flex;
            align-items: center;
            padding: 5px; /* Minimales Padding */
            position: fixed;
            top: 0; /* oder bottom: 0; für unten */
            width: 100%;
            box-sizing: border-box; /* Box-Sizing hinzufügen */
            border-radius: 10px 10px 0 0; /* Abgerundete Ecken oben */
        }

        .navbar-left {
            display: flex;
            align-items: center;
        }

        .navbar-left a {
            color: var(--navbar-text);
            text-align: center;
            padding: 5px; /* Minimales Padding */
            text-decoration: none;
            position: relative;
            transition: all 0.3s; /* Sanfter Übergang */
            display: flex;
            flex-direction: column;
            align-items: center;
        }

        .navbar-left a:hover {
            background-color: var(--navbar-hover);
            transform: scale(1.2); /* Vergrößern beim Hover */
            border-radius: 10px; /* Abgerundete Ecken beim Hover */
        }

        .navbar-left a span {
            display: none; /* Standardmäßig versteckt */
            font-size: 12px; /* Kleinere Schriftgröße */
            margin-top: 5px; /* Abstand zwischen Icon und Text */

        }

        .navbar-left a:hover span {
            display: block; /* Text beim Hover anzeigen */
        }

        .dropdown {
            position: relative;
        }

        .dropdown-content {
            display: none;
            position: absolute;
            background-color: var(--navbar-background);
            min-width: 160px;
            z-index: 1;
            flex-direction: column;            
            border-radius: 5px; /* Abgerundete Ecken für Dropdown */
        }

        .dropdown:hover .dropdown-content {
            display: flex;
        }

        .dropdown-content a {
            color: var(--navbar-text);
            padding: 10px;
            text-decoration: none;
            text-align: left;
            border-radius: 5px; /* Abgerundete Ecken für Dropdown-Links */
        }

        .dropdown-content a:hover {
            background-color: var(--navbar-hover);
        }

        .navbar-center {
            flex-grow: 1; /* Flexibler Raum */
        }

        .navbar-right {
            display: flex;
            align-items: center;
            margin-left: auto; /* Andocken am rechten Rand */
        }

        .navbar-right .icon {
            color: var(--navbar-text);
            padding: 5px; /* Minimales Padding */
            cursor: pointer;
            text-decoration: none;
            transition: all 0.3s; /* Sanfter Übergang */
            display: flex;
            flex-direction: column;
            align-items: center;
            }

        .navbar-right .icon:hover {
            background-color: var(--navbar-hover);
            transform: scale(1.2); /* Vergrößern beim Hover */
            border-radius: 10px; /* Abgerundete Ecken beim Hover */
        }


        .navbar-right .icon span {
            display: none; /* Standardmäßig versteckt */
            font-size: 12px; /* Kleinere Schriftgröße */
            margin-top: 5px; /* Abstand zwischen Icon und Text */
        }

        .navbar-right .icon:hover span {
            display: block; /* Text beim Hover anzeigen */
            }

        .content {
            margin-bottom: 50px; /* Platz für die Taskleiste */
            padding: 20px;
        }
    </style>
"""

# HTML-Code
html_code = """

    <div class="navbar">
        <div class="navbar-left">
            <a href="/">Home</a>
            <div class="dropdown">
                <a href="#">Projekt</a>
                <div class="dropdown-content">
                    <a href="/projekt/neu">Neu</a>
                    <a href="/projekt/öffnen">Öffnen</a>
                    <a href="/projekt/duplizieren">Duplizieren</a>
                </div>
            </div>
            <a href="/translations">Translations</a>
        </div>

        <div class="navbar-center"></div> <!-- Flexibler Raum -->

        <div class="navbar-right">
            <a href="/einstellungen" class="icon"><i class="fas fa-cog"></i></a>
            <a href="#" class="icon" id="darkModeToggle">
                <i class="fas fa-sun" id="darkModeIcon"></i>
            </a>
            <a href="/test" class="icon"><i class="fas fa-bus" style="color: green;"></i></a>
        </div>
    </div>

    <div class="content">
        {% block content %}{% endblock %}
    </div>

    <script>
        // Überprüfen, ob der Dunkelmodus im localStorage gespeichert ist
        const darkMode = localStorage.getItem('darkMode') === 'true';

        // Dunkelmodus aktivieren, wenn gespeichert
        // Die Anwendung startet mit diesen Einstellungen
        if (darkMode) {
            document.documentElement.style.setProperty('--background-color', '#000000');
            document.documentElement.style.setProperty('--text-color', '#ffffff');
            document.documentElement.style.setProperty('--navbar-background', '#8A2BE2');
            document.documentElement.style.setProperty('--navbar-hover', '#8470FF');
            document.getElementById('darkModeIcon').classList.remove('fa-sun');
            document.getElementById('darkModeIcon').classList.add('fa-moon');
        }

        // Event Listener für den Dunkelmodus-Umschalter
        document.getElementById('darkModeToggle').addEventListener('click', () => {
            const isDarkMode = localStorage.getItem('darkMode') === 'true';
            if (isDarkMode) {
                // Dunkelmodus deaktivieren
                localStorage.setItem('darkMode', 'false');
                document.documentElement.style.setProperty('--background-color', '#ffffff');
                document.documentElement.style.setProperty('--text-color', '#000000');
                document.documentElement.style.setProperty('--navbar-background', '#333333');
                document.documentElement.style.setProperty('--navbar-hover', '#555555');
                document.getElementById('darkModeIcon').classList.remove('fa-moon');
                document.getElementById('darkModeIcon').classList.add('fa-sun');
            } else {
                // Dunkelmodus aktivieren
                localStorage.setItem('darkMode', 'true');
                document.documentElement.style.setProperty('--background-color', '#000000');
                document.documentElement.style.setProperty('--text-color', '#ffffff');
                document.documentElement.style.setProperty('--navbar-background', '#444444');
                document.documentElement.style.setProperty('--navbar-hover', '#666666');
                document.getElementById('darkModeIcon').classList.remove('fa-sun');
                document.getElementById('darkModeIcon').classList.add('fa-moon');
            }
        });
    </script>

"""

# CSS und HTML zusammen einfügen
st.markdown(css, unsafe_allow_html=True)
st.markdown(html_code, unsafe_allow_html=True)
