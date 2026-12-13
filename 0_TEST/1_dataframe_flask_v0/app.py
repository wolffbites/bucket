from flask import Flask, render_template, request, jsonify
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


@app.route("/")
def index():
    data = load_data()
    connectors = data.get("ConnectorMetadataEntity", [])
    items = data.get("ItemMetadataEntity", [])
    return render_template(
        "metadata_editor.html",
        connectors=connectors,
        items=items,
    )


@app.route("/api/update", methods=["POST"])
def api_update():
    """
    Erwartet JSON:
    {
      "entityType": "ConnectorMetadataEntity" | "ItemMetadataEntity",
      "id": "<Id>",
      "field": "Name" | "Description" | ...,
      "value": "neuer Wert"
    }
    """
    payload = request.get_json(force=True)
    entity_type = payload["entityType"]
    row_id = payload["id"]
    field = payload["field"]
    value = payload["value"]

    data = load_data()
    entities = data.get(entity_type, [])

    # ID suchen und Feld setzen
    for e in entities:
        if e.get("Id") == row_id:
            # Konvertierung für booleans & Zahlen (einfaches Mapping)
            if field in ("IsEnabled", "IsReadOnly"):
                e[field] = value.lower() in ("1", "true", "yes", "on")
            elif field == "PollingIntervalMilliseconds":
                try:
                    e[field] = int(value)
                except ValueError:
                    e[field] = 0
            else:
                e[field] = value
            break

    save_data(data)
    return jsonify({"status": "ok"})
    

if __name__ == "__main__":
    app.run(debug=True)
