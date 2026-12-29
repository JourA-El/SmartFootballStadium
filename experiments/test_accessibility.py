
import sys
import os

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from agents.sector_agent import SectorAgent
from agents.spectator_agent import SpectatorAgent


def main():

    print("\n===== ACCESSIBILITY TEST =====")

    sector_a = SectorAgent(
        sector_id="Sector A",
        capacity=5,
        accessible=True
    )

    sector_b = SectorAgent(
        sector_id="Sector B",
        capacity=5,
        accessible=False
    )

    normal_spectator = SpectatorAgent(
        agent_id=1,
        priority="normal"
    )

    reduced_mobility_spectator = SpectatorAgent(
        agent_id=2,
        priority="reduced_mobility"
    )

    assert sector_a.can_accept_spectator(
        normal_spectator.priority
    )

    assert sector_a.can_accept_spectator(
        reduced_mobility_spectator.priority
    )

    assert sector_b.can_accept_spectator(
        normal_spectator.priority
    )

    assert not sector_b.can_accept_spectator(
        reduced_mobility_spectator.priority
    )

    print("Normal spectator in Sector A: PASS")
    print("Reduced mobility spectator in Sector A: PASS")
    print("Normal spectator in Sector B: PASS")
    print("Reduced mobility spectator rejected from Sector B: PASS")

    print("\nALL ACCESSIBILITY TESTS PASSED!")


if __name__ == "__main__":
    main()
