
import os
import sys
import time

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from simulation.stadium_model import StadiumModel
from simulation.congestion_game import CongestionGame
from simulation.consensus import DistributedConsensus


def main():

    start_time = time.time()

    print("\n===== SMART STADIUM INTEGRATION TEST =====")

    # =========================================
    # TEST 1: INITIAL SIMULATION
    # =========================================

    print("\n1. RUNNING INITIAL SIMULATION")

    stadium1 = StadiumModel()

    try:
        stadium1.generate_spectators(30000)
        stadium1.run_simulation()

        simulation_assigned = sum(
            gate.assigned_spectators
            for gate in stadium1.gates
        )

        print(
            "\nInitial simulation assigned:",
            simulation_assigned
        )

    finally:
        stadium1.close_mqtt()

    # =========================================
    # TEST 2: CONGESTION GAME
    # =========================================

    print("\n2. RUNNING CONGESTION GAME")

    stadium2 = StadiumModel()

    try:
        stadium2.generate_spectators(30000)

        game = CongestionGame(stadium2)
        game.run()

        congestion_assigned = sum(
            gate.assigned_spectators
            for gate in stadium2.gates
        )

        print(
            "\nCongestion Game assigned:",
            congestion_assigned
        )

    finally:
        stadium2.close_mqtt()

    # =========================================
    # TEST 3: MQTT CONSENSUS
    # =========================================

    print("\n3. RUNNING MQTT CONSENSUS")

    stadium3 = StadiumModel()

    try:
        stadium3.generate_spectators(30000)
        stadium3.run_simulation()

        consensus = DistributedConsensus(
            stadium3.gates,
            stadium3.mqtt_manager
        )

        global_congestion = consensus.reach_consensus()

    finally:
        stadium3.close_mqtt()

    # =========================================
    # FINAL SUMMARY
    # =========================================

    print("\n===== INTEGRATION SUMMARY =====")

    print("Initial simulation assigned:", simulation_assigned)
    print("Congestion Game assigned:", congestion_assigned)
    print("Global congestion:", global_congestion, "%")

    print(
        "Total execution time:",
        round(time.time() - start_time, 2),
        "seconds"
    )

    print("\nINTEGRATION TEST FINISHED.")


if __name__ == "__main__":
    main()
