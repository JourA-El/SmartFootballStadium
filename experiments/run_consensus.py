
import sys
import os
import time

# Ajouter le dossier principal du projet
sys.path.append(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

from simulation.stadium_model import StadiumModel
from simulation.consensus import DistributedConsensus


def main():

    # Création du stade
    stadium = StadiumModel()

    try:

        number_of_spectators = 30000

        print("\n===== SMART FOOTBALL STADIUM =====")
        print("Generating", number_of_spectators, "spectators...")

        # Génération des 30 000 supporters
        stadium.generate_spectators(number_of_spectators)

        # Simulation des affectations
        print("\n===== STADIUM SIMULATION =====")

        start_time = time.time()

        stadium.run_simulation()

        simulation_time = time.time() - start_time

        # Création du mécanisme de consensus MQTT
        consensus = DistributedConsensus(
            stadium.gates,
            stadium.mqtt_manager,
            max_iterations=20
        )

        # Lancement du consensus
        consensus_start = time.time()

        consensus_result = consensus.reach_consensus()

        consensus_time = time.time() - consensus_start

        # Résultats de performance
        print("\n===== PERFORMANCE RESULTS =====")
        print("Total spectators:", number_of_spectators)
        print("Number of gates:", len(stadium.gates))
        print("Simulation time:", round(simulation_time, 2), "seconds")
        print("Consensus time:", round(consensus_time, 2), "seconds")
        print("Global congestion:", round(consensus_result, 2), "%")

    finally:

        # Fermeture de MQTT
        stadium.close_mqtt()


if __name__ == "__main__":
    main()
