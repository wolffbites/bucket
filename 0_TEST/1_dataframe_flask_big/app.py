from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import json
import sqlite3
import os
from pathlib import Path
from datetime import datetime
import uuid

app = Flask(__name__)
app.secret_key = "temp-metadata-editor-2026"

DB_PATH = Path("temp_metadata.db")
JSON_PATH = Path("data.json")
PAGE_SIZES = [10, 25, 50, 100, 250, 500, 1000]


def init_db():
    """Erstellt/leert DB und migriert JSON"""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    # Connector-Tabelle
    c.execute('''CREATE TABLE IF NOT EXISTS connectors (
        id TEXT PRIMARY KEY,
        name TEXT,
        adapter_type_name TEXT,
        is_enabled INTEGER,
        is_readonly INTEGER,
        description TEXT,
        polling_interval_ms INTEGER,
        configuration TEXT,
        metadata_changed_utc TEXT
    )''')
    
    # Item-Tabelle  
    c.execute('''CREATE TABLE IF NOT EXISTS items (
        id TEXT PRIMARY KEY,
        connector_id TEXT,
        full_name TEXT,
        data_type_name TEXT,
        configuration TEXT,
        description TEXT DEFAULT '',
        metadata_changed_utc TEXT
    )''')
    
    # Bestehende Daten löschen
    c.execute("DELETE FROM connectors")
    c.execute("DELETE FROM items")
    
    # JSON migrieren (mit KeyError-Schutz)
    if JSON_PATH.exists():
        print("📥 Migriere JSON...")
        with JSON_PATH.open(encoding="utf-8") as f:
            data = json.load(f)
        
        # Connectors importieren
        connectors_count = 0
        for conn_data in data.get("ConnectorMetadataEntity", []):
            c.execute('''INSERT OR REPLACE INTO connectors VALUES 
                (?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                (conn_data.get("Id", ""),
                 conn_data.get("Name", ""),
                 conn_data.get("AdapterTypeName", ""),
                 int(conn_data.get("IsEnabled", False)),
                 int(conn_data.get("IsReadOnly", False)),
                 conn_data.get("Description", ""),
                 int(conn_data.get("PollingIntervalMilliseconds", 0)),
                 conn_data.get("Configuration", ""),
                 conn_data.get("MetadataChangedTimeUtc", "")))
            connectors_count += 1
        
        # Items importieren (mit .get() für fehlende Felder)
        items_count = 0
        for item_data in data.get("ItemMetadataEntity", []):
            c.execute('''INSERT OR REPLACE INTO items VALUES 
                (?, ?, ?, ?, ?, ?, ?)''',
                (item_data.get("Id", ""),
                 item_data.get("ConnectorId", ""),
                 item_data.get("FullName", ""),
                 item_data.get("DataTypeName", ""),
                 item_data.get("Configuration", ""),
                 item_data.get("Description", ""),  # ← KeyError behoben!
                 item_data.get("MetadataChangedTimeUtc", "")))
            items_count += 1
        
        conn.commit()
        print(f"✅ Migration abgeschlossen: {connectors_count} Connectors, {items_count} Items")
    else:
        print("⚠️  Keine data.json gefunden!")
    
    conn.close()

def export_to_json():
    """Exportiert DB zurück zu JSON"""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    # Connectors
    connectors = []
    c.execute("SELECT * FROM connectors")
    for row in c.fetchall():
        connectors.append({
            "Id": row[0], "Name": row[1], "AdapterTypeName": row[2],
            "IsEnabled": bool(row[3]), "IsReadOnly": bool(row[4]),
            "Description": row[5], "PollingIntervalMilliseconds": row[6],
            "Configuration": row[7], "MetadataChangedTimeUtc": row[8]
        })
    
    # Items
    items = []
    c.execute("SELECT * FROM items")
    for row in c.fetchall():
        items.append({
            "Id": row[0], "ConnectorId": row[1], "FullName": row[2],
            "DataTypeName": row[3], "Configuration": row[4],
            "Description": row[5], "MetadataChangedTimeUtc": row[6]
        })
    
    result = {
        "ConnectorMetadataEntity": connectors,
        "ItemMetadataEntity": items
    }
    
    conn.close()
    
    # Zurück zu JSON schreiben
    with JSON_PATH.open("w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

def get_table_count(table_name):
    """Hilfsfunktion für Tab-Counts"""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute(f"SELECT COUNT(*) FROM {table_name}")
    count = c.fetchone()[0]
    conn.close()
    return count


@app.route("/", methods=["GET", "POST"])
def index():
    entity_type = request.args.get("type", "connectors")
    
    if request.method == "POST":
        page_size = int(request.form.get("page_size", 50))
        search_term = request.form.get("search", "").strip()
        page = int(request.form.get("page", 1))
    else:
        page_size = 50
        search_term = ""
        page = 1
    
    page_size = max(10, min(page_size, 1000))
    page = max(1, page)
    
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    if entity_type == "connectors":
        table_name = "connectors"
        search_columns = ["name", "adapter_type_name"]
        order_column = "name"
    else:
        table_name = "items"
        search_columns = ["connector_id", "full_name", "data_type_name"]
        order_column = "full_name"
    
    # WHERE-Klausel + Parameter bauen
    params = []
    if search_term:
        conditions = [f"{col} LIKE ?" for col in search_columns]
        where_clause = "WHERE " + " OR ".join(conditions)
        params = [f"%{search_term}%"] * len(search_columns)
    else:
        where_clause = ""
    
    # COUNT Query
    count_query = f"SELECT COUNT(*) FROM {table_name} {where_clause}"
    c.execute(count_query, params)
    total_items = c.fetchone()[0]
    
    # SELECT Query mit Pagination
    offset = (page - 1) * page_size
    select_query = f"SELECT * FROM {table_name} {where_clause} ORDER BY {order_column} LIMIT ? OFFSET ?"
    c.execute(select_query, params + [page_size, offset])
    items_page = c.fetchall()
    
    conn.close()
    
    total_pages = (total_items + page_size - 1) // page_size
    first_item = (page - 1) * page_size + 1
    last_item = min(page * page_size, total_items)
    
    return render_template("editor.html",
        entity_type=entity_type,
        items=items_page,
        total_items=total_items,
        total_pages=total_pages,
        current_page=page,
        page_size=page_size,
        page_sizes=PAGE_SIZES,
        search_term=search_term,
        first_item=first_item,
        last_item=last_item,
        table_info={
            "connectors": {"count": get_table_count("connectors"), "name": "Connectors"},
            "items": {"count": get_table_count("items"), "name": "Items"}
        })

@app.route("/api/data/<entity_type>")
def api_data(entity_type):
    page = int(request.args.get("page", 1))
    page_size = int(request.args.get("size", 50))
    search_term = request.args.get("search", "").strip()
    
    print(f"🔍 API: {entity_type}, page={page}, size={page_size}, search='{search_term}'")  # DEBUG
    
    page_size = max(10, min(page_size, 1000))
    page = max(1, page)
    
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    if entity_type == "connectors":
        table_name = "connectors"
        search_columns = ["name", "adapter_type_name"]
        order_column = "name"
    else:
        table_name = "items"
        search_columns = ["connector_id", "full_name", "data_type_name"]
        order_column = "full_name"
    
    params = []
    where_clause = ""
    if search_term:
        conditions = [f"{col} LIKE ?" for col in search_columns]
        where_clause = "WHERE " + " OR ".join(conditions)
        params = [f"%{search_term}%"] * len(search_columns)
    
    offset = (page - 1) * page_size
    query = f"SELECT * FROM {table_name} {where_clause} ORDER BY {order_column} LIMIT ? OFFSET ?"
    c.execute(query, params + [page_size, offset])
    rows = c.fetchall()
    
    # ✅ KORREKT: has_more = True wenn genau page_size Rows zurückgekommen sind
    has_more = len(rows) == page_size
    
    print(f"📊 Rows: {len(rows)}, has_more: {has_more}")  # DEBUG
    
    conn.close()
    return jsonify({"data": rows, "page": page, "has_more": has_more})


@app.route("/edit/connector/<conn_id>", methods=["GET", "POST"])
def edit_connector(conn_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    if request.method == "POST":
        c.execute('''UPDATE connectors SET
            name = ?, adapter_type_name = ?, is_enabled = ?, is_readonly = ?,
            description = ?, polling_interval_ms = ?, configuration = ?,
            metadata_changed_utc = ?
            WHERE id = ?''',
            (request.form["name"], request.form["adapter_type_name"],
             int(bool(request.form.get("is_enabled"))),
             int(bool(request.form.get("is_readonly"))),
             request.form["description"],
             int(request.form.get("polling_interval_ms", 0)),
             request.form["configuration"],
             datetime.utcnow().isoformat() + "Z",
             conn_id))
        conn.commit()
        flash("✅ Connector gespeichert!", "success")
        conn.close()
        return redirect(url_for("index"))
    
    c.execute("SELECT * FROM connectors WHERE id = ?", (conn_id,))
    connector = c.fetchone()
    conn.close()
    
    if not connector:
        flash("❌ Connector nicht gefunden!", "error")
        return redirect(url_for("index"))
    
    # ← table_info HINZUFÜGEN
    return render_template("editor.html", 
        edit_connector=connector,
        edit_mode="connector",
        table_info={
            "connectors": {"count": get_table_count("connectors"), "name": "Connectors"},
            "items": {"count": get_table_count("items"), "name": "Items"}
        })

@app.route("/edit/item/<item_id>", methods=["GET", "POST"])
def edit_item(item_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    if request.method == "POST":
        c.execute('''UPDATE items SET
            connector_id = ?, full_name = ?, data_type_name = ?,
            configuration = ?, description = ?, metadata_changed_utc = ?
            WHERE id = ?''',
            (request.form["connector_id"], request.form["full_name"],
             request.form["data_type_name"], request.form["configuration"],
             request.form["description"],
             datetime.utcnow().isoformat() + "Z",
             item_id))
        conn.commit()
        flash("✅ Item gespeichert!", "success")
        conn.close()
        return redirect(url_for("index"))
    
    c.execute("SELECT * FROM items WHERE id = ?", (item_id,))
    item = c.fetchone()
    conn.close()
    
    if not item:
        flash("❌ Item nicht gefunden!", "error")
        return redirect(url_for("index"))
    
    # ← table_info HINZUFÜGEN
    return render_template("editor.html",
        edit_item=item,
        edit_mode="item",
        table_info={
            "connectors": {"count": get_table_count("connectors"), "name": "Connectors"},
            "items": {"count": get_table_count("items"), "name": "Items"}
        })

@app.route("/export")
def export():
    export_to_json()
    flash("Daten als data.json exportiert!", "success")
    return redirect(url_for("index"))

@app.teardown_appcontext
def close_connection(exception):
    pass



if __name__ == "__main__":
    # DB initialisieren
    init_db()
    print(f"✅ DB initialisiert. Connectors: DB, Items: DB")
    print(f"📁 JSON: {JSON_PATH.absolute()}") 
    app.run(debug=True, port=13666)
