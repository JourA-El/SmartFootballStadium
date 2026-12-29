
from pathlib import Path
from owlready2 import get_ontology


class OntologyManager:

    def __init__(self):

        self.ontology_file = (
            Path(__file__).resolve().parent
            / "stadium_ontology.owl"
        )

        if not self.ontology_file.exists():
            raise FileNotFoundError(
                f"Ontology file not found: {self.ontology_file}"
            )

        # Chargement de l'ontologie
        self.onto = get_ontology(
            str(self.ontology_file)
        ).load()

        self.stadium = self.onto.SmartFootballStadium

        # Récupération des portes
        self.gates = {
            gate.name.replace("Gate_", "Gate "): gate
            for gate in self.stadium.hasGate
        }

        # Récupération des secteurs
        self.sectors = {
            sector.name.replace("Sector_", "Sector "): sector
            for sector in self.stadium.hasSector
        }

        # Récupération des créneaux
        self.slots = {
            slot.slotTime[0]: slot
            for slot in self.stadium.hasTimeSlot
        }

        print("Owlready2 ontology loaded successfully!")

        # IMPORTANT : réinitialiser les compteurs
        # au démarrage d'une nouvelle simulation
        self.reset_counts()

    def reset_counts(self):

        for gate in self.gates.values():
            gate.assignedCount = [0]

        for sector in self.sectors.values():
            sector.assignedCount = [0]

        for slot in self.slots.values():
            slot.assignedCount = [0]

        self.save()

        print("Ontology counters reset successfully!")

    def save(self):

        self.onto.save(
            file=str(self.ontology_file),
            format="rdfxml"
        )

    def get_slot_capacity(self, slot_time):

        slot = self.slots.get(slot_time)

        if slot is None:
            return None

        return slot.capacity[0]

    def is_sector_accessible(self, sector_id):

        sector = self.sectors.get(sector_id)

        if sector is None or not sector.accessible:
            return False

        return bool(sector.accessible[0])

    def can_allocate(
        self,
        gate_id,
        sector_id,
        slot_time,
        priority
    ):

        gate = self.gates.get(gate_id)
        sector = self.sectors.get(sector_id)
        slot = self.slots.get(slot_time)

        if gate is None or sector is None or slot is None:
            return False

        # Vérification capacité porte
        if gate.assignedCount[0] >= gate.capacity[0]:
            return False

        # Vérification capacité secteur
        if sector.assignedCount[0] >= sector.capacity[0]:
            return False

        # Vérification capacité créneau
        if slot.assignedCount[0] >= slot.capacity[0]:
            return False

        # Vérification accessibilité
        if priority == "reduced_mobility":
            if not self.is_sector_accessible(sector_id):
                return False

        return True

    def register_allocation(
        self,
        gate_id,
        sector_id,
        slot_time
    ):

        gate = self.gates.get(gate_id)
        sector = self.sectors.get(sector_id)
        slot = self.slots.get(slot_time)

        if gate is None or sector is None or slot is None:
            raise ValueError("Unknown stadium resource.")

        if not self.can_allocate(
            gate_id,
            sector_id,
            slot_time,
            "normal"
        ):
            raise ValueError("Resource capacity exceeded.")

        gate.assignedCount = [
            gate.assignedCount[0] + 1
        ]

        sector.assignedCount = [
            sector.assignedCount[0] + 1
        ]

        slot.assignedCount = [
            slot.assignedCount[0] + 1
        ]

    def display_status(self):

        print("\n===== OWLREADY2 ONTOLOGY STATUS =====")

        print("\nGATES:")

        for name, gate in self.gates.items():
            print(
                f"{name}: "
                f"{gate.assignedCount[0]}/"
                f"{gate.capacity[0]}"
            )

        print("\nSECTORS:")

        for name, sector in self.sectors.items():
            print(
                f"{name}: "
                f"{sector.assignedCount[0]}/"
                f"{sector.capacity[0]}, "
                f"Accessible={sector.accessible[0]}"
            )

        print("\nTIME SLOTS:")

        for name, slot in self.slots.items():
            print(
                f"{name}: "
                f"{slot.assignedCount[0]}/"
                f"{slot.capacity[0]}"
            )
