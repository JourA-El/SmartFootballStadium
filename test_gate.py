
from agents.gate_agent import GateAgent

gate = GateAgent("Gate A", capacity=5)

# Affecter 4 supporters
for i in range(4):
    gate.assign_spectator()

gate.display_status()

# Essayer d'affecter un cinquième supporter
print("Can accept another spectator:", gate.has_available_capacity())

# Affecter le cinquième supporter
gate.assign_spectator()

gate.display_status()

# Essayer de dépasser la capacité
print("Can accept one more:", gate.has_available_capacity())
