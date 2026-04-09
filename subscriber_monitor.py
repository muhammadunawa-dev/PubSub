import paho.mqtt.client as mqtt

broker = "broker.hivemq.com"


def on_connect(client, userdata, flags, reason_code, properties):
    print("Subscriber Monitor Connected")

    client.subscribe("server/cpu")
    client.subscribe("server/ram")
    client.subscribe("server/status")


def on_message(client, userdata, message):
    print(f"[MONITOR] {message.topic} -> {message.payload.decode()}")


client = mqtt.Client(
    client_id="subscriber_monitor",
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2
)

client.on_connect = on_connect
client.on_message = on_message

client.connect(broker, 1883)

client.loop_forever()
