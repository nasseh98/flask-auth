from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Simple in-memory "database"
USERS = {"admin": "1234"}

@app.route("/")
def home():
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username in USERS and USERS[username] == password:
            return redirect(url_for("dashboard", user=username))
        else:
            return render_template("login.html", error="❌ Invalid username or password")

    return render_template("login.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username in USERS:
            return render_template("signup.html", error="⚠️ Username already exists")
        else:
            USERS[username] = password
            return redirect(url_for("login"))

    return render_template("signup.html")

@app.route("/dashboard/<user>")
def dashboard(user):
    return render_template("dashboard.html", user=user)

if __name__ == "__main__":
    app.run(debug=True)
