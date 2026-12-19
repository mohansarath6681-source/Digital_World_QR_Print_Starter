import os, socket, uuid
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, send_from_directory, send_file, session, flash
from werkzeug.utils import secure_filename
import qrcode

APP_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_DIR = os.path.join(APP_DIR, "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

app = Flask(__name__)
app.secret_key = os.environ.get("DW_SECRET", "change-this-secret-before-public-use")
app.config["MAX_CONTENT_LENGTH"] = 20 * 1024 * 1024
ADMIN_PASSWORD = os.environ.get("DW_ADMIN_PASSWORD", "DW@12345")
ALLOWED = {"pdf", "png", "jpg", "jpeg"}

orders = []

def local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
    except Exception:
        ip = "127.0.0.1"
    finally:
        s.close()
    return ip

def is_admin():
    return session.get("admin") is True

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        f = request.files.get("document")
        if not f or not f.filename:
            flash("कृपया PDF या फोटो चुनें।")
            return redirect(url_for("upload"))
        original = secure_filename(f.filename)
        ext = original.rsplit(".", 1)[-1].lower() if "." in original else ""
        if ext not in ALLOWED:
            flash("केवल PDF, JPG, JPEG या PNG फाइल स्वीकार है।")
            return redirect(url_for("upload"))
        try:
            copies = int(request.form.get("copies", "1"))
            if copies < 1 or copies > 20:
                raise ValueError()
        except ValueError:
            flash("Copies 1 से 20 के बीच रखें।")
            return redirect(url_for("upload"))
        order_id = uuid.uuid4().hex[:8].upper()
        stored = order_id + "_" + original
        f.save(os.path.join(UPLOAD_DIR, stored))
        orders.insert(0, {
            "id": order_id, "name": request.form.get("customer", "").strip()[:60] or "ग्राहक",
            "phone": request.form.get("phone", "").strip()[:20],
            "file": stored, "original": original, "paper": request.form.get("paper", "A4"),
            "mode": request.form.get("mode", "B&W"), "copies": copies,
            "status": "नया", "time": datetime.now().strftime("%d-%m-%Y %I:%M %p")
        })
        return render_template("success.html", order_id=order_id)
    return render_template("upload.html")

@app.route("/admin/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if request.form.get("password") == ADMIN_PASSWORD:
            session["admin"] = True
            return redirect(url_for("dashboard"))
        flash("पासवर्ड गलत है।")
    return render_template("login.html")

@app.route("/admin/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))

@app.route("/admin")
def dashboard():
    if not is_admin():
        return redirect(url_for("login"))
    return render_template("dashboard.html", orders=orders)

@app.route("/admin/status/<order_id>", methods=["POST"])
def status(order_id):
    if not is_admin():
        return redirect(url_for("login"))
    new_status = request.form.get("status")
    if new_status in {"नया", "प्रिंट हो रहा है", "तैयार", "डिलीवर"}:
        for order in orders:
            if order["id"] == order_id:
                order["status"] = new_status
                break
    return redirect(url_for("dashboard"))

@app.route("/admin/file/<path:filename>")
def get_file(filename):
    if not is_admin():
        return redirect(url_for("login"))
    return send_from_directory(UPLOAD_DIR, filename, as_attachment=False)

@app.route("/qr")
def qr():
    if not is_admin():
        return redirect(url_for("login"))
    url = "http://" + local_ip() + ":5000/upload"
    img = qrcode.make(url)
    path = os.path.join(APP_DIR, "static_qr.png")
    img.save(path)
    return render_template("qr.html", url=url, ip=local_ip())

@app.route("/static_qr.png")
def static_qr():
    if not is_admin():
        return redirect(url_for("login"))
    return send_file(os.path.join(APP_DIR, "static_qr.png"), mimetype="image/png")

@app.route("/health")
def health():
    return "Digital World QR Print is running"

if __name__ == "__main__":
    print("\\nDigital World QR Print")
    print("Customer upload: http://%s:5000/upload" % local_ip())
    print("Admin: http://%s:5000/admin" % local_ip())
    print("QR page (login first): http://%s:5000/qr" % local_ip())
    app.run(host="0.0.0.0", port=5000, debug=False)
