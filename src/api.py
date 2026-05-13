from flask import Flask, request, jsonify
from flask_cors import CORS
import re
import logging
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

def clean_text(text):
    if not isinstance(text, str):
        return ""
    text = re.sub(r'http\S+|www\S+|https\S+', '', text)
    text = re.sub(r'@\w+', '', text)
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    return text.lower().strip()

def simple_sentiment(text):
    positive_words = ['love', 'amazing', 'great', 'good', 'fantastic', 'awesome', 'perfect', 'best', 'excellent']
    negative_words = ['hate', 'terrible', 'worst', 'bad', 'horrible', 'awful', 'disappointed', 'poor', 'sucks']
    
    pos = sum(1 for w in positive_words if w in text)
    neg = sum(1 for w in negative_words if w in text)
    
    if pos > neg:
        return 'positive', 0.8
    elif neg > pos:
        return 'negative', 0.8
    return 'neutral', 0.5

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()}), 200

@app.route('/predict', methods=['POST'])
def predict():
    if not request.is_json:
        return jsonify({'error': 'Request must be JSON'}), 400
    
    data = request.get_json()
    if 'text' not in data:
        return jsonify({'error': 'Missing text field'}), 400
    
    tweet = data['text'].strip()
    if not tweet:
        return jsonify({'error': 'Empty text'}), 400
    
    cleaned = clean_text(tweet)
    sentiment, confidence = simple_sentiment(cleaned)
    
    return jsonify({
        'sentiment': sentiment,
        'confidence': confidence,
        'original_text': tweet,
        'cleaned_text': cleaned
    }), 200

@app.route('/batch_predict', methods=['POST'])
def batch_predict():
    if not request.is_json:
        return jsonify({'error': 'Request must be JSON'}), 400
    
    data = request.get_json()
    if 'texts' not in data:
        return jsonify({'error': 'Missing texts array'}), 400
    
    results = []
    for text in data['texts']:
        if text and text.strip():
            cleaned = clean_text(text)
            sentiment, confidence = simple_sentiment(cleaned)
            results.append({'text': text[:100], 'sentiment': sentiment, 'confidence': confidence})
    
    return jsonify({'count': len(results), 'results': results}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
