
import os
import sys
import time

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from simulation.stadium_model import StadiumModel
from simulation.congestion_game import CongestionGame


def main():

    start_time = time.time()

    print("\n===== CONGESTION GAME EXPERIMENT =====")

    stadium = StadiumModel()

    try:

        # 1. Generate spectators
        print("\n1. GENERATING SPECTATORS")

        stadium.generate_spectators(10000)

        # 2. Run congestion game
        print("\n2. RUNNING CONGESTION GAME")

        game = CongestionGame(
            stadium,
            max_rounds=10
        )

        game.run()

        # 3. Additional results
        print("\n===== EXPERIMENT SUMMARY =====")

        print("Total spectators:", len(stadium.spectators))
        print("Assigned spectators:", len(game.assignments))
        print(
            "Rejected spectators:",
            len(stadium.spectators) - len(game.assignments)
        )

        print("\n===== GATE OCCUPANCY =====")

        for gate in stadium.gates:

            percentage = (
                gate.assigned_spectators / gate.capacity
            ) * 100

            print(
                f"{gate.gate_id}: "
                f"{gate.assigned_spectators}/{gate.capacity} "
                f"({percentage:.2f}%)"
            )

        print("\n===== EXECUTION TIME =====")

        execution_time = time.time() - start_time

        print(f"Execution time: {execution_time:.2f} seconds")

    finally:

        stadium.close_mqtt()

    print("\n===== EXPERIMENT FINISHED =====")


if __name__ == "__main__":
    main()
