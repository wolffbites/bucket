import streamlit as st

# Custom CSS für eine größere und optisch modernere Sidebar
st.markdown("""
    <style>
        /* Sidebar Hintergrundfarbe */
        .css-1d391kg {
            background-color: #34495e;
        }

        /* Links in der Sidebar */
        .css-1v0mbdj a {
            color: #ecf0f1 !important;
            font-size: 20px;  /* Größere Schrift */
            padding: 20px;
            font-weight: 600;
            text-decoration: none;
            border-radius: 8px;
            display: block;
            margin-bottom: 15px; /* Abstand zwischen den Links */
            transition: background-color 0.3s ease, color 0.3s ease, transform 0.3s ease;
        }

        /* Hover-Effekt für Links */
        .css-1v0mbdj a:hover {
            background-color: #3498db;
            color: white;
            transform: scale(1.05);  /* Leichter Zoom-Effekt beim Hover */
        }

        /* Trennlinien zwischen den Sidebar-Elementen */
        .css-1v0mbdj {
            border-bottom: 1px solid #7f8c8d;
        }

        /* Styling für die Titel in der Sidebar */
        .css-1v0mbdj h1, .css-1v0mbdj h2 {
            color: white;
            font-size: 24px;
            font-weight: 700;
            margin-bottom: 20px;
        }

        /* Padding und Abstände innerhalb der Sidebar */
        .css-1v0mbdj {
            padding: 30px 20px;
        }

    </style>
""", unsafe_allow_html=True)

# Sidebar Widgets
st.sidebar.title("Moderne Sidebar")
st.sidebar.header("Navigation")

# Anstatt `st.radio` nutzen wir größere Links als Buttons
page = st.sidebar.selectbox("Wähle eine Seite", ["Home", "Über uns", "Kontakt"])

# Inhalte basierend auf der Auswahl in der Sidebar
# Sidebar mit Buttons für die Navigation
page = st.sidebar.button("Home")
if page:
    st.title("Willkommen auf der Startseite!")
    st.write("Hier sind Informationen über die Startseite.")

page = st.sidebar.button("Über uns")
if page:
    st.title("Über uns")
    st.write("Erfahre mehr über unser Unternehmen.")

page = st.sidebar.button("Kontakt")
if page:
    st.title("Kontakt")
    st.write("Kontaktiere uns hier!")

