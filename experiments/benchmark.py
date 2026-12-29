
import sys
import csv
import time
import statistics
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO

# Ajouter le dossier principal du projet
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from simulation.stadium_model import StadiumModel


# Tailles des populations à tester
POPULATIONS = [1000, 5000, 10000, 20000, 30000]


def run_experiment(number_of_spectators):

    print("\n" + "=" * 55)
    print(f"BENCHMARK: {number_of_spectators} SPECTATORS")
    print("=" * 55)

    stadium = StadiumModel()

    try:

        # Réinitialiser les compteurs de l'ontologie
        stadium.stadium_ops.ontology_manager.reset_counts()

        # Générer et exécuter la simulation
        start_time = time.perf_counter()

        # Éviter d'afficher tous les détails de chaque simulation
        with redirect_stdout(StringIO()):

            stadium.generate_spectators(number_of_spectators)
            stadium.run_simulation()

        execution_time = time.perf_counter() - start_time

        # Nombre de supporters acceptés
        accepted_spectators = [
            spectator
            for spectator in stadium.spectators
            if spectator.selected_gate is not None
        ]

        accepted = len(accepted_spectators)
        rejected = number_of_spectators - accepted

        # Statistiques d'accessibilité
        reduced_mobility = [
            spectator
            for spectator in stadium.spectators
            if spectator.priority == "reduced_mobility"
        ]

        reduced_accepted = sum(
            spectator.selected_sector is not None
            for spectator in reduced_mobility
        )

        # Taux d'affectation
        acceptance_rate = (
            accepted / number_of_spectators * 100
            if number_of_spectators > 0 else 0
        )

        # Congestion des portes
        gate_loads = [
            gate.assigned_spectators
            for gate in stadium.gates
        ]

        average_gate_congestion = (
            sum(gate_loads)
            / sum(gate.capacity for gate in stadium.gates)
            * 100
        )

        maximum_gate_congestion = max(
            (
                gate.assigned_spectators / gate.capacity * 100
                for gate in stadium.gates
            ),
            default=0
        )

        gate_distribution_std = statistics.pstdev(gate_loads)

        # Vérification des capacités
        gates_valid = all(
            gate.assigned_spectators <= gate.capacity
            for gate in stadium.gates
        )

        sectors_valid = all(
            sector.assigned_spectators <= sector.capacity
            for sector in stadium.sectors
        )

        slots_valid = all(
            assigned <= stadium.slot_capacity
            for assigned in stadium.slots.values()
        )

        capacities_valid = (
            gates_valid and sectors_valid and slots_valid
        )

        result = {
            "spectators": number_of_spectators,
            "accepted": accepted,
            "rejected": rejected,
            "acceptance_rate_percent": round(acceptance_rate, 2),
            "reduced_mobility_total": len(reduced_mobility),
            "reduced_mobility_accepted": reduced_accepted,
            "execution_time_seconds": round(execution_time, 3),
            "average_gate_congestion_percent": round(
                average_gate_congestion, 2
            ),
            "maximum_gate_congestion_percent": round(
                maximum_gate_congestion, 2
            ),
            "gate_distribution_std": round(
                gate_distribution_std, 2
            ),
            "capacities_respected": capacities_valid
        }

        print("Total spectators:", number_of_spectators)
        print("Accepted:", accepted)
        print("Rejected:", rejected)
        print("Acceptance rate:", round(acceptance_rate, 2), "%")
        print("Reduced mobility accepted:", reduced_accepted)
        print("Execution time:", round(execution_time, 3), "seconds")
        print(
            "Average gate congestion:",
            round(average_gate_congestion, 2), "%"
        )
        print(
            "Maximum gate congestion:",
            round(maximum_gate_congestion, 2), "%"
        )
        print("Capacities respected:", capacities_valid)

        return result

    finally:

        stadium.close_mqtt()


def main():

    print("\n==========================================")
    print(" SMART FOOTBALL STADIUM - BENCHMARK")
    print("==========================================")

    results = []

    for population in POPULATIONS:

        result = run_experiment(population)
        results.append(result)

    # Créer le dossier results s'il n'existe pas
    results_directory = PROJECT_ROOT / "results"
    results_directory.mkdir(exist_ok=True)

    # Enregistrer les résultats dans un CSV
    output_file = results_directory / "benchmark_results.csv"

    fieldnames = list(results[0].keys())

    with open(
        output_file,
        mode="w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(results)

    print("\n==========================================")
    print(" BENCHMARK SUMMARY")
    print("==========================================")

    for result in results:

        print(
            f"{result['spectators']:>6} spectators | "
            f"{result['accepted']:>6} accepted | "
            f"{result['execution_time_seconds']:>8.3f} seconds"
        )

    print("\nResults saved successfully:")
    print(output_file)


if __name__ == "__main__":
    main()
