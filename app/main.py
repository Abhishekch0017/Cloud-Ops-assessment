from flask import Flask, request, jsonify
from datetime import datetime
import sqlite3
import os
import uuid
import json

app = Flask(__name__)

DB = "events.db"

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS events (
        id TEXT PRIMARY KEY,
        type TEXT,
        tenantId TEXT,
        severity TEXT,
        message TEXT,
        source TEXT,
        metadata TEXT,
        occurredAt TEXT,
        storedAt TEXT
    )
    """)
    conn.commit()
    conn.close()

init_db()

VALID_SEVERITY = ["info","warning","error","critical"]

@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "service": "skynet-ops-audit-service",
        "environment": os.getenv("APP_ENV","dev"),
        "timestamp": datetime.utcnow().isoformat()
    })

@app.route("/events", methods=["POST"])
def add_event():
    data = request.get_json()

    if not data:
        return jsonify({"error":"Invalid JSON"}), 400

    required = ["type","tenantId","severity","message","source"]

    for r in required:
        if r not in data or not data[r]:
            return jsonify({"error":f"{r} required"}), 400

    if data["severity"] not in VALID_SEVERITY:
        return jsonify({"error":"Invalid severity"}), 400

    event_id = "evt_" + uuid.uuid4().hex[:12]
    stored_at = datetime.utcnow().isoformat()

    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("""
        INSERT INTO events VALUES (?,?,?,?,?,?,?,?,?)
    """,(
        event_id,
        data["type"],
        data["tenantId"],
        data["severity"],
        data["message"],
        data["source"],
        json.dumps(data.get("metadata",{})),
        data.get("occurredAt",stored_at),
        stored_at
    ))
    conn.commit()
    conn.close()

    return jsonify({
        "success": True,
        "eventId": event_id,
        "storedAt": stored_at
    }), 201

@app.route("/events", methods=["GET"])
def get_events():
    tenantId = request.args.get("tenantId")
    severity = request.args.get("severity")
    limit = int(request.args.get("limit",20))
    offset = int(request.args.get("offset",0))

    query = "SELECT * FROM events WHERE 1=1"
    params = []

    if tenantId:
        query += " AND tenantId=?"
        params.append(tenantId)

    if severity:
        query += " AND severity=?"
        params.append(severity)

    query += " ORDER BY storedAt DESC LIMIT ? OFFSET ?"
    params.extend([limit,offset])

    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute(query, params)

    rows = c.fetchall()
    conn.close()

    items = []
    for r in rows:
        items.append({
            "eventId": r[0],
            "type": r[1],
            "tenantId": r[2],
            "severity": r[3],
            "message": r[4],
            "source": r[5],
            "metadata": json.loads(r[6]),
            "occurredAt": r[7],
            "storedAt": r[8]
        })

    return jsonify({
        "items": items,
        "total": len(items),
        "limit": limit,
        "offset": offset
    })

@app.route("/metrics-demo")
def metrics_demo():
    mode = request.args.get("mode","normal")

    if mode == "error":
        return jsonify({"error":"simulated error"}), 500

    if mode == "slow":
        import time
        time.sleep(2)

    if mode == "burst":
        print("BURST LOG 1")
        print("BURST LOG 2")

    return jsonify({"status":"ok","mode":mode})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT",3000)))