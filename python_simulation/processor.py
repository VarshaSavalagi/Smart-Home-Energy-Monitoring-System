import json

with open("python_simulation/config.json") as f:
    config = json.load(f)

TARIFF = config["tariff"]

energy_total = 0

def process(data):
    global energy_total

    power = data["power"]

    energy = power / 1000 / 3600
    energy_total += energy

    cost = energy_total * TARIFF

    data.update({
        "energy": energy_total,
        "cost": cost
    })

    return data