
from agents.gate_agent import GateAgent
from agents.sector_agent import SectorAgent
from agents.spectator_agent import SpectatorAgent
from agents.stadium_ops_agent import StadiumOpsAgent
from communication.mqtt_manager import MQTTManager


class StadiumModel:

    def __init__(self):

        # ==============================
        # 1. MQTT INITIALIZATION
        # ==============================

        self.mqtt_manager = MQTTManager()
        self.mqtt_connected = self.mqtt_manager.connect()

        # ==============================
        # 2. GATES CREATION
        # ==============================

        self.gates = [
            GateAgent(f"Gate {letter}", 5000)
            for letter in "ABCDEF"
        ]

        # ==============================
        # 3. SECTORS CREATION
        # ==============================

        self.sectors = [
            SectorAgent(
                f"Sector {letter}",
                5000,
                accessible=(letter in "ABCD")
            )
            for letter in "ABCDEF"
        ]

        # ==============================
        # 4. STADIUM OPERATIONS AGENT
        # ==============================

        self.stadium_ops = StadiumOpsAgent(
            self.gates,
            self.sectors
        )

        # ==============================
        # 5. SPECTATORS
        # ==============================

        self.spectators = []

        # ==============================
        # 6. TIME SLOTS
        # ==============================

        self.slots = {
            "14:00": 0,
            "14:15": 0,
            "14:30": 0,
            "14:45": 0,
            "15:00": 0,
            "15:15": 0
        }

        self.slot_capacity = 5000

        # ==============================
        # 7. GATE DISTANCE AND RISK
        # ==============================

        self.gate_data = {
            "Gate A": {"distance": 500, "risk": 2},
            "Gate B": {"distance": 600, "risk": 1},
            "Gate C": {"distance": 700, "risk": 2},
            "Gate D": {"distance": 800, "risk": 1},
            "Gate E": {"distance": 900, "risk": 3},
            "Gate F": {"distance": 400, "risk": 2}
        }

    # =====================================
    # GENERATE SPECTATORS
    # =====================================

    def generate_spectators(self, number):

        self.spectators = []

        reduced_count = int(number * 0.10)

        for i in range(number):

            priority = (
                "reduced_mobility"
                if i < reduced_count
                else "normal"
            )

            self.spectators.append(
                SpectatorAgent(
                    agent_id=i + 1,
                    priority=priority
                )
            )

        print("\n===== SPECTATOR GENERATION =====")
        print("Total:", number)
        print("Normal:", number - reduced_count)
        print("Reduced mobility:", reduced_count)

    # =====================================
    # RUN SIMULATION
    # =====================================

    def run_simulation(self):

        accepted = 0
        rejected = 0

        normal_accepted = 0
        reduced_accepted = 0
        reduced_rejected = 0

        for spectator in self.spectators:

            options = []

            for gate in self.gates:

                if not gate.has_available_capacity():
                    continue

                for sector in self.sectors:

                    if not sector.can_accept_spectator(
                        spectator.priority
                    ):
                        continue

                    for slot, assigned in self.slots.items():

                        if assigned >= self.slot_capacity:
                            continue

                        data = self.gate_data[gate.gate_id]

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

            best_option = spectator.choose_gate_and_slot(options)

            if best_option is None:

                rejected += 1

                if spectator.priority == "reduced_mobility":
                    reduced_rejected += 1

                continue

            result = self.stadium_ops.allocate_spectator(
                spectator,
                best_option["gate"],
                best_option["sector"],
                best_option["slot"],
                self.slots[best_option["slot"]]
            )

            if result:

                self.slots[best_option["slot"]] += 1
                accepted += 1

                if spectator.priority == "reduced_mobility":
                    reduced_accepted += 1
                else:
                    normal_accepted += 1

            else:

                rejected += 1

                if spectator.priority == "reduced_mobility":
                    reduced_rejected += 1

        # ==============================
        # 8. SIMULATION RESULTS
        # ==============================

        print("\n===== SIMULATION RESULTS =====")
        print("Total spectators:", len(self.spectators))
        print("Accepted:", accepted)
        print("Rejected:", rejected)

        print("\n===== ACCESSIBILITY RESULTS =====")
        print("Normal accepted:", normal_accepted)
        print("Reduced mobility accepted:", reduced_accepted)
        print("Reduced mobility rejected:", reduced_rejected)

        # ==============================
        # 9. ACCESSIBILITY BY SECTOR
        # ==============================

        print("\n===== ACCESSIBILITY BY SECTOR =====")

        for sector in self.sectors:

            count = sum(
                1 for spectator in self.spectators
                if spectator.priority == "reduced_mobility"
                and spectator.selected_sector == sector.sector_id
            )

            print(
                f"{sector.sector_id}: "
                f"Accessible={sector.accessible}, "
                f"Reduced mobility={count}"
            )

        # ==============================
        # 10. GATES STATUS
        # ==============================

        print("\n===== GATES STATUS =====")

        for gate in self.gates:
            gate.display_status()

        # ==============================
        # 11. SECTORS STATUS
        # ==============================

        print("\n===== SECTORS STATUS =====")

        for sector in self.sectors:
            sector.display_status()

        # ==============================
        # 12. TIME SLOTS STATUS
        # ==============================

        print("\n===== TIME SLOTS STATUS =====")

        for slot, assigned in self.slots.items():

            percentage = (
                assigned / self.slot_capacity * 100
            )

            print(
                f"{slot}: {assigned}/"
                f"{self.slot_capacity} "
                f"({percentage:.2f}%)"
            )

        # ==============================
        # 13. SAVE OWLREADY2 ONTOLOGY
        # ==============================

        print("\n===== SAVING OWLREADY2 ONTOLOGY =====")

        self.stadium_ops.save_ontology()

        print("Ontology saved successfully!")

        # Display saved ontology counters
        self.stadium_ops.display_ontology_status()

    # =====================================
    # CLOSE MQTT
    # =====================================

    def close_mqtt(self):

        if self.mqtt_connected:
            self.mqtt_manager.disconnect()
