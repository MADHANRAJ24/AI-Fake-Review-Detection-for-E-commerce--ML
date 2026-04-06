# backend/seed_data.py
import os
from app import app
from models import db, ReviewAnalysis
from datetime import datetime, timedelta

def seed_data():
    with app.app_context():
        # Clear existing except the one the user might have added
        # (Optional: just append if you want)
        
        samples = [
            {
                "content": "This laptop is really fast and has a great screen. Highly recommend it to anyone!",
                "authenticity_score": 98.45,
                "classification": "genuine",
                "sentiment_label": "positive",
                "sentiment_score": 0.99,
                "suspicious_patterns": []
            },
            {
                "content": "BEST PRODUCT EVER!!!! LOVE IT LOVE IT LOVE IT!!!! BUY NOW!!!!",
                "authenticity_score": 34.21,
                "classification": "fake",
                "sentiment_label": "positive",
                "sentiment_score": 0.95,
                "suspicious_patterns": ["Excessive capitalization", "High repetition of word: 'LOVE'", "Excessive use of exclamation marks"]
            },
            {
                "content": "The delivery was late and the box was damaged. Not happy with this purchase.",
                "authenticity_score": 96.12,
                "classification": "genuine",
                "sentiment_label": "negative",
                "sentiment_score": 0.88,
                "suspicious_patterns": []
            },
            {
                "content": "Nice product. Works as advertised. No issues found after a week of use.",
                "authenticity_score": 99.00,
                "classification": "genuine",
                "sentiment_label": "positive",
                "sentiment_score": 0.92,
                "suspicious_patterns": []
            },
            {
                "content": "This is a scam. Do not buy. They take your money and never ship the item.",
                "authenticity_score": 85.50,
                "classification": "genuine",
                "sentiment_label": "negative",
                "sentiment_score": 0.96,
                "suspicious_patterns": []
            },
            {
                "content": "I love this product I love this product I love this product I love this product.",
                "authenticity_score": 45.30,
                "classification": "fake",
                "sentiment_label": "positive",
                "sentiment_score": 0.70,
                "suspicious_patterns": ["High repetition of word: 'love'"]
            },
            {
                "content": "It's okay. Not great, but does the job for the price. Quality is average.",
                "authenticity_score": 97.50,
                "classification": "genuine",
                "sentiment_label": "neutral",
                "sentiment_score": 0.50,
                "suspicious_patterns": []
            },
            {
                "content": "WOW AMAZING PRODUCT BUY NOW BUY NOW BUY NOW!!!!!!!!!",
                "authenticity_score": 22.00,
                "classification": "fake",
                "sentiment_label": "positive",
                "sentiment_score": 0.98,
                "suspicious_patterns": ["Excessive capitalization", "High repetition of word: 'BUY'", "Excessive use of exclamation marks"]
            },
            {
                "content": "The battery life is much shorter than claimed. Only lasts about 2 hours.",
                "authenticity_score": 95.80,
                "classification": "genuine",
                "sentiment_label": "negative",
                "sentiment_score": 0.85,
                "suspicious_patterns": []
            },
            {
                "content": "Short review.",
                "authenticity_score": 75.00,
                "classification": "genuine",
                "sentiment_label": "neutral",
                "sentiment_score": 0.60,
                "suspicious_patterns": ["Review is unusually short"]
            }
        ]
        
        for s in samples:
            analysis = ReviewAnalysis(
                content=s['content'],
                authenticity_score=s['authenticity_score'],
                classification=s['classification'],
                sentiment_label=s['sentiment_label'],
                sentiment_score=s['sentiment_score'],
                suspicious_patterns=s['suspicious_patterns'],
                created_at=datetime.utcnow() - timedelta(days=1)
            )
            db.session.add(analysis)
        
        db.session.commit()
        print(f"Successfully seeded {len(samples)} reviews!")

if __name__ == "__main__":
    seed_data()
