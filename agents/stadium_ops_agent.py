
from knowledge_base.prolog_manager import PrologManager
from knowledge_base.ontology_manager import OntologyManager


class StadiumOpsAgent:

    def __init__(self, gates, sectors):

        self.gates = gates
        self.sectors = sectors

        # Initialisation de Prolog
        self.prolog_manager = PrologManager()

        # Initialisation de Owlready2
        self.ontology_manager = OntologyManager()

        print("Stadium Operations Agent initialized successfully!")

    def allocate_spectator(
        self,
        spectator,
        gate_id,
        sector_id,
        slot,
        slot_assigned
    ):

        # Recherche de la porte
        gate = next(
            (g for g in self.gates if g.gate_id == gate_id),
            None
        )

        # Recherche du secteur
        sector = next(
            (s for s in self.sectors if s.sector_id == sector_id),
            None
        )

        if gate is None or sector is None:
            return False

        # 1. Vérification de la capacité de la porte
        if not gate.has_available_capacity():
            return False

        # 2. Vérification du secteur et de l'accessibilité
        if not sector.can_accept_spectator(spectator.priority):
            return False

        # 3. Vérification de l'ontologie Owlready2
        ontology_valid = self.ontology_manager.can_allocate(
            gate_id=gate_id,
            sector_id=sector_id,
            slot_time=slot,
            priority=spectator.priority
        )

        if not ontology_valid:
            return False

        # 4. Vérification des règles Prolog
        prolog_valid = self.prolog_manager.validate_assignment(
            gate=gate_id,
            sector=sector_id,
            slot=slot,
            gate_assigned=gate.assigned_spectators,
            sector_assigned=sector.assigned_spectators,
            slot_assigned=slot_assigned,
            priority=spectator.priority
        )

        if not prolog_valid:
            return False

        # 5. Affectation dans les agents Python
        gate.assign_spectator()
        sector.assign_spectator(spectator.priority)

        # 6. Mise à jour des compteurs Owlready2
        self.ontology_manager.register_allocation(
            gate_id=gate_id,
            sector_id=sector_id,
            slot_time=slot
        )

        # 7. Mise à jour du spectateur
        spectator.selected_gate = gate_id
        spectator.selected_sector = sector_id
        spectator.selected_slot = slot

        return True

    def save_ontology(self):
        self.ontology_manager.save()

    def display_ontology_status(self):
        self.ontology_manager.display_status()
