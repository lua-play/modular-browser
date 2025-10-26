import json
import os

def load_settings():
    path = os.path.join("data", "settings.json")
    try:
        with open(path, "r") as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading settings: {e}")
        return {}