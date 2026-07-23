from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

# ================= Database =================

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
db_path = os.path.join(BASE_DIR, "database", "lingo.db")

app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

from models.user import User

@app.route("/")
def home():
    return render_template("home.html")


@app.route("/courses")
def courses():
    return render_template("courses.html")


@app.route("/pricing")
def pricing():
    return render_template("pricing.html")


@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/register")
def register():
    return render_template("register.html")


@app.route("/translator")
def translator():
    return "<h1>AI Translator - Coming Soon</h1>"


@app.route("/about")
def about():
    return "<h1>About LingoBridge</h1>"


@app.route("/contact")
def contact():
    return "<h1>Contact</h1>"


@app.route("/privacy")
def privacy():
    return "<h1>Privacy Policy</h1>"


@app.route("/terms")
def terms():
    return "<h1>Terms of Service</h1>"


@app.route("/help")
def help_center():
    return "<h1>Help Center</h1>"


@app.route("/careers")
def careers():
    return "<h1>Careers</h1>"


if __name__ == "__main__":
    app.run(debug=True)