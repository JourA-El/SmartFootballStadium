
from communication.mqtt_manager import MQTTManager
import time

mqtt_manager = MQTTManager()

def on_message(client, userdata, msg):
    print("\nMessage received!")
    print("Topic:", msg.topic)
    print("Content:", msg.payload.decode())

mqtt_manager.client.on_message = on_message

if mqtt_manager.connect():
    mqtt_manager.subscribe("stadium/gate")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        mqtt_manager.disconnect()
