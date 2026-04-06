from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import create_access_token, JWTManager
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User, ReviewAnalysis
from ml_engine import ml_engine
from utils import generate_pdf_report
import os

from io import BytesIO, StringIO
from datetime import timedelta

app = Flask(__name__)
CORS(app)
print("Flask app initialized...")

# Configuration
# use absolute path for sqlite for reliability
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'database.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = 'dev-secret-key' # Added for basic auth support

db.init_app(app)
jwt = JWTManager(app)




# --- Auth Routes ---
@app.route('/api/auth/signup', methods=['POST'])
def signup():
    data = request.get_json()
    if not data or not data.get('username') or not data.get('password'):
         return jsonify({"msg": "Missing username or password"}), 400
         
    if User.query.filter_by(username=data['username']).first():
        return jsonify({"msg": "Username already exists"}), 400
    
    hashed_password = generate_password_hash(data['password'])
    new_user = User(username=data['username'], password_hash=hashed_password)
    db.session.add(new_user)
    db.session.commit()
    return jsonify({"msg": "User created successfully"}), 201

@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data or not data.get('username') or not data.get('password'):
         return jsonify({"msg": "Missing username or password"}), 400
         
    user = User.query.filter_by(username=data['username']).first()
    if user and check_password_hash(user.password_hash, data['password']):
        access_token = create_access_token(identity=str(user.id))
        return jsonify(access_token=access_token, username=user.username), 200
    return jsonify({"msg": "Bad username or password"}), 401

# --- Analysis Routes ---
@app.route('/api/analyze', methods=['POST'])
def analyze_single():
    user_id = None
    data = request.get_json()
    text = data.get('text')
    
    if not text:
        return jsonify({"msg": "No text provided"}), 400
        
    result = ml_engine.analyze_review(text)
    
    # Save to DB if user is logged in
    new_analysis = ReviewAnalysis(
        user_id=user_id if user_id else None,
        content=text,
        authenticity_score=result['authenticity_score'],
        classification=result['classification'],
        sentiment_label=result['sentiment_label'],
        sentiment_score=result['sentiment_score'],
        suspicious_patterns=result['suspicious_patterns']
    )
    db.session.add(new_analysis)
    db.session.commit()
    
    return jsonify(result), 200

@app.route('/api/analyze/csv', methods=['POST'])
def analyze_csv():
    user_id = None
    if 'file' not in request.files:
        return jsonify({"msg": "No file part"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"msg": "No selected file"}), 400
        
    import pandas as pd
    try:
        df = pd.read_csv(file)
    except Exception as e:
        return jsonify({"msg": f"Error reading CSV: {e}"}), 400
        
    # Guess column name
    column_name = 'review' if 'review' in df.columns else ('text' if 'text' in df.columns else df.columns[0])
    
    results = []
    for text in df[column_name].values:
        if isinstance(text, str) and len(text.strip()) > 0:
            res = ml_engine.analyze_review(text)
            new_analysis = ReviewAnalysis(
                user_id=user_id if user_id else None,
                content=text,
                **res
            )
            db.session.add(new_analysis)
            results.append({**res, "text": text})
            
    db.session.commit()
    return jsonify(results), 200

@app.route('/api/dashboard/stats', methods=['GET'])
def get_stats():
    analyses = ReviewAnalysis.query.order_by(ReviewAnalysis.created_at.desc()).all()
    
    stats_data = calculate_stats(analyses)
    return jsonify(stats_data), 200

@app.route('/api/dashboard/report', methods=['GET'])
def get_report():
    analyses = ReviewAnalysis.query.order_by(ReviewAnalysis.created_at.desc()).all()
    
    if not analyses:
        return jsonify({"msg": "No data to export"}), 400
        
    stats = calculate_stats(analyses)
    history = [{
        "content": a.content,
        "classification": a.classification,
        "authenticity_score": a.authenticity_score,
        "sentiment": a.sentiment_label
    } for a in analyses]
    
    pdf_bytes = generate_pdf_report(stats, history)
    
    # fpdf's output(dest='S') returns a latin-1 string in fpdf 1.7.2, 
    # we need to convert it to bytes for send_file
    if isinstance(pdf_bytes, str):
        pdf_bytes = pdf_bytes.encode('latin-1')
        
    return send_file(
        BytesIO(pdf_bytes),
        mimetype='application/pdf',
        as_attachment=True,
        download_name='analysis_report.pdf'
    )

def calculate_stats(analyses):
    if not analyses:
        return {
            "total_reviews": 0,
            "fake_reviews": 0,
            "avg_authenticity": 0,
            "sentiment_counts": {"positive": 0, "negative": 0, "neutral": 0},
            "history": []
        }
        
    total = len(analyses)
    fake_count = sum(1 for a in analyses if a.classification == 'fake')
    avg_authenticity = sum(a.authenticity_score for a in analyses) / total
    
    sentiment_counts = {
        "positive": sum(1 for a in analyses if a.sentiment_label == 'positive'),
        "negative": sum(1 for a in analyses if a.sentiment_label == 'negative'),
        "neutral": sum(1 for a in analyses if a.sentiment_label == 'neutral')
    }
    
    return {
        "total_reviews": total,
        "fake_reviews": fake_count,
        "avg_authenticity": round(avg_authenticity, 2),
        "sentiment_counts": sentiment_counts,
        "history": [{
            "id": a.id,
            "content": a.content[:150] + ("..." if len(a.content) > 150 else ""),
            "classification": a.classification,
            "authenticity_score": a.authenticity_score,
            "sentiment": a.sentiment_label,
            "patterns": a.suspicious_patterns,
            "date": a.created_at.isoformat()
        } for a in analyses[:20]] 
    }

if __name__ == '__main__':
    print("Initializing database...")
    with app.app_context():
        db.create_all()
    print("Backend starting on http://localhost:5000...")
    app.run(debug=True, port=5000)
