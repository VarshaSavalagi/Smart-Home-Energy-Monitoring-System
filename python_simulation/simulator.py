import random
from datetime import datetime

appliances = {
    "Fan": 70,
    "Light": 20,
    "AC": 1500,
    "Fridge": 300
}

def generate_state(hour):
    state = {}
    for device in appliances:
        if device == "AC":
            state[device] = 1 if 18 <= hour <= 23 else 0
        elif device == "Fridge":
            state[device] = random.choice([0, 1])
        else:
            state[device] = random.choice([0, 1])
    return state

def simulate():
    now = datetime.now()
    state = generate_state(now.hour)

    total_power = sum(appliances[d] for d in state if state[d])

    return {
        "time": now,
        "state": state,
        "power": total_power
    }