
import sys
import os
import time

# Ajouter le dossier principal du projet au chemin Python
sys.path.append(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

from simulation.stadium_model import StadiumModel


def main():

    stadium = StadiumModel()

    try:

        # Nombre total de supporters
        number_of_spectators = 30000

        print("\n===== SMART FOOTBALL STADIUM =====")
        print("Generating", number_of_spectators, "spectators...")

        stadium.generate_spectators(number_of_spectators)

        print("Starting simulation...\n")

        start_time = time.time()

        stadium.run_simulation()

        end_time = time.time()

        execution_time = end_time - start_time

        print("\n===== PERFORMANCE RESULTS =====")
        print("Number of spectators:", number_of_spectators)
        print("Execution time:", round(execution_time, 2), "seconds")

    finally:

        stadium.close_mqtt()


if __name__ == "__main__":
    main()
