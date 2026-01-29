from flask import Flask, request, jsonify, render_template, redirect, url_for
from flask_jwt_extended import (
    JWTManager, create_access_token,
    jwt_required, get_jwt_identity
)
import sqlite3
import bcrypt

app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = "super-secret-key"
jwt = JWTManager(app)

# ---------------- DATABASE ----------------
def get_db():
    return sqlite3.connect("auth.db")

def create_table():
    db = get_db()
    db.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password BLOB
        )
    """)
    db.commit()
    db.close()

create_table()

# ---------------- FRONTEND ROUTES ----------------
@app.route("/")
def register_page():
    return render_template("index.html")

@app.route("/login")
def login_page():
    return render_template("login.html")

@app.route("/dashboard")
def dashboard_page():
    return render_template("dashboard.html")

# ---------------- API ROUTES ----------------

# REGISTER
@app.route("/register", methods=["POST"])
def register():
    data = request.json
    username = data["username"]
    password = data["password"]

    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    try:
        db = get_db()
        db.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, hashed)
        )
        db.commit()
        db.close()
        return jsonify(message="User registered successfully")
    except:
        return jsonify(error="Username already exists"), 400

# LOGIN
@app.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data["username"]
    password = data["password"]

    db = get_db()
    user = db.execute(
        "SELECT password FROM users WHERE username=?",
        (username,)
    ).fetchone()
    db.close()

    if user and bcrypt.checkpw(password.encode(), user[0]):
        token = create_access_token(identity=username)
        return jsonify(access_token=token, username=username)

    return jsonify(error="Invalid credentials"), 401

# PROTECTED (API)
@app.route("/protected", methods=["GET"])
@jwt_required()
def protected():
    user = get_jwt_identity()
    return jsonify(message=f"Hello {user}, you are authenticated!")

if __name__ == "__main__":
    app.run(debug=True)
