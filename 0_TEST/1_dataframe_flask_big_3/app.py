from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import json
from pathlib import Path
from datetime import datetime

app = Flask(__name__)
app.secret_key = "temp-metadata-editor-2026"

JSON_PATH = Path("/home/wolff/Dokumente/VSCode_trusted/Flask/0_TEST/1_dataframe_flask_big_3/data.json")
PAGE_SIZES = [10, 25, 50, 100, 250, 500, 1000]


def load_data():
    if not JSON_PATH.exists():
        return {"ConnectorMetadataEntity": [], "ItemMetadataEntity": []}
    with JSON_PATH.open(encoding="utf-8") as f:
        return json.load(f)


def save_data(data):
    with JSON_PATH.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def find_by_id(collection, id_):
    for idx, it in enumerate(collection):
        if it.get("Id") == id_:
            return idx, it
    return None, None


@app.route("/", methods=["GET"])
def index():
    entity_type = request.args.get("type", "connectors")
    search_term = request.args.get("search", "").strip()
    page_size = int(request.args.get("page_size", 50))
    page_size = max(10, min(page_size, 1000))
    page = int(request.args.get("page", 1))
    page = max(1, page)

    data = load_data()

    if entity_type == "connectors":
        all_items = data.get("ConnectorMetadataEntity", [])
        search_fields = ["Name", "AdapterTypeName"]
    else:
        all_items = data.get("ItemMetadataEntity", [])
        search_fields = ["ConnectorId", "FullName", "DataTypeName"]

    if search_term:
        st = search_term.lower()

        def matches(it):
            return any(
                (str(it.get(f, "")) or "").lower().find(st) >= 0
                for f in search_fields
            )

        filtered = [it for it in all_items if matches(it)]
    else:
        filtered = all_items

    total_items = len(filtered)

    # nur für initialen Server‑Render, JS holt weitere Seiten über /api/data
    start = (page - 1) * page_size
    end = start + page_size
    items_page = filtered[start:end]

    table_info = {
        "connectors": {
            "count": len(data.get("ConnectorMetadataEntity", [])),
            "name": "Connectors",
        },
        "items": {
            "count": len(data.get("ItemMetadataEntity", [])),
            "name": "Items",
        },
    }

    return render_template(
        "editor.html",
        entity_type=entity_type,
        items=items_page,
        total_items=total_items,
        current_page=page,
        page_size=page_size,
        page_sizes=PAGE_SIZES,
        search_term=search_term,
        table_info=table_info,
    )


@app.route("/api/data/<entity_type>")
def api_data(entity_type):
    page = int(request.args.get("page", 1))
    page_size = int(request.args.get("size", 50))
    search_term = request.args.get("search", "").strip()
    page_size = max(10, min(page_size, 1000))
    page = max(1, page)

    data = load_data()

    if entity_type == "connectors":
        all_items = data.get("ConnectorMetadataEntity", [])
        search_fields = ["Name", "AdapterTypeName"]
    else:
        all_items = data.get("ItemMetadataEntity", [])
        search_fields = ["ConnectorId", "FullName", "DataTypeName"]

    if search_term:
        st = search_term.lower()

        def matches(it):
            return any(
                (str(it.get(f, "")) or "").lower().find(st) >= 0
                for f in search_fields
            )

        filtered = [it for it in all_items if matches(it)]
    else:
        filtered = all_items

    start = (page - 1) * page_size
    end = start + page_size
    page_items = filtered[start:end]
    has_more = len(page_items) == page_size and end < len(filtered)

    if entity_type == "connectors":
        rows = [
            {
                "id": it.get("Id", ""),
                "name": it.get("Name", ""),
                "adapter": it.get("AdapterTypeName", ""),
                "enabled": bool(it.get("IsEnabled", False)),
                "readonly": bool(it.get("IsReadOnly", False)),
                "poll": it.get("PollingIntervalMilliseconds", 0),
                "full": it,
            }
            for it in page_items
        ]
    else:
        rows = [
            {
                "id": it.get("Id", ""),
                "connector_id": it.get("ConnectorId", ""),
                "full_name": it.get("FullName", ""),
                "data_type": it.get("DataTypeName", ""),
                "full": it,
            }
            for it in page_items
        ]

    return jsonify({"data": rows, "page": page, "has_more": has_more})


