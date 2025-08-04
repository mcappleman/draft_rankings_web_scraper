import re

def normalize_player_key(name, position):
    normalized = re.sub(r'[^a-zA-Z0-9]', '', str(name)).lower()
    pos = str(position).lower()
    return f"{normalized}_{pos}" 