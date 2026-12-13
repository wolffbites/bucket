import streamlit as st
import pandas as pd
import config
import translations

# Setze das Layout auf "wide", um die App breiter darzustellen
st.set_page_config(page_title="DataFrame Anzeige", page_icon=":guardsman:", layout="wide")


"""

# Beispiel DataFrame
dfe = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Alter': [25, 30, 35]
})

# Interaktiver Editor für DataFrame
edited_df = st.data_editor(dfe, num_rows="dynamic")

# Zeigt den bearbeiteten DataFrame an
st.write(edited_df)

"""

# Beispiel für ein Dictionary mit DataFrames
data_dict = translations.merge_dfs_trans(config.paths, config.trans_keys_config)
# Dropdown-Menü, um den DataFrame auszuwählen
df_key = st.selectbox("Wähle einen DataFrame aus", options=list(data_dict.keys()))
  




    # Zeige den ausgewählten DataFrame an
st.write(f"Anzeige des DataFrames: {df_key}")
df = data_dict[df_key]
st.dataframe(df)

    # Button für jede Spalte, um Zeilen mit 0 zu filtern
st.subheader(f"Filtere Zeilen mit 0 in den Spalten von {df_key}")

    # Anzahl der Spalten für die Buttons (mit Flexibilität)
num_columns = len(df.columns)
cols = st.columns(num_columns)

    # Gehe durch jede Spalte und erstelle einen Button in den jeweiligen Spalten
for i, column in enumerate(df.columns):
    with cols[i]:
        if st.button(f"Zeige Zeilen mit 0 in Spalte '{column}'"):
            # Filtere DataFrame, um nur Zeilen mit 0 in der aktuellen Spalte zu zeigen
            filtered_df = df[df[column] == 0]
            st.write(f"Gefilterte Zeilen in Spalte '{column}':")
            st.dataframe(filtered_df)