@app.route("/edit/connector/<conn_id>", methods=["GET", "POST"])
def edit_connector(conn_id):
    data = load_data()
    connectors = data.get("ConnectorMetadataEntity", [])
    idx, connector = find_by_id(connectors, conn_id)

    if connector is None:
        flash("❌ Connector nicht gefunden!", "error")
        return redirect(url_for("index"))

    if request.method == "POST":
        connector["Name"] = request.form["name"]
        connector["AdapterTypeName"] = request.form["adapter_type_name"]
        connector["IsEnabled"] = bool(request.form.get("is_enabled"))
        connector["IsReadOnly"] = bool(request.form.get("is_readonly"))
        connector["Description"] = request.form.get("description", "")
        connector["PollingIntervalMilliseconds"] = int(
            request.form.get("polling_interval_ms", 0)
        )
        connector["Configuration"] = request.form.get("configuration", "")
        connector["MetadataChangedTimeUtc"] = datetime.utcnow().isoformat() + "Z"

        connectors[idx] = connector
        data["ConnectorMetadataEntity"] = connectors
        save_data(data)

        flash("✅ Connector gespeichert!", "success")
        return redirect(url_for("index", type="connectors"))

    edit_connector_tuple = (
        connector.get("Id", ""),
        connector.get("Name", ""),
        connector.get("AdapterTypeName", ""),
        int(bool(connector.get("IsEnabled", False))),
        int(bool(connector.get("IsReadOnly", False))),
        connector.get("Description", ""),
        connector.get("PollingIntervalMilliseconds", 0),
        connector.get("Configuration", ""),
        connector.get("MetadataChangedTimeUtc", ""),
    )

    table_info = {
        "connectors": {"count": len(connectors), "name": "Connectors"},
        "items": {
            "count": len(data.get("ItemMetadataEntity", [])),
            "name": "Items",
        },
    }

    return render_template(
        "editor.html",
        edit_mode="connector",
        edit_connector=edit_connector_tuple,
        table_info=table_info,
    )


@app.route("/edit/item/<item_id>", methods=["GET", "POST"])
def edit_item(item_id):
    data = load_data()
    items = data.get("ItemMetadataEntity", [])
    idx, item = find_by_id(items, item_id)

    if item is None:
        flash("❌ Item nicht gefunden!", "error")
        return redirect(url_for("index"))

    if request.method == "POST":
        item["ConnectorId"] = request.form["connector_id"]
        item["FullName"] = request.form["full_name"]
        item["DataTypeName"] = request.form["data_type_name"]
        item["Description"] = request.form.get("description", "")
        item["Configuration"] = request.form.get("configuration", "")
        item["MetadataChangedTimeUtc"] = datetime.utcnow().isoformat() + "Z"

        items[idx] = item
        data["ItemMetadataEntity"] = items
        save_data(data)

        flash("✅ Item gespeichert!", "success")
        return redirect(url_for("index", type="items"))

    edit_item_tuple = (
        item.get("Id", ""),
        item.get("ConnectorId", ""),
        item.get("FullName", ""),
        item.get("DataTypeName", ""),
        item.get("Configuration", ""),
        item.get("Description", ""),
        item.get("MetadataChangedTimeUtc", ""),
    )

    table_info = {
        "connectors": {
            "count": len(data.get("ConnectorMetadataEntity", [])),
            "name": "Connectors",
        },
        "items": {"count": len(items), "name": "Items"},
    }

    return render_template(
        "editor.html",
        edit_mode="item",
        edit_item=edit_item_tuple,
        table_info=table_info,
    )


if __name__ == "__main__":
    app.run(debug=True, port=13666)
