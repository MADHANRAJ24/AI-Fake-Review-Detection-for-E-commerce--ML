from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class ReviewAnalysis(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True) # Optional for public API
    content = db.Column(db.Text, nullable=False)
    authenticity_score = db.Column(db.Float)
    classification = db.Column(db.String(20)) # 'fake' or 'genuine'
    sentiment_label = db.Column(db.String(20)) # 'positive', 'negative', 'neutral'
    sentiment_score = db.Column(db.Float)
    suspicious_patterns = db.Column(db.JSON) # List of patterns found
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
