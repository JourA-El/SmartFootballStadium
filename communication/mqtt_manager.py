
import json
import paho.mqtt.client as mqtt


class MQTTManager:

    def __init__(self, broker="localhost", port=1883):

        self.broker = broker
        self.port = port
        self.received_messages = []

        self.client = mqtt.Client(
            callback_api_version=mqtt.CallbackAPIVersion.VERSION2
        )

        self.client.on_message = self.on_message

    def connect(self):

        try:
            self.client.connect(self.broker, self.port, 60)
            self.client.loop_start()

            print("MQTT connected successfully!")
            return True

        except Exception as error:
            print("MQTT connection error:", error)
            return False

    def publish(self, topic, message):

        payload = json.dumps(message)

        result = self.client.publish(topic, payload)
        result.wait_for_publish(timeout=5)

        if result.rc == mqtt.MQTT_ERR_SUCCESS:
            print("Message sent:", topic)
        else:
            print("Message sending failed.")

    def subscribe(self, topic):

        result = self.client.subscribe(topic)

        if result[0] == mqtt.MQTT_ERR_SUCCESS:
            print("Subscribed to:", topic)

    def on_message(self, client, userdata, msg):

        try:
            message = json.loads(msg.payload.decode())

        except (json.JSONDecodeError, UnicodeDecodeError):
            message = msg.payload.decode(errors="replace")

        self.received_messages.append({
            "topic": msg.topic,
            "message": message
        })

        print("Message received:", msg.topic)
        print("Content:", message)

    def disconnect(self):

        self.client.loop_stop()
        self.client.disconnect()
        print("MQTT disconnected.")
