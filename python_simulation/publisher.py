import json
import time
import paho.mqtt.client as mqtt

from python_simulation.simulator import simulate
from python_simulation.processor import process
from python_simulation.alert_engine import check_alert

BROKER = "localhost"
TOPIC = "home/energy"

client = mqtt.Client()
client.connect(BROKER, 1883, 60)

while True:
    data = simulate()
    data = process(data)
    alert = check_alert(data)

    data["alert"] = alert

    payload = json.dumps({
        "time": str(data["time"]),
        "power": data["power"],
        "energy": data["energy"],
        "cost": data["cost"],
        "alert": data["alert"]
    })

    client.publish(TOPIC, payload)
    print("Published:", payload)

    time.sleep(1)