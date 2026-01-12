from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

LANGUAGES = {
    'ta': 'Tamil', 'ml': 'Malayalam', 'te': 'Telugu', 'kn': 'Kannada',
    'hi': 'Hindi', 'en': 'English', 'es': 'Spanish', 'fr': 'French',
    'de': 'German', 'ja': 'Japanese', 'zh': 'Chinese', 'ar': 'Arabic'
}

@app.route('/')
def index():
    return render_template('index.html', languages=LANGUAGES)

@app.route('/translate', methods=['POST'])
def translate():
    data = request.json
    text = data.get('text', '')
    source = data.get('source', 'en')
    target = data.get('target', 'es')
    
    if not text:
        return jsonify({'error': 'No text'}), 400
    
    try:
        # Using free translation API
        url = f'https://api.mymemory.translated.net/get'
        params = {'q': text, 'langpair': f'{source}|{target}'}
        response = requests.get(url, params=params)
        result = response.json()
        
        if result.get('responseStatus') == 200:
            return jsonify({'translated': result['responseData']['translatedText']})
        else:
            return jsonify({'error': 'Translation failed'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
