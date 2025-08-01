import json
import os

CACHE_FILE = "data/query_cache.json"

def save_response(query: str, response: str):
    cache = load_cache()
    cache[query] = response
    with open(CACHE_FILE, "w") as f:
        json.dump(cache, f)

def load_cache():
    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, "r") as f:
            return json.load(f)
    return {}
