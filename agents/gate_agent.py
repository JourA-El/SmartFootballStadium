
from communication.mqtt_manager import MQTTManager


class GateAgent:

    def __init__(self, gate_id, capacity, mqtt_manager=None):
        self.gate_id = gate_id
        self.capacity = capacity
        self.assigned_spectators = 0
        self.mqtt_manager = mqtt_manager

    def has_available_capacity(self):
        return self.assigned_spectators < self.capacity

    def assign_spectator(self):
        if self.has_available_capacity():
            self.assigned_spectators += 1

            # Publish gate information through MQTT
            self.publish_status()

            return True

        return False

    def get_congestion_level(self):
        if self.capacity == 0:
            return 0

        return (self.assigned_spectators / self.capacity) * 100

    def publish_status(self):
        if self.mqtt_manager is not None:
            message = {
                "gate": self.gate_id,
                "assigned": self.assigned_spectators,
                "capacity": self.capacity,
                "congestion": round(self.get_congestion_level(), 2)
            }

            self.mqtt_manager.publish("stadium/gate", message)

    def display_status(self):
        print("Gate:", self.gate_id)
        print("Capacity:", self.capacity)
        print("Assigned spectators:", self.assigned_spectators)
        print("Congestion:", round(self.get_congestion_level(), 2), "%")
