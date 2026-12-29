from agents.sector_agent import SectorAgent

sector_a = SectorAgent("Sector A", capacity=3, accessible=True)
sector_b = SectorAgent("Sector B", capacity=3, accessible=False)

print("Normal spectator:")
print(sector_a.assign_spectator("normal"))

print("\nSpectator with reduced mobility:")
print(sector_b.assign_spectator("reduced_mobility"))

print("\nSector A status:")
sector_a.display_status()

print("\nSector B status:")
sector_b.display_status()