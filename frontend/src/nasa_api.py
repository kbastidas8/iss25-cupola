import os, requests, hashlib
from urllib.parse import urlencode
from config import NASA_PROXY, CACHE_DIR
BASE = 'https://images-api.nasa.gov'
USE_PROXY = NASA_PROXY is not None and NASA_PROXY != ''
def search_images(query, page=1):
    if USE_PROXY:
        r = requests.get(f"{NASA_PROXY}/search", params={'q':query,'page':page}, timeout=10)
        r.raise_for_status()
        return r.json()
    url = f"{BASE}/search"
    r = requests.get(url, params={'q':query,'media_type':'image','page':page}, timeout=10)
    r.raise_for_status()
    return r.json()
def download_first_image(query, save_folder=CACHE_DIR):
    data = search_images(query)
    items = data.get('collection', {}).get('items', [])
    if not items:
        raise RuntimeError('No images found for query')
    item = items[0]
    nasa_id = item['data'][0]['nasa_id']
    if USE_PROXY:
        r = requests.get(f"{NASA_PROXY}/asset", params={'nasa_id': nasa_id}, timeout=10)
        r.raise_for_status()
        assets = r.json().get('collection',{}).get('items',[])
    else:
        r = requests.get(f"{BASE}/asset/{nasa_id}", timeout=10)
        r.raise_for_status()
        assets = r.json().get('collection',{}).get('items',[])
    image_href = None
    for a in assets:
        href = a.get('href','')
        if href.endswith('.jpg') or href.endswith('.png'):
            image_href = href
            break
    if not image_href:
        links = item.get('links', [])
        if links:
            image_href = links[0].get('href')
    if not image_href:
        raise RuntimeError('No suitable image href')
    h = hashlib.sha1(image_href.encode('utf-8')).hexdigest() + os.path.splitext(image_href)[-1]
    path = os.path.join(save_folder, h)
    if not os.path.exists(path):
        if USE_PROXY:
            r = requests.get(f"{NASA_PROXY}/image", params={'href': image_href}, stream=True, timeout=15)
            r.raise_for_status()
            with open(path, 'wb') as f:
                for chunk in r.iter_content(4096):
                    f.write(chunk)
        else:
            r = requests.get(image_href, timeout=15)
            r.raise_for_status()
            with open(path, 'wb') as f:
                f.write(r.content)
    metadata = item['data'][0]
    return path, metadata
