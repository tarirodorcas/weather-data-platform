from flask import Flask, render_template, request, redirect, url_for
from database import db, Location, WeatherSnapshot

app = Flask(__name__)

# =========================
# HOME ROUTE
# =========================
@app.route("/")
def home():
    locations = []
    try:
        locations = db.session.query(Location).all()
    except:
        pass
    return "Weather app is running!"

# =========================
# RUN SERVER
# =========================
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)