import paho.mqtt.client as mqtt

broker = "broker.hivemq.com"

def on_connect(client, userdata, flags, reason_code, properties):

    client.subscribe("server/#")


def on_message(client, userdata, message):
    data = message.payload.decode()

    if "CPU" in data:
        value = float(data.split(":")[1].replace("%",""))
        if value > 50:
            print("⚠️ WARNING CPU HIGH:", value)

    if "RAM" in data:
        value = float(data.split(":")[1].replace("%",""))
        if value > 50:
            print("⚠️ WARNING RAM HIGH:", value)


client = mqtt.Client(
    client_id="subscriber_alert",
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2
)

client.on_connect = on_connect
client.on_message = on_message

client.connect(broker, 1883)

client.loop_forever()
