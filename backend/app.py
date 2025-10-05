from flask import Flask, request, jsonify, Response
import requests, os
from cachetools import TTLCache
from dotenv import load_dotenv
from urllib.parse import urlparse, quote

load_dotenv()
NASA_API_KEY = os.getenv('NASA_API_KEY') or 'DEMO_KEY'
BASE = 'https://images-api.nasa.gov'

app = Flask(__name__)
cache = TTLCache(maxsize=500, ttl=60*60*6)  # 6h cache

def cached_get(url, params=None, key=None):
    cache_key = key or (url + (str(params) if params else ''))
    if cache_key in cache:
        return cache[cache_key]
    r = requests.get(url, params=params, timeout=15)
    r.raise_for_status()
    cache[cache_key] = r.json()
    return cache[cache_key]

@app.route('/search')
def search():
    q = request.args.get('q','')
    page = request.args.get('page','1')
    url = f"{BASE}/search"
    params = {"q": q, "media_type": "image", "page": page}
    data = cached_get(url, params=params, key=f"search:{q}:{page}")
    return jsonify(data)

@app.route('/asset')
def asset():
    nasa_id = request.args.get('nasa_id')
    if not nasa_id:
        return jsonify({"error":"nasa_id required"}), 400
    url = f"{BASE}/asset/{quote(nasa_id)}"
    data = cached_get(url, key=f"asset:{nasa_id}")
    return jsonify(data)

@app.route('/image')
def image_proxy():
    href = request.args.get('href')
    if not href:
        return jsonify({"error":"href required"}), 400
    parsed = urlparse(href)
    if parsed.scheme not in ('http','https'):
        return jsonify({"error":"invalid href"}), 400
    resp = requests.get(href, stream=True, timeout=20)
    def generate():
        for chunk in resp.iter_content(4096):
            yield chunk
    return Response(generate(), content_type=resp.headers.get('content-type','application/octet-stream'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
