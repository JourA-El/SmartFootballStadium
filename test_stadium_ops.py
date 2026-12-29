
from agents.spectator_agent import SpectatorAgent
from agents.gate_agent import GateAgent
from agents.sector_agent import SectorAgent
from agents.stadium_ops_agent import StadiumOpsAgent


# 1. Creation des portes
gate_a = GateAgent("Gate A", capacity=2)
gate_b = GateAgent("Gate B", capacity=3)


# 2. Creation des secteurs
sector_a = SectorAgent(
    "Sector A",
    capacity=2,
    accessible=True
)

sector_b = SectorAgent(
    "Sector B",
    capacity=3,
    accessible=False
)


# 3. Creation des supporters
spectator1 = SpectatorAgent(1, priority="normal")
spectator2 = SpectatorAgent(2, priority="reduced_mobility")
spectator3 = SpectatorAgent(3, priority="normal")


# 4. Creation de l'agent coordinateur
stadium = StadiumOpsAgent(
    gates=[gate_a, gate_b],
    sectors=[sector_a, sector_b]
)


# 5. Affectation des supporters

print("\n--- Spectator 1 ---")

result1 = stadium.allocate_spectator(
    spectator1,
    "Gate A",
    "Sector A",
    "14:00",
    0
)

print("Allocation successful:", result1)


print("\n--- Spectator 2 ---")

result2 = stadium.allocate_spectator(
    spectator2,
    "Gate B",
    "Sector B",
    "14:15",
    0
)

print("Allocation successful:", result2)


print("\n--- Spectator 3 ---")

result3 = stadium.allocate_spectator(
    spectator3,
    "Gate A",
    "Sector A",
    "14:00",
    1
)

print("Allocation successful:", result3)


# 6. Affichage de l'etat final

print("\n===== FINAL STADIUM STATUS =====")

gate_a.display_status()
gate_b.display_status()

sector_a.display_status()
sector_b.display_status()


# 7. Sauvegarde de l'ontologie
stadium.save_ontology()


# 8. Resume des tests

print("\n===== TEST SUMMARY =====")

print("Spectator 1:", "PASS" if result1 else "FAIL")
print("Spectator 2:", "PASS" if not result2 else "FAIL")
print("Spectator 3:", "PASS" if result3 else "FAIL")

if result1 and not result2 and result3:
    print("\nALL STADIUM OPERATIONS TESTS PASSED!")
else:
    print("\nSOME TESTS FAILED!")
