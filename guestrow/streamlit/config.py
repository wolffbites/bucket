paths = {
    "CounterReading":{
        "trans_keys": "..\\Schulz.Psx.CounterReading.Api\\CounterReading.Configuration.Translations.json",
        "trans_config": "..\\Schulz.Psx.CounterReading.Api\\CounterReading.Configuration.EmsItemValuesChanged.json"
    },
    "Feeding":{
        "trans_keys": "..\\Schulz.Psx.Feeding.Api\\Feeding.Configuration.Translations1.json",
        "trans_config": "..\\Schulz.Psx.Feeding.Api\\Feeding.Configuration.EmsItemValuesChanged.json"
    },
    "Measurement":{
        "trans_keys": "..\\Schulz.Psx.MeasurementData.Api\\MeasurementData.Configuration.Translations.json",
        "trans_config": "..\\Schulz.Psx.MeasurementData.Api\\MeasurementData.Configuration.ValuesChanged.json"
    },
    "Parameter":{
        "trans_keys": "..\\Schulz.Psx.PlantParameter.Api\\PlantParameter.Configuration.Translations.json",
        "trans_config": "..\\Schulz.Psx.PlantParameter.Api\\PlantParameter.Configuration.Parameters.json"
    },
    "Error":{
        "trans_keys": "..\\Schulz.Psx.Protocol.ErrorMessage.Api\\ErrorMessage.Configuration.Translations.json",
        "trans_config": "..\\Schulz.Psx.Protocol.ErrorMessage.Api\\ErrorMessage.Configuration.EmsItemValuesChanged.json"
    },
    "Operating":{
        "trans_keys": "..\\Schulz.Psx.Protocol.OperatingData.Api\\OperatingData.Configuration.Translations.json",
        "trans_config": "..\\Schulz.Psx.Protocol.OperatingData.Api\\OperatingData.Configuration.EmsItemValuesChanged.json"
    }
}



trans_keys_config = [# CounterReading
                     "equipmentTranslationId", "counterTranslationId",
                     # Feeding
                     "sourceTranslationId", "translationId",
                     # Measurement
                     "NameTranslationId", "TranslationId",
                     # Parameter
                     "TranslationId", "translationId",
                     # Error
                     "LevelTranslationId", "MessageTranslationId", "EquipmentTranslationId",
                     # Operating
                     "MessageOnTranslationId", "MessageOffTranslationId","EquipmentTranslationId"
                     ]


import streamlit as st
from streamlit_option_menu import option_menu
# Importiere die Seiten/Module
import tutorial_page
import daten_page
import reviews_page
import hosts_page
import fazit
import map_page
import widgets




from st_on_hover_tabs import on_hover_tabs
import streamlit as st
st.set_page_config(layout="wide")




# Funktion zum Erstellen von Seiten
def home_page():
    st.title("Home")
    st.write("Willkommen auf der Startseite!")

def project_page():
    st.title("Project")
    st.write("Hier geht es um das Projekt.")

def settings_page():
    st.title("Settings")
    st.write("Hier sind die Einstellungen.")




st.header("Custom tab component for on-hover navigation bar")
st.markdown('<style>' + open('./style.css').read() + '</style>', unsafe_allow_html=True)

pages = {
    "1. Streamlit": tutorial_page,
    "2. Widgets": widgets,
    "2. Daten": daten_page,
    "3. Map": map_page,
    "4. Hosts": hosts_page,
    "5. Reviews": reviews_page,
    "6. Fazit": fazit,
}

with st.sidebar:
        tabs = on_hover_tabs(tabName=['Home', 'Project', 'Settings', "Translations", "Analyzer", "Search", "Cloud", "Test", "test", "test", "info", "warning", "edit", "error"], 
                             iconName=['home', 'folder', 'settings', "translate", "check", "search", "cloud", "hub", "shop", "linkedin", "info", "warning", "edit", "error"],
                             styles = {'navtab': {'background-color':'#111',
                                                  'color': '#818181',
                                                  'font-size': '18px',
                                                  'transition': '.3s',
                                                  'white-space': 'nowrap',
                                                  'text-transform': 'uppercase'},
                                       'tabStyle': {':hover :hover': {'color': 'red',
                                                                      'cursor': 'pointer'}},
                                       'tabStyle' : {'list-style-type': 'none',
                                                     'margin-bottom': '30px',
                                                     'padding-left': '30px'},
                                       'iconStyle':{'position':'fixed',
                                                    'left':'7.5px',
                                                    'text-align': 'left'},
                                       },
                             key="1")
        

# Wenn ein Tab ausgewählt wird, die entsprechende Seite laden
page = st.sidebar.radio("Wählen Sie eine Seite:", options=list(pages.keys()))

# Zeige die ausgewählte Seite an
pages[page]()