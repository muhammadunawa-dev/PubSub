import paho.mqtt.client as mqtt
import time
import psutil

broker = "broker.hivemq.com"
topic = "server/ram"

client = mqtt.Client(
    client_id="publisher_ram",
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2
)

client.connect(broker)

while True:
    ram = psutil.virtual_memory().percent
    message = f"RAM Usage: {ram}%"

    client.publish(topic, message)
    print("Sent:", message)

    time.sleep(5)
