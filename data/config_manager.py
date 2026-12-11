import json
from pathlib import Path

CONFIG_PATH = Path("data/config.json")

def load_config():
    with open(CONFIG_PATH, "r", encoding="utf-8") as config:
        return json.load(config)
    
def save_config(config):
    with open(CONFIG_PATH, "w", encoding="utf-8") as config_file:
        # Insert config into the open config_file
        json.dump(config, config_file, indent=4, ensure_ascii=False) 
        # indent=4 - format with 4-space indentation
        # ensure_ascii=False - to keep symbols like ← in a readable format