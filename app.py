from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import json, os, uuid
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = "sg_graphics_secret_2025"   # used for sessions

# ── CONFIG ────────────────────────────────────────────────────────────────────
ADMIN_PASSWORD = "SGgraphics2025"   # ← change this to your own password!
UPLOAD_FOLDER  = "static/uploads"
DATA_FILE      = "data.json"
ALLOWED_EXT    = {"png", "jpg", "jpeg", "webp", "gif"}
WA_NUMBER      = "917005040437"     # India +91 7005040437
WA_MESSAGE     = "Hello SG Graphics! I'd like to enquire about your design services."

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ── DATA HELPERS ──────────────────────────────────────────────────────────────
def load_data():
    if not os.path.exists(DATA_FILE):
        return {
            "theme": "dark",
            "categories": {
                "thumbnails":  {"label": "Thumbnails",          "emoji": "🖼️", "designs": []},
                "posters":     {"label": "Posters",             "emoji": "🎨", "designs": []},
                "advertising": {"label": "Advertising Posters", "emoji": "📢", "designs": []},
                "pamphlets":   {"label": "Pamphlets",           "emoji": "📄", "designs": []}
            }
        }
    with open(DATA_FILE) as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

def allowed(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXT

# ── ROUTES ────────────────────────────────────────────────────────────────────
@app.route("/")
def index():
    data = load_data()
    is_admin = session.get("admin", False)
    wa_link  = f"https://wa.me/{WA_NUMBER}?text={WA_MESSAGE.replace(' ', '%20')}"
    return render_template("index.html", data=data, is_admin=is_admin, wa_link=wa_link)

# Admin login
@app.route("/login", methods=["GET", "POST"])
def login():
    error = ""
    if request.method == "POST":
        if request.form.get("password") == ADMIN_PASSWORD:
            session["admin"] = True
            return redirect(url_for("index"))
        error = "Wrong password. Try again."
    return render_template("login.html", error=error)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

# Upload image (admin only)
@app.route("/upload/<category>", methods=["POST"])
def upload(category):
    if not session.get("admin"):
        return jsonify({"error": "Unauthorized"}), 403

    data = load_data()
    if category not in data["categories"]:
        return jsonify({"error": "Invalid category"}), 400

    files = request.files.getlist("files")
    added = []
    for file in files:
        if file and allowed(file.filename):
            ext      = file.filename.rsplit(".", 1)[1].lower()
            filename = f"{uuid.uuid4().hex}.{ext}"
            file.save(os.path.join(UPLOAD_FOLDER, filename))
            item = {
                "id":    uuid.uuid4().hex,
                "name":  secure_filename(file.filename).rsplit(".", 1)[0].replace("_", " "),
                "file":  filename,
                "price": "₹500"
            }
            data["categories"][category]["designs"].append(item)
            added.append(item)

    save_data(data)
    return jsonify({"added": added})

# Edit price (admin only)
@app.route("/price/<category>/<item_id>", methods=["POST"])
def edit_price(category, item_id):
    if not session.get("admin"):
        return jsonify({"error": "Unauthorized"}), 403

    data      = load_data()
    new_price = request.json.get("price", "").strip()
    for item in data["categories"][category]["designs"]:
        if item["id"] == item_id:
            item["price"] = new_price
            break
    save_data(data)
    return jsonify({"ok": True, "price": new_price})

# Delete image (admin only)
@app.route("/delete/<category>/<item_id>", methods=["POST"])
def delete_item(category, item_id):
    if not session.get("admin"):
        return jsonify({"error": "Unauthorized"}), 403

    data = load_data()
    designs = data["categories"][category]["designs"]
    item    = next((i for i in designs if i["id"] == item_id), None)
    if item:
        try:
            os.remove(os.path.join(UPLOAD_FOLDER, item["file"]))
        except:
            pass
        data["categories"][category]["designs"] = [i for i in designs if i["id"] != item_id]
        save_data(data)
    return jsonify({"ok": True})

# Change theme (admin only)
@app.route("/theme", methods=["POST"])
def change_theme():
    if not session.get("admin"):
        return jsonify({"error": "Unauthorized"}), 403
    data          = load_data()
    data["theme"] = request.json.get("theme", "dark")
    save_data(data)
    return jsonify({"ok": True})

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
