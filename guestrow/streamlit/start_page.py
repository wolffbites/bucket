import streamlit as st

st.title("Hauptbereich")
st.write("Dies ist der Hauptbereich der App.")


col1, col2 = st.columns(2)
with col1:
    st.header("Spalte 1")
    st.write("Inhalt der ersten Spalte.")
with col2:
    st.header("Spalte 2")
    st.write("Inhalt der zweiten Spalte.")


with st.expander("Mehr Informationen"):
    st.write("Hier sind weitere Details, die du nach Bedarf einsehen kannst.")

tab1, tab2 = st.tabs(["Tab 1", "Tab 2"])
with tab1:
    st.write("Dies ist Tab 1.")
with tab2:
    st.write("Dies ist Tab 2.")

with st.form("my_form"):
    name = st.text_input("Name")
    age = st.number_input("Alter")
    submit_button = st.form_submit_button("Absenden")

if submit_button:
    st.write(f"Name: {name}, Alter: {age}")


container = st.container()
with container:
    st.write("Dies ist ein Container. Widgets innerhalb des Containers sind flexibel und können später geändert werden.")


st.markdown("### Das ist eine Überschrift in Markdown")
st.markdown("**Fetter Text** und *kursiver Text*.")

st.components.v1.html("<h1>Dies ist HTML</h1>")


st.slider("Wähle eine Zahl", 0, 100, 25)
st.selectbox("Wähle eine Farbe", ["Rot", "Blau", "Grün"])



uploaded_file = st.file_uploader("Lade eine Datei hoch")
if uploaded_file is not None:
    st.write(f"Datei {uploaded_file.name} wurde hochgeladen.")
