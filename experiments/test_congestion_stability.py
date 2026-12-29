
import os
import sys
import time

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from simulation.stadium_model import StadiumModel
from simulation.congestion_game import CongestionGame


def verify_stability(game):

    print("\n===== NASH STABILITY VERIFICATION =====")

    profitable_deviations = 0
    checked_spectators = 0
    missing_old_strategies = 0
    restoration_errors = 0

    for spectator in game.stadium.spectators:

        old_option = game.assignments.get(spectator.agent_id)

        if old_option is None:
            continue

        old_option = old_option.copy()

        # Retirer temporairement le supporter
        removed = game.remove_assignment(spectator)

        if not removed:
            restoration_errors += 1
            print(
                "WARNING: Could not remove spectator:",
                spectator.agent_id
            )
            continue

        try:
            # Calculer les stratégies possibles
            # en maintenant les autres affectations fixes.
            options = game.get_options(spectator)

            old_strategy = next(
                (
                    option for option in options
                    if option["gate"] == old_option["gate"]
                    and option["sector"] == old_option["sector"]
                    and option["slot"] == old_option["slot"]
                ),
                None
            )

            if old_strategy is None:

                missing_old_strategies += 1

                print(
                    "WARNING: Previous strategy unavailable for:",
                    spectator.agent_id
                )

                continue

            # Utilité de l'ancienne stratégie
            old_utility = game.utility(
                spectator,
                old_strategy
            )

            # Recherche de la meilleure stratégie
            best_option = max(
                options,
                key=lambda option: game.utility(
                    spectator,
                    option
                )
            )

            best_utility = game.utility(
                spectator,
                best_option
            )

            checked_spectators += 1

            # Tolérance numérique pour la comparaison
            if best_utility > old_utility + 1e-9:

                profitable_deviations += 1

        finally:

            # Restaurer impérativement l'affectation initiale
            restored = game.assign(spectator, old_option)

            if not restored:

                restoration_errors += 1

                print(
                    "WARNING: Could not restore spectator:",
                    spectator.agent_id
                )

    print("\n===== STABILITY TEST RESULTS =====")

    print("Spectators checked:", checked_spectators)
    print("Missing old strategies:", missing_old_strategies)
    print("Profitable deviations:", profitable_deviations)
    print("Restoration errors:", restoration_errors)

    if profitable_deviations == 0 and restoration_errors == 0:

        print(
            "No profitable unilateral deviation found "
            "among checked spectators."
        )

    elif profitable_deviations > 0:

        print(
            "Some spectators have a better available strategy."
        )

    return profitable_deviations


def verify_capacities(stadium):

    print("\n===== CAPACITY VERIFICATION =====")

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

    print("Gate capacities respected:", gates_valid)
    print("Sector capacities respected:", sectors_valid)
    print("Time-slot capacities respected:", slots_valid)

    return gates_valid and sectors_valid and slots_valid


def main():

    start_time = time.time()

    print("\n===== CONGESTION GAME STABILITY TEST =====")

    stadium = StadiumModel()

    try:

        print("\nGenerating 10,000 spectators...")

        stadium.generate_spectators(10000)

        print("\nStarting Congestion Game...")

        game = CongestionGame(
            stadium,
            max_rounds=10
        )

        game.run()

        # Vérification de stabilité
        deviations = verify_stability(game)

        # Vérification des capacités
        capacities_valid = verify_capacities(stadium)

        print("\n===== FINAL VERIFICATION =====")

        print(
            "Assigned spectators:",
            len(game.assignments)
        )

        print(
            "Rejected spectators:",
            len(stadium.spectators) - len(game.assignments)
        )

        print(
            "Profitable deviations:",
            deviations
        )

        print(
            "All capacity constraints respected:",
            capacities_valid
        )

        print(
            "Execution time:",
            round(time.time() - start_time, 2),
            "seconds"
        )

    finally:

        stadium.close_mqtt()


if __name__ == "__main__":
    main()
