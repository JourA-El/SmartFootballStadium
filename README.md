# Smart Football Stadium

## Gate and Entry-Slot Allocation Using Utility Agents, Congestion Games and Distributed Consensus

### 1. Project Overview

This project implements an intelligent multi-agent system for managing spectator allocation in a smart football stadium.

The system allocates spectators to appropriate entrance gates, stadium sectors and entry time slots while considering resource capacities, accessibility requirements and congestion levels.

It combines utility-based decision-making, congestion game mechanisms, MQTT communication, distributed average consensus and knowledge-based validation.

### 2. Main Objectives

- Allocate spectators to suitable entrance gates.
- Assign spectators to accessible stadium sectors.
- Manage entry time slots.
- Minimize waiting time, walking distance and route risk.
- Give priority to spectators with reduced mobility.
- Apply strategic allocation through Congestion Games.
- Exchange information between agents using MQTT.
- Estimate global congestion through distributed average consensus.
- Validate allocation constraints using Prolog and Owlready2.

### 3. Utility Function

Each spectator evaluates possible allocation options using the following utility function:

**U(s) = 100 − α × WaitingTime(s) − β × Distance(s) − γ × Risk(s)**

Where:
- U(s): spectator utility.
- WaitingTime(s): estimated waiting time.
- Distance(s): walking distance.
- Risk(s): estimated route risk.
- α, β and γ: weighting coefficients.

The selected option is the one that provides the highest utility among the available valid options.

### 4. System Architecture

The system includes several logical agents:

- **Spectator Agent:** evaluates allocation options and selects the most suitable combination.
- **Gate Agents:** manage entrance gate capacities.
- **Sector Agents:** manage sector capacities and accessibility.
- **Stadium Operations Agent:** coordinates allocation and validates constraints.
- **Consensus Mechanism:** exchanges congestion information through MQTT.

The knowledge base combines Owlready2 ontology management and Prolog rules to validate resource constraints.

### 5. Technologies Used

- Python
- Mesa
- NumPy
- Pandas
- Matplotlib
- Paho-MQTT
- Mosquitto MQTT Broker
- Owlready2
- SWI-Prolog
- PySwip

### 6. Project Structure

```text
SmartFootballStadium/
├── agents/
├── communication/
├── experiments/
├── knowledge_base/
├── paper/
├── results/
│   ├── figures/
│   ├── benchmark_results.csv
│   └── congestion_benchmark_results.csv
├── simulation/
├── README.md
└── requirements.txt
```

### 7. Installation

Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install Python dependencies:

```powershell
pip install -r requirements.txt
```

Install and configure the following external components:

- Mosquitto MQTT Broker
- SWI-Prolog

Ensure that the MQTT broker is running and that SWI-Prolog is accessible to PySwip.

### 8. Running the Project

Classical stadium simulation:

```powershell
python .\experiments\run_simulation.py
```

Congestion Game:

```powershell
python .\experiments\run_congestion_game.py
```

MQTT distributed consensus:

```powershell
python .\experiments\run_consensus.py
```

### 9. Testing

The project includes tests covering:

- Gate and sector capacity.
- Spectator accessibility.
- Utility calculation.
- Prolog validation.
- MQTT communication.
- Stadium operations.
- System integration.
- Congestion Game stability.
- Consensus convergence.

Example:

```powershell
python .\experiments\test_consensus.py
```

### 10. Experimental Results

The system was evaluated using spectator populations ranging from 1,000 to 30,000.

**Classical Allocation:**
- 100% allocation rate in all tested scenarios.
- 30,000 spectators processed in 13.25 seconds.
- All tested capacity constraints respected.

**Congestion Game:**
- 100% allocation rate in all tested scenarios.
- 30,000 spectators processed in 48.305 seconds.
- Python resource counters consistent with Owlready2 ontology counters.

**Distributed Consensus:**
- Six logical gate agents.
- Initial congestion average: 50%.
- Convergence achieved after 31 iterations.
- Final average congestion: 50%.

Generated CSV files and figures are available in the `results/` directory.

### 11. Limitations

- Waiting times, walking distances and route risks are simulated assumptions.
- MQTT logical agents operate within one Python process using one MQTT client.
- The experiments do not represent a deployment across independent physical machines.
- Benchmark execution times are preliminary single-run measurements.
- Congestion Game stability results apply to the tested simulation conditions.

### 12. Author

Master's Project – Science and Engineering of Data

Smart Football Stadium – 2026
