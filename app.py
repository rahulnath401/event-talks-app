import requests
import xml.etree.ElementTree as ET
from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

FEED_URL = 'https://docs.cloud.google.com/feeds/bigquery-release-notes.xml'

def fetch_notes():
    response = requests.get(FEED_URL)
    response.raise_for_status()
    root = ET.fromstring(response.text)
    notes = []
    for entry in root.findall('{http://www.w3.org/2005/Atom}entry'):
        title_el = entry.find('{http://www.w3.org/2005/Atom}title')
        link_el = entry.find('{http://www.w3.org/2005/Atom}link')
        updated_el = entry.find('{http://www.w3.org/2005/Atom}updated')
        summary_el = entry.find('{http://www.w3.org/2005/Atom}summary')
        note = {
            'title': title_el.text if title_el is not None else '',
            'link': link_el.attrib.get('href') if link_el is not None else '',
            'updated': updated_el.text if updated_el is not None else '',
            'summary': summary_el.text if summary_el is not None else ''
        }
        notes.append(note)
    return notes

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/notes')
def api_notes():
    notes = fetch_notes()
    return jsonify(notes)

# Placeholder endpoint – real Twitter integration could be added later
@app.route('/tweet', methods=['POST'])
def tweet():
    # Expect JSON {"text": "..."}. For now just echo back.
    data = request.get_json(silent=True) or {}
    return jsonify({'status': 'received', 'text': data.get('text', '')})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
