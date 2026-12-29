
import sys
import os

# Ajouter la racine du projet
PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

sys.path.append(PROJECT_ROOT)

from communication.mqtt_manager import MQTTManager
from simulation.consensus import DistributedConsensus


class TestGateAgent:

    def __init__(self, gate_id, assigned, capacity=5000):
        self.gate_id = gate_id
        self.assigned_spectators = assigned
        self.capacity = capacity


def main():

    print("\n===== CONSENSUS CONVERGENCE TEST =====")

    # Six agents avec des congestions différentes
    gates = [
        TestGateAgent("Gate A", 1000),
        TestGateAgent("Gate B", 2000),
        TestGateAgent("Gate C", 3000),
        TestGateAgent("Gate D", 4000),
        TestGateAgent("Gate E", 5000),
        TestGateAgent("Gate F", 0)
    ]

    print("\n===== INITIAL CONGESTION =====")

    initial_values = []

    for gate in gates:

        congestion = (
            gate.assigned_spectators
            / gate.capacity
            * 100
        )

        initial_values.append(congestion)

        print(f"{gate.gate_id}: {congestion:.2f}%")

    expected_average = (
        sum(initial_values) / len(initial_values)
    )

    print(
        "\nExpected average:",
        round(expected_average, 4),
        "%"
    )

    # Connexion MQTT
    mqtt_manager = MQTTManager()

    if not mqtt_manager.connect():
        print("MQTT connection failed.")
        return

    try:

        consensus = DistributedConsensus(
            agents=gates,
            mqtt_manager=mqtt_manager,
            max_iterations=100,
            tolerance=0.0001
        )

        result = consensus.reach_consensus()

        print("\n===== TEST VALIDATION =====")

        if result is None:

            print("FAIL: Consensus communication failed.")
            return

        # Vérification de la conservation de la moyenne
        average_error = abs(
            result - expected_average
        )

        print(
            "Expected average:",
            round(expected_average, 4),
            "%"
        )

        print(
            "Calculated average:",
            round(result, 4),
            "%"
        )

        print(
            "Average error:",
            f"{average_error:.8f}"
        )

        if average_error < 0.0001:
            print("PASS: Average is preserved.")
        else:
            print("FAIL: Average is not preserved.")

        # Vérification de la convergence finale
        values = list(consensus.local_values.values())

        final_difference = max(values) - min(values)

        print(
            "Final difference:",
            f"{final_difference:.8f}"
        )

        # Seuil final de convergence
        convergence_tolerance = 0.001

        if final_difference < convergence_tolerance:
            print("PASS: Agents converged.")
        else:
            print("FAIL: Agents did not converge.")

        print("\n===== FINAL TEST SUMMARY =====")

        if (
            average_error < 0.0001
            and final_difference < convergence_tolerance
        ):
            print("ALL TESTS PASSED!")
        else:
            print("SOME TESTS FAILED.")

    finally:

        mqtt_manager.disconnect()


if __name__ == "__main__":
    main()
