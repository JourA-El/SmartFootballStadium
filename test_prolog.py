
from knowledge_base.prolog_manager import PrologManager

prolog_manager = PrologManager()

result = prolog_manager.validate_assignment(
    gate="Gate A",
    sector="Sector A",
    slot="14:00",
    gate_assigned=4000,
    sector_assigned=3000,
    slot_assigned=2000,
    priority="reduced_mobility"
)

print("Assignment valid:", result)
