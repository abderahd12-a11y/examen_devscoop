from flask import Flask, render_template, request, session, abort
import secrets
import re
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

app.secret_key = os.getenv("FLASK_SECRET_KEY")

@app.route("/", methods=["GET"])
def form():
    if "csrf_token" not in session:
        session["csrf_token"] = secrets.token_hex(16)

    return render_template(
        "form.html",
        csrf_token=session["csrf_token"]
    )

@app.route("/submit", methods=["POST"])
def submit():
    token_form = request.form.get("csrf_token")
    token_session = session.get("csrf_token")

    if not token_form or token_form != token_session:
        abort(403)

    identifiant = request.form.get("identifiant", "")
    if not re.match(r"^[A-Z][a-zA-Z]+\.[A-Z][a-zA-Z]+$", identifiant):
        return "Identifiant invalide", 400

    return "Message envoyé avec succès", 200

if __name__ == "__main__":
    app.run(debug=False)
