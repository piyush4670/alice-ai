import json, os
from datetime import datetime
class MemoryManager:
    def __init__(self, path="memory/short_term.json"):
        self.path = path
        os.makedirs("memory", exist_ok=True)
        if not os.path.exists(self.path):
            with open(self.path, 'w') as f: json.dump([], f)
    def get_context(self, n=10):
        try:
            with open(self.path, 'r') as f: data = json.load(f)
            return "\n".join([f"Boss: {x['user']} | Alice: {x['alice']}" for x in data[-n:]]) if data else "No memory"
        except: return "No memory"
    def add(self, user, alice):
        try:
            with open(self.path, 'r') as f: data = json.load(f)
        except: data = []
        data.append({"user": user, "alice": alice, "time": datetime.now().isoformat()})
        with open(self.path, 'w') as f: json.dump(data[-100:], f, indent=2)
