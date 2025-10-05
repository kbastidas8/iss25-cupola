import os
NASA_PROXY = os.getenv('NASA_PROXY') or 'http://localhost:5000'
CACHE_DIR = os.path.join(os.path.dirname(__file__), '..', 'cache')
if not os.path.exists(CACHE_DIR):
    os.makedirs(CACHE_DIR, exist_ok=True)
