import os
import requests
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "dev-secret-key")

import os

OPENWEATHERMAP_API_KEY = os.getenv("OPENWEATHERMAP_API_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5"


def get_weather(city):
    if not OPENWEATHERMAP_API_KEY:
        return None, "No API key configured. Please add your OpenWeatherMap API key."

    try:
        params = {
            "q": city,
            "appid": OPENWEATHERMAP_API_KEY,
            "units": "metric",
        }
        response = requests.get(f"{BASE_URL}/weather",
                                params=params,
                                timeout=10)

        if response.status_code == 404:
            return None, "City not found. Please check the name and try again."
        elif response.status_code == 401:
            return None, "Invalid API key. Please check your OpenWeatherMap API key."
        elif response.status_code != 200:
            return None, "Could not fetch weather data. Please try again later."

        data = response.json()

        weather = {
            "city": data["name"],
            "country": data["sys"]["country"],
            "temp": round(data["main"]["temp"]),
            "feels_like": round(data["main"]["feels_like"]),
            "temp_min": round(data["main"]["temp_min"]),
            "temp_max": round(data["main"]["temp_max"]),
            "humidity": data["main"]["humidity"],
            "pressure": data["main"]["pressure"],
            "wind_speed": round(data["wind"]["speed"] * 3.6, 1),
            "description": data["weather"][0]["description"].capitalize(),
            "icon": data["weather"][0]["icon"],
            "icon_code": data["weather"][0]["main"].lower(),
        }
        return weather, None

    except requests.exceptions.Timeout:
        return None, "Request timed out. Please try again."
    except requests.exceptions.ConnectionError:
        return None, "Could not connect to the weather service. Please try again."
    except Exception:
        return None, "An unexpected error occurred. Please try again."


def get_forecast(city):
    if not OPENWEATHERMAP_API_KEY:
        return None

    try:
        params = {
            "q": city,
            "appid": OPENWEATHERMAP_API_KEY,
            "units": "metric",
            "cnt": 40,
        }
        response = requests.get(f"{BASE_URL}/forecast",
                                params=params,
                                timeout=10)

        if response.status_code != 200:
            return None

        data = response.json()
        daily = {}
        for item in data["list"]:
            date = item["dt_txt"].split(" ")[0]
            if date not in daily and len(daily) < 5:
                daily[date] = {
                    "date": date,
                    "temp": round(item["main"]["temp"]),
                    "temp_min": round(item["main"]["temp_min"]),
                    "temp_max": round(item["main"]["temp_max"]),
                    "description":
                    item["weather"][0]["description"].capitalize(),
                    "icon": item["weather"][0]["icon"],
                }

        return list(daily.values())
    except Exception:
        return None


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/weather")
def api_weather():
    city = request.args.get("city", "").strip()
    if not city:
        return jsonify({"error": "Please enter a city name."}), 400

    weather, error = get_weather(city)
    if error:
        return jsonify({"error": error}), 400

    forecast = get_forecast(city)
    return jsonify({"weather": weather, "forecast": forecast})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

from fastapi import Body

@app.put("/locations/{location_id}")
def update_location(location_id: int, is_favorite: bool = Body(...), db: Session = Depends(get_db)):
    location = db.query(Location).filter(Location.id == location_id).first()

    if not location:
        raise HTTPException(status_code=404, detail="Location not found")

    location.is_favorite = is_favorite
    db.commit()

    return {"message": "Updated successfully"}


