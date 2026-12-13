import streamlit as st

# Set up the page layout and config
st.set_page_config(layout="wide")

# Header für deine App
st.header("Custom Tab Component with Dropdown Navigation Bar")

# Sidebar mit Dropdown-Menüs für Tabs und Subtabs
with st.sidebar:
    # Dropdown-Menü für Haupt-Tabs
    main_tabs = st.selectbox(
        "Wählen Sie einen Haupttab",
        ['Home', 'Project', 'Settings', 'Folder', 'Analyzer', 'Test', 'Search']
    )
    
    # Untertabs, abhängig vom ausgewählten Haupttab
    if main_tabs == 'Folder':
        folder_subtab = st.selectbox("Wählen Sie einen Untertab für Folder", ("Neu", "Öffnen", "Duplizieren"))
        if folder_subtab == "Neu":
            st.write("Neuer Ordner erstellt!")
        elif folder_subtab == "Öffnen":
            st.write("Ordner geöffnet!")
        elif folder_subtab == "Duplizieren":
            st.write("Ordner dupliziert!")
    
    elif main_tabs == 'Analyzer':
        analyzer_subtab = st.selectbox("Wählen Sie einen Untertab für Analyzer", ("Tab 1", "Tab 2"))
        if analyzer_subtab == "Tab 1":
            st.write("Analyzer Tab 1 ausgewählt!")
        elif analyzer_subtab == "Tab 2":
            st.write("Analyzer Tab 2 ausgewählt!")

# Haupttab-Inhalte außerhalb der Sidebar
if main_tabs == "Home":
    st.write("Willkommen auf der Startseite!")

elif main_tabs == "Project":
    st.write("Dies ist die Projekt-Seite!")

elif main_tabs == "Settings":
    st.write("Einstellungen Seite!")

elif main_tabs == "Test":
    st.write("Dies ist ein Test!")

elif main_tabs == "Search":
    st.write("Suchseite")
