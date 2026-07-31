import requests
from core.config import CONFIG
from core.personality import ALICE_PERSONALITY
class Brain:
    def __init__(self):
        if not CONFIG["GROQ_API_KEY"]:
            raise ValueError("GROQ_API_KEY missing in.env")
        self.api_key = CONFIG["GROQ_API_KEY"]
        self.url = "https://api.groq.com/openai/v1/chat/completions"
    def think(self, user_text, memory_context="", mode="normal"):
        from core.personality import FRIENDS_MODE_PROMPT
        sys_prompt = ALICE_PERSONALITY
        if mode == "friends":
            sys_prompt += "\n" + FRIENDS_MODE_PROMPT
        if memory_context:
            sys_prompt += f"\nRecent Memory:\n{memory_context}"
        headers = {"Authorization": f"Bearer {self.api_key}","Content-Type": "application/json"}
        data = {"model": CONFIG["MODEL"],"messages": [{"role": "system", "content": sys_prompt},{"role": "user", "content": user_text}],"temperature": 0.75,"max_tokens": 600}
        resp = requests.post(self.url, headers=headers, json=data, timeout=30)
        resp.raise_for_status()
        return resp.json()["choices"][0]["message"]["content"]
