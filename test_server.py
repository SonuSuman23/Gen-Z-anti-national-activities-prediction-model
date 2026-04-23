from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    text = data.get('text', '')
    
    # Simple mock response
    return jsonify({
        'predicted_category': 'Normal Discussion',
        'confidence': 0.85,
        'risk_level': 'Low',
        'analysis': {
            'text_length': len(text),
            'word_count': len(text.split()),
            'has_negative_sentiment': False,
            'has_violent_keywords': False,
            'has_hate_speech': False
        },
        'suggested_actions': ['No action needed', 'Continue monitoring'],
        'important_keywords': ['test', 'analysis', 'content']
    })

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'running'})

if __name__ == '__main__':
    app.run(debug=True, port=5001, host='0.0.0.0')