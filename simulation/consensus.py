
import time


class DistributedConsensus:

    def __init__(
        self,
        agents,
        mqtt_manager,
        max_iterations=100,
        tolerance=0.0001
    ):
        self.agents = agents
        self.mqtt_manager = mqtt_manager
        self.max_iterations = max_iterations
        self.tolerance = tolerance

        self.consensus_history = []

        number_of_agents = len(self.agents)

        if number_of_agents < 3:
            raise ValueError(
                "At least three agents are required."
            )

        self.neighbors = {}

        for i, agent in enumerate(self.agents):

            previous_agent = self.agents[
                (i - 1) % number_of_agents
            ]

            next_agent = self.agents[
                (i + 1) % number_of_agents
            ]

            self.neighbors[agent.gate_id] = [
                previous_agent.gate_id,
                next_agent.gate_id
            ]

        self.local_values = {
            agent.gate_id: (
                agent.assigned_spectators / agent.capacity * 100
                if agent.capacity > 0 else 0
            )
            for agent in self.agents
        }

    def publish_local_states(self, iteration):

        for agent in self.agents:

            gate_id = agent.gate_id

            message = {
                "gate": gate_id,
                "iteration": iteration,
                "congestion": self.local_values[gate_id]
            }

            topic = (
                "stadium/consensus/state/"
                + gate_id.replace(" ", "_")
            )

            self.mqtt_manager.publish(topic, message)

    def collect_local_states(self, iteration):

        # Nettoyer les anciens messages
        self.mqtt_manager.received_messages.clear()

        # IMPORTANT : souscrire AVANT la publication
        self.mqtt_manager.subscribe(
            "stadium/consensus/state/#"
        )

        # Laisser le temps au broker de traiter l'abonnement
        time.sleep(0.5)

        # Publier les états des agents
        self.publish_local_states(iteration)

        # Attendre les messages
        time.sleep(1)

        received = {}

        for item in self.mqtt_manager.received_messages:

            message = item["message"]

            if not isinstance(message, dict):
                continue

            if message.get("iteration") != iteration:
                continue

            gate = message.get("gate")

            if gate in self.local_values:
                received[gate] = message["congestion"]

        return received

    def calculate_agent_update(self, gate_id, received):

        neighbors = self.neighbors[gate_id]

        own_value = received[gate_id]

        neighbor_values = [
            received[neighbor]
            for neighbor in neighbors
        ]

        return (
            own_value
            + neighbor_values[0]
            + neighbor_values[1]
        ) / 3

    def reach_consensus(self):

        print(
            "\n===== MQTT DISTRIBUTED AVERAGE CONSENSUS ====="
        )

        print("\nInitial local congestion:")

        for gate, value in self.local_values.items():
            print(f"{gate}: {value:.4f}%")

        converged = False
        final_iteration = 0

        for iteration in range(
            1,
            self.max_iterations + 1
        ):

            received = self.collect_local_states(iteration)

            print(
                f"\nMessages received: "
                f"{len(received)}/{len(self.agents)}"
            )

            if len(received) != len(self.agents):

                print("Missing MQTT messages.")
                return None

            new_values = {}

            for agent in self.agents:

                gate_id = agent.gate_id

                new_values[gate_id] = (
                    self.calculate_agent_update(
                        gate_id,
                        received
                    )
                )

            differences = [
                abs(
                    new_values[gate]
                    - self.local_values[gate]
                )
                for gate in self.local_values
            ]

            maximum_difference = max(differences)

            self.local_values = new_values

            average_value = (
                sum(self.local_values.values())
                / len(self.local_values)
            )

            self.consensus_history.append(average_value)

            final_iteration = iteration

            print(
                f"Iteration {iteration}: "
                f"Average={average_value:.6f}% | "
                f"Max difference={maximum_difference:.6f}"
            )

            if maximum_difference < self.tolerance:

                converged = True
                break

        print("\n===== FINAL CONSENSUS RESULTS =====")

        for gate, value in self.local_values.items():
            print(f"{gate}: {value:.6f}%")

        final_consensus = (
            sum(self.local_values.values())
            / len(self.local_values)
        )

        print(
            "\nGlobal congestion:",
            round(final_consensus, 4),
            "%"
        )

        print("Iterations:", final_iteration)
        print("Converged:", converged)

        return final_consensus
