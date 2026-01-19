import json
import os

RULES_PATH = "config/rules.json"

def load_rules():
    with open(RULES_PATH, "r") as f:
        return json.load(f)

RULES = load_rules()

def get_category(filename):
    ext = os.path.splitext(filename)[1].lower()

    for category, extensions in RULES.items():
        if ext in extensions:
            return category

    return "Others"
