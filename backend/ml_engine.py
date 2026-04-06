import re
from collections import Counter

class MLEngine:
    def __init__(self):
        # We'll initialize these lazily to avoid loading them if not needed during setup
        self.fake_classifier = None
        self.sentiment_classifier = None

    def _load_models(self):
        from transformers import pipeline
        if self.fake_classifier is None:
            # Specific model for fake review detection
            try:
                self.fake_classifier = pipeline("text-classification", model="debojit01/fake-review-detector")
            except Exception as e:
                print(f"Error loading fake detector: {e}")
                # Fallback to a simpler model if needed or error out
                
        if self.sentiment_classifier is None:
            try:
                self.sentiment_classifier = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")
            except Exception as e:
                print(f"Error loading sentiment analysis: {e}")

    def analyze_review(self, text):
        if not text:
            return None
            
        self._load_models()
        
        # Fake detection
        # Note: 'debojit01/fake-review-detector' uses 'OR' for Original and 'CG' for Computer Generated (fake)
        fake_result = self.fake_classifier(text)[0]
        label = fake_result['label']
        score = fake_result['score']
        
        # Map labels to human-readable format
        if label == "OR":
            classification = "genuine"
            authenticity_score = score * 100
        else:
            classification = "fake"
            authenticity_score = (1 - score) * 100 if label == "CG" else (score * 100)
            # If score is for 'CG', then authenticity is 1 - score.
            if label == "CG":
                 authenticity_score = (1 - score) * 100
                 
        # Sentiment analysis
        sentiment_result = self.sentiment_classifier(text)[0]
        sentiment_label = sentiment_result['label'].lower()
        sentiment_score = sentiment_result['score']
        
        # Suspicious patterns
        patterns = self.detect_patterns(text)
        
        return {
            "authenticity_score": round(authenticity_score, 2),
            "classification": classification,
            "sentiment_label": sentiment_label,
            "sentiment_score": round(sentiment_score, 4),
            "suspicious_patterns": patterns
        }

    def detect_patterns(self, text):
        patterns = []
        if not text: return patterns
        
        # 1. Repetitive words
        words = re.findall(r'\w+', text.lower())
        word_counts = Counter(words)
        total_words = len(words)
        if total_words > 0:
            # If any non-common word is repeated many times
            stop_words = {'the', 'a', 'and', 'is', 'it', 'this', 'that', 'with', 'to', 'for', 'in', 'of'}
            for word, count in word_counts.items():
                if word not in stop_words and count > 3 and (count / total_words) > 0.2:
                    patterns.append(f"High repetition of word: '{word}'")
        
        # 2. Excessive punctuation/Capitalization
        caps_ratio = len(re.findall(r'[A-Z]', text)) / len(text) if len(text) > 0 else 0
        if caps_ratio > 0.4 and len(text) > 20:
            patterns.append("Excessive capitalization")
            
        exclamation_count = text.count('!')
        if exclamation_count > 5:
            patterns.append("Excessive use of exclamation marks")
            
        # 3. Very short length
        if total_words < 5:
            patterns.append("Review is unusually short")
            
        return patterns

ml_engine = MLEngine()
