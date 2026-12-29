
from owlready2 import *
from pathlib import Path


# Creation de l'ontologie
onto = get_ontology(
    "http://smartstadium.org/ontology.owl"
)


with onto:

    # ==========================
    # 1. DEFINITION DES CLASSES
    # ==========================

    class Stadium(Thing):
        pass

    class Gate(Thing):
        pass

    class Sector(Thing):
        pass

    class TimeSlot(Thing):
        pass

    class Spectator(Thing):
        pass

    # ==========================
    # 2. PROPRIETES DES CLASSES
    # ==========================

    class hasGate(ObjectProperty):
        domain = [Stadium]
        range = [Gate]

    class hasSector(ObjectProperty):
        domain = [Stadium]
        range = [Sector]

    class hasTimeSlot(ObjectProperty):
        domain = [Stadium]
        range = [TimeSlot]

    class assignedToGate(ObjectProperty):
        domain = [Spectator]
        range = [Gate]

    class assignedToSector(ObjectProperty):
        domain = [Spectator]
        range = [Sector]

    class assignedToSlot(ObjectProperty):
        domain = [Spectator]
        range = [TimeSlot]

    class capacity(DataProperty):
        range = [int]

    class assignedCount(DataProperty):
        range = [int]

    class accessible(DataProperty):
        range = [bool]

    class slotTime(DataProperty):
        range = [str]

    class priority(DataProperty):
        range = [str]


# ==========================
# 3. CREATION DU STADE
# ==========================

stadium = Stadium("SmartFootballStadium")

# ==========================
# 4. CREATION DES 6 PORTES
# ==========================

gates = []

for letter in ["A", "B", "C", "D", "E", "F"]:

    gate = Gate("Gate_" + letter)

    gate.capacity = [5000]
    gate.assignedCount = [0]

    stadium.hasGate.append(gate)

    gates.append(gate)


# ==========================
# 5. CREATION DES 6 SECTEURS
# ==========================

sectors = []

for letter in ["A", "B", "C", "D", "E", "F"]:

    sector = Sector("Sector_" + letter)

    sector.capacity = [5000]
    sector.assignedCount = [0]

    # Secteurs accessibles
    sector.accessible = [
        letter in ["A", "B", "C", "D"]
    ]

    stadium.hasSector.append(sector)

    sectors.append(sector)


# ==========================
# 6. CREATION DES CRENEAUX
# ==========================

slots = [
    "14:00",
    "14:15",
    "14:30",
    "14:45",
    "15:00",
    "15:15"
]

time_slots = []

for index, time_value in enumerate(slots):

    slot = TimeSlot("Slot_" + str(index + 1))

    slot.slotTime = [time_value]
    slot.capacity = [5000]
    slot.assignedCount = [0]

    stadium.hasTimeSlot.append(slot)

    time_slots.append(slot)


# ==========================
# 7. SAUVEGARDE DE L'ONTOLOGIE
# ==========================

output_file = Path(__file__).with_name(
    "stadium_ontology.owl"
)

onto.save(
    file=str(output_file),
    format="rdfxml"
)


# ==========================
# 8. AFFICHAGE DES RESULTATS
# ==========================

print("\n===== SMART STADIUM ONTOLOGY =====")

print("Stadium:", stadium.name)
print("Number of gates:", len(gates))
print("Number of sectors:", len(sectors))
print("Number of time slots:", len(time_slots))

print("Total gate capacity:",
      sum(g.capacity[0] for g in gates))

print("Total sector capacity:",
      sum(s.capacity[0] for s in sectors))

print("\nOntology saved successfully:")
print(output_file)
