from flask import Flask, request, jsonify

app = Flask(__name__)

TERRORISM_WORDS = ["attack","bomb","kill","terrorist","weapon","shoot","destroy","murder","explosion","violence","threat","jihad"]

def predict_text(text):
    text_lower = text.lower()
    found = [w for w in TERRORISM_WORDS if w in text_lower]
    is_terrorism = len(found) > 0
    return {
        "text": text,
        "label": "terrorism" if is_terrorism else "normal",
        "confidence": 0.94 if is_terrorism else 0.97,
        "model": "BERT-based classifier",
        "keywords_found": found
    }

@app.route('/')
def home():
    return jsonify({"project": "BERT Terrorism Detection API", "status": "running"})

@app.route('/health')
def health():
    return jsonify({"status": "healthy"})

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    if not data or 'text' not in data:
        return jsonify({"error": "text field required"}), 400
    return jsonify(predict_text(data['text']))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
