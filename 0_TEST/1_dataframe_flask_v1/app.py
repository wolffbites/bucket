from flask import Flask, render_template, request, redirect, url_for
import json
from pathlib import Path

app = Flask(__name__)
DATA_FILE = Path("data.json")


def load_data():
    with DATA_FILE.open(encoding="utf-8") as f:
        return json.load(f)


def save_data(data):
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


@app.route("/", methods=["GET"])
def index():
    data = load_data()
    connectors = data.get("ConnectorMetadataEntity", [])
    items = data.get("ItemMetadataEntity", [])
    return render_template("metadata_editor.html", connectors=connectors, items=items)


@app.route("/save", methods=["POST"])
def save_metadata():
    form = request.form

    # Hilfsfunktion, um die Felder aus dem flachen form-Dict zu ziehen
    def parse_group(prefix):
        """
        prefix: 'connectors' oder 'items'
        erwartet Keys wie 'connectors[0][Name]'
        """
        result = {}
        for full_key, value in form.items():
            if not full_key.startswith(prefix + "["):
                continue
            # Beispiel: "connectors[0][Name]" -> index_str="0", field="Name"
            inside = full_key[len(prefix) + 1:]  # "0][Name]"
            index_str, field_part = inside.split("][")
            index = int(index_str)
            field = field_part[:-1]  # "Name" (letzte ']' entfernen)

            result.setdefault(index, {})[field] = value
        # sortiert nach index, in Liste umwandeln
        return [result[i] for i in sorted(result.keys())]

    connectors_list = parse_group("connectors")
    items_list = parse_group("items")

    # Checkboxes: explizit setzen
    # form enthält z.B. "connectors[0][IsEnabled]" nur, wenn angehakt
    for idx, connector in enumerate(connectors_list):
        key_enabled = f"connectors[{idx}][IsEnabled]"
        key_readonly = f"connectors[{idx}][IsReadOnly]"

        connector["IsEnabled"] = key_enabled in form
        connector["IsReadOnly"] = key_readonly in form

        # Typ-Konvertierung
        if "PollingIntervalMilliseconds" in connector:
            try:
                connector["PollingIntervalMilliseconds"] = int(connector["PollingIntervalMilliseconds"])
            except ValueError:
                connector["PollingIntervalMilliseconds"] = 0

    # Items brauchen aktuell nur Strings, optional weitere Typen konvertieren

    data = {
        "ConnectorMetadataEntity": connectors_list,
        "ItemMetadataEntity": items_list,
    }
    save_data(data)

    # zurück auf die Startseite
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True, port=5013)