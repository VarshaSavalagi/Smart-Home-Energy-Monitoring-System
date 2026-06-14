import json

with open("python_simulation/config.json") as f:
    config = json.load(f)

THRESHOLD = config["threshold"]

def check_alert(data):
    if data["power"] > THRESHOLD:
        return "HIGH_LOAD"
    elif data["power"] < 50:
        return "IDLE_WASTE"
    return "NORMAL"