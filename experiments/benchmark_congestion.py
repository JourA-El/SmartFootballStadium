
import sys
import csv
import time
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from simulation.stadium_model import StadiumModel
from simulation.congestion_game import CongestionGame


POPULATIONS = [1000, 5000, 10000, 20000, 30000]


def run_experiment(number_of_spectators):

    print("\n" + "=" * 55)
    print(f"CONGESTION GAME: {number_of_spectators} SPECTATORS")
    print("=" * 55)

    stadium = StadiumModel()

    try:

        # Génération des supporters
        with redirect_stdout(StringIO()):
            stadium.generate_spectators(number_of_spectators)

        # Création du jeu
        game = CongestionGame(
            stadium,
            max_rounds=10
        )

        # Mesure du temps d'exécution
        start_time = time.perf_counter()

        with redirect_stdout(StringIO()):
            game.run()

        execution_time = time.perf_counter() - start_time

        # Résultats
        accepted = len(game.assignments)
        rejected = number_of_spectators - accepted

        acceptance_rate = (
            accepted / number_of_spectators * 100
            if number_of_spectators else 0
        )

        gate_loads = [
            gate.assigned_spectators
            for gate in stadium.gates
        ]

        average_congestion = (
            sum(gate_loads)
            / sum(gate.capacity for gate in stadium.gates)
            * 100
        )

        maximum_congestion = max(
            (
                gate.assigned_spectators / gate.capacity * 100
                for gate in stadium.gates
            ),
            default=0
        )

        gates_valid = all(
            gate.assigned_spectators <= gate.capacity
            for gate in stadium.gates
        )

        sectors_valid = all(
            sector.assigned_spectators <= sector.capacity
            for sector in stadium.sectors
        )

        slots_valid = all(
            count <= stadium.slot_capacity
            for count in stadium.slots.values()
        )

        capacities_valid = (
            gates_valid and sectors_valid and slots_valid
        )

        # Vérification de l'ontologie
        ontology = stadium.stadium_ops.ontology_manager

        ontology_matches = all(
            ontology.gates[gate.gate_id].assignedCount[0]
            == gate.assigned_spectators
            for gate in stadium.gates
        )

        ontology_matches = ontology_matches and all(
            ontology.sectors[sector.sector_id].assignedCount[0]
            == sector.assigned_spectators
            for sector in stadium.sectors
        )

        ontology_matches = ontology_matches and all(
            ontology.slots[slot].assignedCount[0] == count
            for slot, count in stadium.slots.items()
        )

        result = {
            "spectators": number_of_spectators,
            "accepted": accepted,
            "rejected": rejected,
            "acceptance_rate_percent": round(acceptance_rate, 2),
            "execution_time_seconds": round(execution_time, 3),
            "average_gate_congestion_percent": round(
                average_congestion, 2
            ),
            "maximum_gate_congestion_percent": round(
                maximum_congestion, 2
            ),
            "capacities_respected": capacities_valid,
            "ontology_matches_python": ontology_matches
        }

        print("Accepted:", accepted)
        print("Rejected:", rejected)
        print("Acceptance rate:", round(acceptance_rate, 2), "%")
        print("Execution time:", round(execution_time, 3), "seconds")
        print("Average gate congestion:", round(average_congestion, 2), "%")
        print("Maximum gate congestion:", round(maximum_congestion, 2), "%")
        print("Capacities respected:", capacities_valid)
        print("Ontology matches Python:", ontology_matches)

        return result

    finally:
        stadium.close_mqtt()


def main():

    print("\n===== CONGESTION GAME BENCHMARK =====")

    results = []

    for population in POPULATIONS:

        result = run_experiment(population)
        results.append(result)

    results_directory = PROJECT_ROOT / "results"
    results_directory.mkdir(exist_ok=True)

    output_file = (
        results_directory / "congestion_benchmark_results.csv"
    )

    with open(
        output_file,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(results[0].keys())
        )

        writer.writeheader()
        writer.writerows(results)

    print("\n===== BENCHMARK SUMMARY =====")

    for result in results:

        print(
            f"{result['spectators']:>6} spectators | "
            f"{result['accepted']:>6} accepted | "
            f"{result['execution_time_seconds']:>8.3f} seconds"
        )

    print("\nResults saved to:")
    print(output_file)


if __name__ == "__main__":
    main()
