
class SpectatorAgent:

    def __init__(self, agent_id, priority="normal"):
        self.agent_id = agent_id
        self.priority = priority

        self.selected_gate = None
        self.selected_sector = None
        self.selected_slot = None

    def calculate_utility(self, waiting_time, distance, risk):
        """
        Calcule l'utilité d'une option d'affectation.
        """

        alpha = 2
        beta = 0.01
        gamma = 3

        utility = (
            100
            - alpha * waiting_time
            - beta * distance
            - gamma * risk
        )

        return utility

    def choose_gate_and_slot(self, options):
        """
        Choisit la meilleure combinaison porte, secteur et créneau.
        """

        best_option = None
        best_utility = float("-inf")

        for option in options:

            utility = self.calculate_utility(
                option["waiting_time"],
                option["distance"],
                option["risk"]
            )

            if utility > best_utility:
                best_utility = utility
                best_option = option

        if best_option is not None:
            self.selected_gate = best_option["gate"]
            self.selected_sector = best_option["sector"]
            self.selected_slot = best_option["slot"]

        return best_option
