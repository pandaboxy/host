import subprocess
import shlex
from flask import Flask, request, jsonify
import os

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
SHERLOCK_PATH = os.path.join(BASE_DIR, 'sherlock', 'sherlock.py')
SITES_FILE = os.path.join(BASE_DIR, 'uz_sites.json')

@app.route('/api/search', methods=['POST'])
def search():
    data = request.get_json(force=True)
    username = data.get('username', '').strip()
    if not username:
        return jsonify({'error':'username required'}), 400
    # Build command
    cmd = ['python3', SHERLOCK_PATH, username, '--site', SITES_FILE]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        output = proc.stdout or proc.stderr or ''
        # Limit output size
        if len(output) > 4000:
            output = output[:4000] + '\n...output truncated...'
        return jsonify({'result': output})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)


# Backend configuration