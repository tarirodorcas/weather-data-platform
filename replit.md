# Weather App

## Overview
A Python Flask weather application that displays current weather conditions and a 5-day forecast for any city using the OpenWeatherMap API.

## Recent Changes
- 2026-02-12: Initial creation of the weather app

## Project Architecture
- **app.py** - Flask backend with weather API endpoints
- **templates/index.html** - Main HTML page with embedded JavaScript
- **static/style.css** - Styles for the weather UI

## How It Works
- User searches for a city name
- Backend calls OpenWeatherMap API for current weather and 5-day forecast
- Results are displayed in a clean card-based UI

## Configuration
- Requires `OPENWEATHERMAP_API_KEY` secret to fetch live weather data
- App runs on port 5000

## User Preferences
- None recorded yet
