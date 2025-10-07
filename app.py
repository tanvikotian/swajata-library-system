from flask import Flask, render_template, request, redirect, url_for, session, flash
from pymongo import MongoClient

app = Flask(__name__)
app.secret_key = "your_secret_key"

# ---------- MongoDB Connection ----------
client = MongoClient("mongodb://localhost:27017/")  # Or Atlas connection string
db = client["swajata"]
users_col = db["users"]
books_col = db["books"]

# ---------- Routes ----------

# Welcome Page
@app.route("/")
def welcome():
    return render_template("welcome.html")

# Login Page
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")
        user = users_col.find_one({"email": email, "password": password})
        if user:
            session["user"] = user["email"]
            return redirect(url_for("library"))
        else:
            flash("Invalid email or password")
    return render_template("login.html")

# Library Page (after login)
@app.route("/library")
def library():
    if "user" not in session:
        return redirect(url_for("login"))
    books = list(books_col.find())
    return render_template("library.html", books=books, user_email=session["user"])

# Logout
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("welcome"))

if __name__ == "__main__":
    app.run(debug=True)
