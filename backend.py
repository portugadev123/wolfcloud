from flask import Flask, jsonify, redirect, render_template, request, session, url_for

from auth import admin_required, hash_password, login_required, verify_password
from bot_manager import create_bot, delete_bot, list_bots, set_bot_status
from config import Config
from database import get_connection, init_db


app = Flask(__name__, template_folder=".", static_folder=".")
app.config.from_object(Config)


@app.before_request
def initialize_database():
    init_db()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        with get_connection() as connection:
            user = connection.execute(
                "SELECT * FROM users WHERE email = ?", (email,)
            ).fetchone()
        if user and verify_password(user["password_hash"], password):
            session.clear()
            session["user_id"] = user["id"]
            session["name"] = user["name"]
            session["role"] = user["role"]
            return redirect(url_for("dashboard"))
        error = "E-mail ou senha incorretos."
    return render_template("login.html", error=error)


@app.route("/register", methods=["GET", "POST"])
def register():
    error = None
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if len(name) < 2 or len(password) < 8:
            error = "Informe um nome válido e uma senha com pelo menos 8 caracteres."
        else:
            with get_connection() as connection:
                exists = connection.execute(
                    "SELECT id FROM users WHERE email = ?", (email,)
                ).fetchone()
                if exists:
                    error = "Este e-mail já está cadastrado."
                else:
                    cursor = connection.execute(
                        "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
                        (name, email, hash_password(password)),
                    )
                    connection.commit()
                    session.clear()
                    session["user_id"] = cursor.lastrowid
                    session["name"] = name
                    session["role"] = "user"
                    return redirect(url_for("dashboard"))
    return render_template("register.html", error=error)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


@app.route("/dashboard")
@login_required
def dashboard():
    return render_template(
        "dashboard.html",
        name=session["name"],
        bots=list_bots(session["user_id"]),
    )


@app.route("/admin")
@admin_required
def admin():
    with get_connection() as connection:
        users = connection.execute(
            "SELECT id, name, email, role, created_at FROM users ORDER BY created_at DESC"
        ).fetchall()
    return render_template(
        "admin.html",
        users=users,
        bots=list_bots(),
    )


@app.route("/docs")
def docs():
    return render_template("docs.md")


@app.route("/api/bots", methods=["GET", "POST"])
@login_required
def api_bots():
    if request.method == "GET":
        return jsonify([dict(bot) for bot in list_bots(session["user_id"])])

    data = request.get_json(silent=True) or {}
    name = str(data.get("name", "")).strip()
    if not name:
        return jsonify({"error": "O nome do bot é obrigatório."}), 400
    bot_id = create_bot(session["user_id"], name)
    return jsonify({"id": bot_id, "name": name, "status": "stopped"}), 201


@app.route("/api/bots/<int:bot_id>/status", methods=["PATCH"])
@login_required
def api_bot_status(bot_id):
    data = request.get_json(silent=True) or {}
    status = data.get("status")
    if not set_bot_status(bot_id, session["user_id"], status):
        return jsonify({"error": "Bot não encontrado."}), 404
    return jsonify({"id": bot_id, "status": status})


@app.route("/api/bots/<int:bot_id>", methods=["DELETE"])
@login_required
def api_delete_bot(bot_id):
    if not delete_bot(bot_id, session["user_id"]):
        return jsonify({"error": "Bot não encontrado."}), 404
    return "", 204


if __name__ == "__main__":
    init_db()
    app.run(host=Config.HOST, port=Config.PORT, debug=Config.DEBUG)
