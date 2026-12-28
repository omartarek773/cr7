from flask import Flask, render_template, request, redirect
from datetime import datetime

app = Flask(__name__)

submissions = []


@app.route("/")
def home():
    return render_template("login.html")


@app.route("/demo-login", methods=["POST"])
def demo_login():
    email = request.form.get("email", "").strip()
    password = request.form.get("demo_password", "").strip()

    if not email or len(email) > 254:
        return "Invalid demo email", 400

    submissions.append({
        "email": email,
        "password": password,
        "password_entered": bool(password),
        "status": "Demo submission",
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    })

    return redirect("/verified")


@app.route("/verified")
def verified():
    return render_template("verified.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html", submissions=submissions)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)