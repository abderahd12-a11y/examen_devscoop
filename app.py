from flask import Flask, render_template, request, session, abort
import secrets
import re

app = Flask(__name__)
app.secret_key = "super_secret_key"

@app.route("/", methods=["GET"])
def form():
    token = secrets.token_hex(16)
    session["csrf_token"] = token
    return render_template("form.html", csrf_token=token)

@app.route("/submit", methods=["POST"])
def submit():
    token_form = request.form.get("csrf_token")
    token_session = session.get("csrf_token")

    if not token_form or not token_session or token_form != token_session:
        abort(403)

    identifiant = request.form.get("identifiant", "")
    if not re.match(r"^[A-Z][a-zA-Z]+\.[A-Z][a-zA-Z]+$", identifiant):
        return "Identifiant invalide", 400

    return "Message envoyé avec succès", 200

if __name__ == "__main__":
    app.run(debug=False)
