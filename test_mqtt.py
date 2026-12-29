
from communication.mqtt_manager import MQTTManager

mqtt_manager = MQTTManager()

if mqtt_manager.connect():
    mqtt_manager.publish(
        "stadium/gate",
        {
            "gate": "Gate A",
            "assigned": 25,
            "capacity": 50
        }
    )

    mqtt_manager.disconnect()
