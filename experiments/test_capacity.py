
import sys
import os

# Ajouter la racine du projet au chemin Python
sys.path.append(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

from simulation.stadium_model import StadiumModel
from agents.spectator_agent import SpectatorAgent


stadium = StadiumModel()

try:
    print("\n===== CAPACITY TESTS =====")

    spectator = SpectatorAgent(1, "normal")

    # TEST 1 : porte pleine
    gate = stadium.gates[0]
    gate.assigned_spectators = gate.capacity

    result_gate = stadium.stadium_ops.allocate_spectator(
        spectator, "Gate A", "Sector A", "14:00", 0
    )

    print("Full gate rejects spectator:", result_gate is False)

    # TEST 2 : secteur plein
    stadium.gates[1].assigned_spectators = 0
    stadium.sectors[1].assigned_spectators = (
        stadium.sectors[1].capacity
    )

    result_sector = stadium.stadium_ops.allocate_spectator(
        spectator, "Gate B", "Sector B", "14:15", 0
    )

    print("Full sector rejects spectator:", result_sector is False)

    # TEST 3 : créneau plein
    stadium.sectors[1].assigned_spectators = 0
    stadium.slots["14:30"] = stadium.slot_capacity

    result_slot = stadium.stadium_ops.allocate_spectator(
        spectator,
        "Gate B",
        "Sector B",
        "14:30",
        stadium.slots["14:30"]
    )

    print("Full time slot rejects spectator:", result_slot is False)

finally:
    stadium.close_mqtt()
