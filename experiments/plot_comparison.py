
import csv
from pathlib import Path

import matplotlib.pyplot as plt


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RESULTS_DIR = PROJECT_ROOT / "results"

CLASSICAL_FILE = RESULTS_DIR / "benchmark_results.csv"
CONGESTION_FILE = RESULTS_DIR / "congestion_benchmark_results.csv"

OUTPUT_DIR = RESULTS_DIR / "figures"
OUTPUT_DIR.mkdir(exist_ok=True)


def load_csv(path):

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    with open(path, "r", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def main():

    classical = load_csv(CLASSICAL_FILE)
    congestion = load_csv(CONGESTION_FILE)

    classical_data = {
        int(row["spectators"]): float(
            row["execution_time_seconds"]
        )
        for row in classical
    }

    congestion_data = {
        int(row["spectators"]): float(
            row["execution_time_seconds"]
        )
        for row in congestion
    }

    populations = sorted(
        set(classical_data) & set(congestion_data)
    )

    if not populations:
        raise ValueError("No common population sizes found.")

    classical_times = [
        classical_data[n] for n in populations
    ]

    congestion_times = [
        congestion_data[n] for n in populations
    ]

    # Graphique comparatif
    plt.figure(figsize=(10, 6))

    plt.plot(
        populations,
        classical_times,
        marker="o",
        linewidth=2,
        label="Classical Allocation"
    )

    plt.plot(
        populations,
        congestion_times,
        marker="s",
        linewidth=2,
        label="Congestion Game"
    )

    plt.title("Execution Time Comparison")
    plt.xlabel("Number of Spectators")
    plt.ylabel("Execution Time (seconds)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    output_file = OUTPUT_DIR / "execution_time_comparison.png"

    plt.savefig(output_file, dpi=300)
    plt.close()

    # Tableau de comparaison
    print("\n===== EXECUTION TIME COMPARISON =====")

    print(
        f"{'Population':>12} | "
        f"{'Classical (s)':>14} | "
        f"{'Congestion (s)':>15} | "
        f"{'Ratio':>8}"
    )

    print("-" * 62)

    for n, classical_time, congestion_time in zip(
        populations,
        classical_times,
        congestion_times
    ):

        ratio = (
            congestion_time / classical_time
            if classical_time > 0 else 0
        )

        print(
            f"{n:>12} | "
            f"{classical_time:>14.3f} | "
            f"{congestion_time:>15.3f} | "
            f"{ratio:>7.2f}x"
        )

    print("\nComparison graph saved:")
    print(output_file)


if __name__ == "__main__":
    main()
