# ♻️ Eco Cycle Tech — E-Waste Management System

A Flask + MySQL web app for scheduling e-waste pickup requests, with image upload, descriptions, and an admin dashboard.

---

## 📁 Project Structure

```
eco_cycle_tech/
├── app.py                    ← Flask application (routes, logic)
├── schema.sql                ← MySQL database setup
├── requirements.txt          ← Python dependencies
├── templates/
│   ├── index.html            ← User submission form
│   └── admin.html            ← Admin dashboard
└── static/
    ├── css/
    │   ├── style.css         ← Main styles (shared)
    │   └── admin.css         ← Admin-specific styles
    ├── js/
    │   ├── main.js           ← Image preview & validation
    │   └── admin.js          ← Lightbox modal
    └── uploads/              ← Uploaded images saved here (auto-created)
```

---

## 🚀 Setup Instructions

### 1. Install Python dependencies
```bash
pip install -r requirements.txt
```

### 2. Create the MySQL database
Open MySQL Workbench (or terminal) and run:
```bash
mysql -u root -p < schema.sql
```
Or paste the contents of `schema.sql` directly into MySQL Workbench and execute.

### 3. Configure your database credentials
Open `app.py` and update the `DB_CONFIG` section:
```python
DB_CONFIG = {
    "host":     "localhost",
    "user":     "root",        # ← your MySQL username
    "password": "yourpassword",# ← your MySQL password
    "database": "eco_cycle_tech"
}
```

### 4. Run the Flask app
```bash
python app.py
```

### 5. Open in browser
- **User form:** http://127.0.0.1:5000/
- **Admin dashboard:** http://127.0.0.1:5000/admin

---

## 🔄 Existing Table Migration
If you already have a `pickup_requests` table, add the new columns:
```sql
ALTER TABLE pickup_requests ADD COLUMN description TEXT;
ALTER TABLE pickup_requests ADD COLUMN image_path VARCHAR(255);
```

---

## 🌟 Bonus Features — How to Add

### 🔐 User Authentication (Login / Register)
Use **Flask-Login** + password hashing with **Werkzeug**:
```bash
pip install flask-login
```
1. Create a `users` table: `id, username, email, password_hash`
2. Use `generate_password_hash` / `check_password_hash` from `werkzeug.security`
3. Wrap protected routes with `@login_required`
4. Add `/login`, `/register`, `/logout` routes

### 📍 Geolocation for Pickup
Use the **browser Geolocation API** in your HTML form:
```javascript
navigator.geolocation.getCurrentPosition((pos) => {
    document.getElementById('lat').value = pos.coords.latitude;
    document.getElementById('lng').value = pos.coords.longitude;
});
```
Add hidden `lat` and `lng` inputs to the form, store in DB, and display a map in admin using **Leaflet.js** (free, open-source).

### 🎨 UI Improvements
- Add **Leaflet.js** map in admin to visualize pickup locations
- Use **Chart.js** for a status breakdown pie chart in the dashboard
- Add **email notifications** with `Flask-Mail` when status changes
- Add **pagination** to the admin table for large datasets

---

## 📌 Key Implementation Notes

| Feature | How it works |
|---|---|
| Camera on mobile | `capture="environment"` attribute on `<input type="file">` |
| Unique filenames | `uuid.uuid4().hex` prevents overwriting |
| File type check | Both frontend (JS) and backend (Flask) validate extensions |
| 5MB limit | `MAX_CONTENT_LENGTH` in Flask + `413` error handler |
| Image serving | Stored in `static/uploads/`, served by Flask's static file handler |
| SQL safety | Parameterised queries (`%s`) prevent SQL injection |

---

## 🛡️ Security Checklist (before going live)
- [ ] Change `app.secret_key` to a long random string
- [ ] Move `DB_CONFIG` to environment variables (use `python-dotenv`)
- [ ] Add CSRF protection with `Flask-WTF`
- [ ] Restrict `/admin` with authentication
- [ ] Use HTTPS in production (e.g. with Nginx + Let's Encrypt)
