# GuardAI: Fake Review Detection System

## Overview
GuardAI is an advanced AI-powered system designed to detect non-authentic and spam reviews in e-commerce environments. It leverages state-of-the-art NLP models to provide real-time analysis of user sentiments and authenticity.

## Key Features
- **Single Review Analysis**: Instantly analyze any review text.
- **Bulk CSV Analysis**: Batch process thousands of reviews at once.
- **Sentiment Detection**: Classify reviews as Positive, Negative, or Neutral.
- **Pattern Recognition**: Detect suspicious patterns such as excessive capitalization, word repetition, and more.
- **Interactive Dashboard**: Visualize trends and download summary reports.

## AI Engine Specifications
The system utilizes two primary transformer models:
1. **Fake Detector**: `debojit01/fake-review-detector` - A specialized model for distinguishing between computer-generated and original human reviews.
2. **Sentiment Analyzer**: `distilbert-base-uncased-finetuned-sst-2-english` - A high-performance model for accurate sentiment classification.

## Tech Stack
- **Frontend**: React, Vite, Framer Motion, Recharts, Lucide React.
- **Backend**: Flask, Flask-SQLAlchemy, Flask-JWT-Extended.
- **ML Layer**: Hugging Face Transformers, PyTorch.
- **Database**: SQLite.

## Developer
Developed for secure and trustable e-commerce marketplaces.
