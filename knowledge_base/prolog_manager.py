
from pyswip import Prolog
from pathlib import Path


class PrologManager:

    def __init__(self):

        self.prolog = Prolog()

        # Chemin du fichier contenant les règles Prolog
        current_dir = Path(__file__).resolve().parent
        rules_path = current_dir / "stadium_rules.pl"

        if not rules_path.exists():
            raise FileNotFoundError(
                f"Prolog rules file not found: {rules_path}"
            )

        # Chargement de la base de connaissances
        self.prolog.consult(str(rules_path))

        print("Prolog knowledge base loaded successfully!")

    def validate_assignment(
        self,
        gate,
        sector,
        slot,
        gate_assigned,
        sector_assigned,
        slot_assigned,
        priority
    ):

        # Conversion des identifiants Python en identifiants Prolog
        gate = gate.lower().replace(" ", "_")
        sector = sector.lower().replace(" ", "_")

        # Correspondance des créneaux
        slot_number = {
            "14:00": "slot_1",
            "14:15": "slot_2",
            "14:30": "slot_3",
            "14:45": "slot_4",
            "15:00": "slot_5",
            "15:15": "slot_6"
        }

        if slot not in slot_number:
            print("Invalid time slot:", slot)
            return False

        slot = slot_number[slot]

        # Vérification des identifiants
        valid_gates = {
            "gate_a", "gate_b", "gate_c",
            "gate_d", "gate_e", "gate_f"
        }

        valid_sectors = {
            "sector_a", "sector_b", "sector_c",
            "sector_d", "sector_e", "sector_f"
        }

        if gate not in valid_gates:
            return False

        if sector not in valid_sectors:
            return False

        if priority not in {"normal", "reduced_mobility"}:
            return False

        # Construction de la requête Prolog
        query = (
            f"valid_assignment("
            f"{gate}, {sector}, {slot}, "
            f"{int(gate_assigned)}, "
            f"{int(sector_assigned)}, "
            f"{int(slot_assigned)}, "
            f"{priority})"
        )

        try:
            result = list(self.prolog.query(query))
            return len(result) > 0

        except Exception as error:
            print("Prolog validation error:", error)
            return False
