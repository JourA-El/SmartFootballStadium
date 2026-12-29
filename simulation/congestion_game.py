
class CongestionGame:

    def __init__(self, stadium, max_rounds=10):

        self.stadium = stadium
        self.max_rounds = max_rounds
        self.assignments = {}

        self.prolog_manager = (
            stadium.stadium_ops.prolog_manager
        )

        self.ontology_manager = (
            stadium.stadium_ops.ontology_manager
        )

    # =====================================
    # UTILITY FUNCTION
    # =====================================

    def utility(self, spectator, option):

        return spectator.calculate_utility(
            option["waiting_time"],
            option["distance"],
            option["risk"]
        )

    # =====================================
    # GENERATE POSSIBLE OPTIONS
    # =====================================

    def get_options(self, spectator):

        options = []

        for gate in self.stadium.gates:

            if not gate.has_available_capacity():
                continue

            for sector in self.stadium.sectors:

                if not sector.can_accept_spectator(
                    spectator.priority
                ):
                    continue

                for slot, assigned in self.stadium.slots.items():

                    if assigned >= self.stadium.slot_capacity:
                        continue

                    # Validation des ressources dans Owlready2
                    if not self.ontology_manager.can_allocate(
                        gate_id=gate.gate_id,
                        sector_id=sector.sector_id,
                        slot_time=slot,
                        priority=spectator.priority
                    ):
                        continue

                    data = self.stadium.gate_data[
                        gate.gate_id
                    ]

                    waiting_time = (
                        gate.assigned_spectators * 2
                        + assigned
                        + sector.assigned_spectators * 2
                    )

                    options.append({
                        "gate": gate.gate_id,
                        "sector": sector.sector_id,
                        "slot": slot,
                        "waiting_time": waiting_time,
                        "distance": data["distance"],
                        "risk": data["risk"]
                    })

        return options

    # =====================================
    # ASSIGN SPECTATOR
    # =====================================

    def assign(self, spectator, option):

        gate = next(
            (
                g for g in self.stadium.gates
                if g.gate_id == option["gate"]
            ),
            None
        )

        sector = next(
            (
                s for s in self.stadium.sectors
                if s.sector_id == option["sector"]
            ),
            None
        )

        if gate is None or sector is None:
            return False

        slot = option["slot"]

        if slot not in self.stadium.slots:
            return False

        if not gate.has_available_capacity():
            return False

        if not sector.can_accept_spectator(
            spectator.priority
        ):
            return False

        if (
            self.stadium.slots[slot]
            >= self.stadium.slot_capacity
        ):
            return False

        # Validation Owlready2
        ontology_valid = self.ontology_manager.can_allocate(
            gate_id=option["gate"],
            sector_id=option["sector"],
            slot_time=slot,
            priority=spectator.priority
        )

        if not ontology_valid:
            return False

        # Validation Prolog
        prolog_valid = self.prolog_manager.validate_assignment(
            gate=option["gate"],
            sector=option["sector"],
            slot=slot,
            gate_assigned=gate.assigned_spectators,
            sector_assigned=sector.assigned_spectators,
            slot_assigned=self.stadium.slots[slot],
            priority=spectator.priority
        )

        if not prolog_valid:
            return False

        # Mise à jour des agents Python
        gate.assigned_spectators += 1
        sector.assigned_spectators += 1
        self.stadium.slots[slot] += 1

        # Mise à jour de l'ontologie
        self.ontology_manager.register_allocation(
            gate_id=option["gate"],
            sector_id=option["sector"],
            slot_time=slot
        )

        # Enregistrement de la stratégie
        self.assignments[spectator.agent_id] = (
            option.copy()
        )

        spectator.selected_gate = option["gate"]
        spectator.selected_sector = option["sector"]
        spectator.selected_slot = slot

        return True

    # =====================================
    # REMOVE ASSIGNMENT
    # =====================================

    def remove_assignment(self, spectator):

        old = self.assignments.get(
            spectator.agent_id
        )

        if old is None:
            return False

        gate = next(
            (
                g for g in self.stadium.gates
                if g.gate_id == old["gate"]
            ),
            None
        )

        sector = next(
            (
                s for s in self.stadium.sectors
                if s.sector_id == old["sector"]
            ),
            None
        )

        if gate is None or sector is None:
            return False

        slot = old["slot"]

        # Décrémentation Python
        gate.assigned_spectators -= 1
        sector.assigned_spectators -= 1
        self.stadium.slots[slot] -= 1

        # Décrémentation Owlready2
        ontology = self.ontology_manager

        ontology.gates[old["gate"]].assignedCount = [
            ontology.gates[old["gate"]].assignedCount[0] - 1
        ]

        ontology.sectors[old["sector"]].assignedCount = [
            ontology.sectors[old["sector"]].assignedCount[0] - 1
        ]

        ontology.slots[slot].assignedCount = [
            ontology.slots[slot].assignedCount[0] - 1
        ]

        del self.assignments[spectator.agent_id]

        spectator.selected_gate = None
        spectator.selected_sector = None
        spectator.selected_slot = None

        return True

    # =====================================
    # RUN CONGESTION GAME
    # =====================================

    def run(self):

        # Reset des compteurs pour une nouvelle expérience
        print("\n===== RESETTING ONTOLOGY =====")

        self.ontology_manager.reset_counts()

        print("Ontology counters reset successfully!")

        print("\n===== INITIAL ALLOCATION =====")

        for spectator in self.stadium.spectators:

            options = self.get_options(spectator)

            if not options:
                continue

            best_option = max(
                options,
                key=lambda option: self.utility(
                    spectator, option
                )
            )

            self.assign(spectator, best_option)

        print(
            "Initial assignments:",
            len(self.assignments)
        )

        # =====================================
        # BEST RESPONSE ITERATIONS
        # =====================================

        print("\n===== CONGESTION GAME =====")

        for round_number in range(
            1, self.max_rounds + 1
        ):

            changes = 0

            for spectator in self.stadium.spectators:

                old_option = self.assignments.get(
                    spectator.agent_id
                )

                if old_option is None:
                    continue

                old_option = old_option.copy()

                if not self.remove_assignment(spectator):
                    continue

                options = self.get_options(spectator)

                if not options:
                    self.assign(spectator, old_option)
                    continue

                old_strategy = next(
                    (
                        option for option in options
                        if option["gate"] == old_option["gate"]
                        and option["sector"] == old_option["sector"]
                        and option["slot"] == old_option["slot"]
                    ),
                    None
                )

                if old_strategy is None:
                    self.assign(spectator, old_option)
                    continue

                old_utility = self.utility(
                    spectator,
                    old_strategy
                )

                best_option = max(
                    options,
                    key=lambda option: self.utility(
                        spectator,
                        option
                    )
                )

                new_utility = self.utility(
                    spectator,
                    best_option
                )

                if new_utility > old_utility:

                    if self.assign(spectator, best_option):
                        changes += 1
                    else:
                        self.assign(spectator, old_option)

                else:

                    self.assign(spectator, old_option)

            print(
                f"Round {round_number}: "
                f"{changes} changes"
            )

            if changes == 0:

                print(
                    "No more beneficial changes."
                )

                break

        # =====================================
        # FINAL RESULTS
        # =====================================

        print(
            "\n===== FINAL CONGESTION GAME RESULTS ====="
        )

        print(
            "Total spectators:",
            len(self.stadium.spectators)
        )

        print(
            "Assigned spectators:",
            len(self.assignments)
        )

        print(
            "Rejected spectators:",
            len(self.stadium.spectators)
            - len(self.assignments)
        )

        print("\n===== GATES STATUS =====")

        for gate in self.stadium.gates:
            gate.display_status()

        print("\n===== SECTORS STATUS =====")

        for sector in self.stadium.sectors:
            sector.display_status()

        print("\n===== TIME SLOTS =====")

        for slot, assigned in self.stadium.slots.items():

            percentage = (
                assigned / self.stadium.slot_capacity
            ) * 100

            print(
                f"{slot}: {assigned}/"
                f"{self.stadium.slot_capacity} "
                f"({percentage:.2f}%)"
            )

        # =====================================
        # SAVE ONTOLOGY
        # =====================================

        print("\n===== SAVING OWLREADY2 ONTOLOGY =====")

        self.ontology_manager.save()

        self.ontology_manager.display_status()
