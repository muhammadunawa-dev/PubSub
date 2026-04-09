import paho.mqtt.client as mqtt
import time
import psutil

broker = "broker.hivemq.com"
topic = "server/cpu"

client = mqtt.Client(
    client_id="publisher_cpu",
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2
)

client.connect(broker)

while True:
    cpu = psutil.cpu_percent()
    message = f"CPU Usage: {cpu}%"

    client.publish(topic, message)
    print("Sent:", message)

    time.sleep(5)
