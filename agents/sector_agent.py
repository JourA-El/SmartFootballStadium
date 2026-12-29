class SectorAgent:

    def __init__(self, sector_id, capacity, accessible=True):
        self.sector_id = sector_id
        self.capacity = capacity
        self.accessible = accessible
        self.assigned_spectators = 0

    def has_available_capacity(self):
        return self.assigned_spectators < self.capacity

    def can_accept_spectator(self, priority="normal"):
        if not self.has_available_capacity():
            return False

        if priority == "reduced_mobility" and not self.accessible:
            return False

        return True

    def assign_spectator(self, priority="normal"):
        if self.can_accept_spectator(priority):
            self.assigned_spectators += 1
            return True

        return False

    def display_status(self):
        print("Sector:", self.sector_id)
        print("Capacity:", self.capacity)
        print("Assigned spectators:", self.assigned_spectators)
        print("Accessible:", self.accessible)