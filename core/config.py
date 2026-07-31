import os
from dotenv import load_dotenv
load_dotenv()
CONFIG = {
    "NAME": "Alice",
    "MODEL": "llama-3.3-70b-versatile",
    "GROQ_API_KEY": os.getenv("GROQ_API_KEY"),
    "SHORT_MEMORY": "memory/short_term.json",
}
