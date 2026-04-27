"""
Eco Cycle Tech - E-Waste Management System
Main Flask Application
"""

import os
import uuid
from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename
import mysql.connector
from mysql.connector import Error

# ─── App Configuration ───────────────────────────────────────────────────────
app = Flask(__name__)
app.secret_key = "eco_cycle_secret_key_change_in_production"

# Upload settings
UPLOAD_FOLDER = os.path.join("static", "uploads")
ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png"}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5 MB

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = MAX_FILE_SIZE

# Ensure upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ─── Database Configuration ───────────────────────────────────────────────────
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "2003",
    "database": "eco_cycle_tech"
}


def get_db_connection():
    """Create and return a MySQL database connection."""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except Error as e:
        print(f"[DB ERROR] {e}")
        return None


# ─── Helper Functions ─────────────────────────────────────────────────────────
def allowed_file(filename):
    """Check if the uploaded file has an allowed extension."""
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


def generate_unique_filename(filename):
    """Generate a unique filename to avoid overwriting existing files."""
    ext = filename.rsplit(".", 1)[1].lower()
    unique_name = f"{uuid.uuid4().hex}.{ext}"
    return unique_name


# ─── Routes ───────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    """Landing page with the e-waste submission form."""
    return render_template("index.html")


@app.route("/submit", methods=["POST"])
def submit_request():
    """
    Handle e-waste pickup form submission.
    Validates and saves image + description to DB.
    """
    name        = request.form.get("name", "").strip()
    email       = request.form.get("email", "").strip()
    phone       = request.form.get("phone", "").strip()
    address     = request.form.get("address", "").strip()
    waste_type  = request.form.get("waste_type", "").strip()
    description = request.form.get("description", "").strip()
    image_file  = request.files.get("image")

    # Basic validation
    if not all([name, email, phone, address, waste_type]):
        flash("Please fill in all required fields.", "error")
        return redirect(url_for("index"))

    # ── Handle image upload ──────────────────────────────────────────────────
    image_path = None

    if image_file and image_file.filename:
        if not allowed_file(image_file.filename):
            flash("Invalid file type. Only JPG, JPEG, and PNG are allowed.", "error")
            return redirect(url_for("index"))

        safe_name   = secure_filename(image_file.filename)
        unique_name = generate_unique_filename(safe_name)
        save_path   = os.path.join(app.config["UPLOAD_FOLDER"], unique_name)
        image_file.save(save_path)

        # Store relative path for use in templates
        image_path = f"uploads/{unique_name}"

    # ── Save to database ─────────────────────────────────────────────────────
    conn = get_db_connection()
    if not conn:
        flash("Database connection error. Please try again later.", "error")
        return redirect(url_for("index"))

    try:
        cursor = conn.cursor()
        query = """
            INSERT INTO pickup_requests
                (name, email, phone, address, waste_type, description, image_path, status)
            VALUES (%s, %s, %s, %s, %s, %s, %s, 'Pending')
        """
        cursor.execute(query, (name, email, phone, address, waste_type, description, image_path))
        conn.commit()
        flash("Your e-waste pickup request has been submitted successfully!", "success")
    except Error as e:
        conn.rollback()
        print(f"[DB INSERT ERROR] {e}")
        flash("An error occurred while saving your request.", "error")
    finally:
        cursor.close()
        conn.close()

    return redirect(url_for("index"))


@app.route("/admin")
def admin_dashboard():
    """Admin dashboard showing all pickup requests."""
    conn = get_db_connection()
    requests_list = []

    if conn:
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM pickup_requests ORDER BY created_at DESC")
            requests_list = cursor.fetchall()
        except Error as e:
            print(f"[DB FETCH ERROR] {e}")
        finally:
            cursor.close()
            conn.close()

    return render_template("admin.html", requests=requests_list)


@app.route("/admin/update-status/<int:request_id>", methods=["POST"])
def update_status(request_id):
    """Update the status of a pickup request."""
    new_status = request.form.get("status")
    valid_statuses = ["Pending", "Collected", "Recycled"]

    if new_status not in valid_statuses:
        flash("Invalid status value.", "error")
        return redirect(url_for("admin_dashboard"))

    conn = get_db_connection()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE pickup_requests SET status = %s WHERE id = %s",
                (new_status, request_id)
            )
            conn.commit()
            flash(f"Status updated to '{new_status}'.", "success")
        except Error as e:
            print(f"[DB UPDATE ERROR] {e}")
            flash("Failed to update status.", "error")
        finally:
            cursor.close()
            conn.close()

    return redirect(url_for("admin_dashboard"))


# ─── Error Handlers ───────────────────────────────────────────────────────────
@app.errorhandler(413)
def file_too_large(e):
    flash("File too large. Maximum allowed size is 5MB.", "error")
    return redirect(url_for("index"))


# ─── Run ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True)
