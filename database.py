from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Location(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    city_name = db.Column(db.String(100), nullable=False)
    country = db.Column(db.String(10))
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)
    is_favorite = db.Column(db.Boolean, default=False)

    weather = db.relationship('WeatherSnapshot', backref='location', lazy=True)


class WeatherSnapshot(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    location_id = db.Column(db.Integer, db.ForeignKey('location.id'), nullable=False)
    temperature = db.Column(db.Float)
    humidity = db.Column(db.Integer)
    weather_description = db.Column(db.String(100))
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)