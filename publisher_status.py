import paho.mqtt.client as mqtt
import time
import datetime

broker = "broker.hivemq.com"
topic = "server/status"

client = mqtt.Client(
    client_id="publisher_status",
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2
)

client.connect(broker)

while True:
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    message = f"Server running normally at {now}"

    client.publish(topic, message)

    print("Sent:", message)

    time.sleep(10)
