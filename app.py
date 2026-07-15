from pathlib import Path
from flask import Flask, jsonify, request, send_file

app = Flask(__name__)

users = {}
seed_catalog = {
    "SEED-1001": {
        "variety": "Hybrid Maize",
        "origin": "Nairobi Seed Lab",
        "status": "Verified"
    },
    "SEED-2002": {
        "variety": "Drought-Resistant Millet",
        "origin": "Kisumu Agricultural Center",
        "status": "Verified"
    },
    "SEED-3003": {
        "variety": "High-Yield Bean",
        "origin": "Mombasa Seed Authority",
        "status": "Verified"
    }
}


@app.get("/")
def home():
    return send_file(Path(__file__).with_name("index.html"), mimetype="text/html")


@app.get("/health")
def health():
    return jsonify({"status": "ok", "registered_users": len(users)})


@app.post("/api/register")
def register():
    payload = request.get_json(silent=True) or request.form
    name = (payload.get("name") or "").strip()
    email = (payload.get("email") or "").strip().lower()
    password = (payload.get("password") or "").strip()

    if not name or not email or not password:
        return jsonify({"ok": False, "message": "Please provide a name, email, and password."}), 400

    if "@" not in email:
        return jsonify({"ok": False, "message": "Please enter a valid email address."}), 400

    users[email] = {"name": name, "password": password}
    return jsonify({"ok": True, "message": f"Welcome {name}! Your account is ready."})


@app.post("/api/login")
def login():
    payload = request.get_json(silent=True) or request.form
    email = (payload.get("email") or "").strip().lower()
    password = (payload.get("password") or "").strip()

    if email in users and users[email]["password"] == password:
        return jsonify({
            "ok": True,
            "message": f"Welcome back, {users[email]['name']}!",
            "name": users[email]["name"]
        })

    return jsonify({"ok": False, "message": "Invalid email or password."}), 401


@app.post("/api/verify")
def verify_seed():
    payload = request.get_json(silent=True) or request.form
    code = (payload.get("code") or "").strip().upper()

    if not code:
        return jsonify({"ok": False, "message": "Please enter a seed code."}), 400

    record = seed_catalog.get(code)
    if record:
        return jsonify({
            "ok": True,
            "message": "Seed record found and authenticated.",
            "record": record
        })

    return jsonify({"ok": False, "message": "No matching seed record found."}), 404


if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=5000)
