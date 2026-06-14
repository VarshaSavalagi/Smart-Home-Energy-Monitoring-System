import json
import paho.mqtt.client as mqtt
from python_simulation.logger import init, log

BROKER = "localhost"
TOPIC = "home/energy"

init()

def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())

    print("Received:", data)

    log({
        "time": data["time"],
        "power": data["power"],
        "energy": data["energy"],
        "cost": data["cost"]
    }, data["alert"])

client = mqtt.Client()
client.connect(BROKER, 1883, 60)

client.subscribe(TOPIC)
client.on_message = on_message

client.loop_forever()