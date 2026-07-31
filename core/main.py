import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from brain.llm_engine import Brain
from memory.memory_manager import MemoryManager
print("Initializing A.L.I.C.E")
brain = Brain()
memory = MemoryManager()
print("Alice online, Boss!\n")
while True:
    u = input("You: ").strip()
    if u.lower() in ["exit","bye","quit"]:
        print("\nAlice: Powering down, Boss.\n")
        break
    r = brain.think(u, memory.get_context())
    memory.add(u, r)
    print(f"\nAlice: {r}\n")
