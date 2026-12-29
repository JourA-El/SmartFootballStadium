
from agents.spectator_agent import SpectatorAgent

spectator = SpectatorAgent(agent_id=1)

options = [
    {
        "gate": "Gate A",
        "sector": "Sector A",
        "slot": "14:00",
        "waiting_time": 10,
        "distance": 500,
        "risk": 2
    },
    {
        "gate": "Gate B",
        "sector": "Sector B",
        "slot": "14:15",
        "waiting_time": 5,
        "distance": 800,
        "risk": 1
    }
]

choice = spectator.choose_gate_and_slot(options)

print("Spectator ID:", spectator.agent_id)
print("Selected gate:", choice["gate"])
print("Selected sector:", choice["sector"])
print("Selected slot:", choice["slot"])
