import json, os

MEM_FILE = "memory/memory.json"

def load_memory():
    if not os.path.exists(MEM_FILE):
        return {"last_command":"","preferences":{}}
    with open(MEM_FILE,"r") as f:
        return json.load(f)

def save_memory(mem):
    with open(MEM_FILE,"w") as f:
        json.dump(mem,f,indent=4)