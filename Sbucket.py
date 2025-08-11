import json
import os

LOCAL_FILE = 'vocab_hebrew.json'

def load_vocab():
    """Load vocabulary data from local JSON file."""
    if os.path.exists(LOCAL_FILE):
        with open(LOCAL_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def save_vocab(data):
    """Save vocabulary data to local JSON file."""
    with open(LOCAL_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)