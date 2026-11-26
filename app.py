from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import re

app = Flask(__name__)
CORS(app)

@app.route('/api/download', methods=['POST'])
def get_video():
    data = request.json
    url = data.get('url')
    
    if not url:
        return jsonify({'error': 'URL tidak boleh kosong'}), 400

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        html = response.text

        mp4_links = re.findall(r'(https://[^"\\]+?\.mp4)', html)
        
        if not mp4_links:
            return jsonify({'error': 'Link video tidak ditemukan'}), 404

        no_wm_links = [link for link in mp4_links if 'watermark' not in link.lower() and 'wm' not in link.lower()]
        final_url = no_wm_links[0] if no_wm_links else mp4_links[0]
        
        return jsonify({
            'noWatermarkUrl': final_url,
            'status': 'success'
        })

    except Exception as e:
        return jsonify({'error': f'Gagal memproses: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
