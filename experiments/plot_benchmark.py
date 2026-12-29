
import csv
from pathlib import Path

import matplotlib.pyplot as plt


PROJECT_ROOT = Path(__file__).resolve().parents[1]

CSV_FILE = PROJECT_ROOT / "results" / "benchmark_results.csv"
OUTPUT_DIR = PROJECT_ROOT / "results" / "figures"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def load_results():

    if not CSV_FILE.exists():
        raise FileNotFoundError(
            f"Benchmark file not found: {CSV_FILE}"
        )

    with open(CSV_FILE, "r", encoding="utf-8") as file:

        reader = csv.DictReader(file)
        results = list(reader)

    if not results:
        raise ValueError("Benchmark CSV is empty.")

    return results


def plot_execution_time(results):

    populations = [
        int(row["spectators"]) for row in results
    ]

    execution_times = [
        float(row["execution_time_seconds"])
        for row in results
    ]

    plt.figure(figsize=(9, 5))

    plt.plot(
        populations,
        execution_times,
        marker="o",
        linewidth=2
    )

    plt.title("Execution Time vs Number of Spectators")
    plt.xlabel("Number of Spectators")
    plt.ylabel("Execution Time (seconds)")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / "execution_time.png",
        dpi=300
    )

    plt.close()


def plot_congestion(results):

    populations = [
        int(row["spectators"]) for row in results
    ]

    congestion = [
        float(row["average_gate_congestion_percent"])
        for row in results
    ]

    plt.figure(figsize=(9, 5))

    plt.plot(
        populations,
        congestion,
        marker="o",
        linewidth=2
    )

    plt.title("Average Gate Congestion vs Population")
    plt.xlabel("Number of Spectators")
    plt.ylabel("Average Gate Congestion (%)")
    plt.ylim(0, 110)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / "gate_congestion.png",
        dpi=300
    )

    plt.close()


def plot_acceptance_rate(results):

    populations = [
        int(row["spectators"]) for row in results
    ]

    acceptance = [
        float(row["acceptance_rate_percent"])
        for row in results
    ]

    plt.figure(figsize=(9, 5))

    plt.plot(
        populations,
        acceptance,
        marker="o",
        linewidth=2
    )

    plt.title("Spectator Allocation Success Rate")
    plt.xlabel("Number of Spectators")
    plt.ylabel("Acceptance Rate (%)")
    plt.ylim(0, 105)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / "acceptance_rate.png",
        dpi=300
    )

    plt.close()


def main():

    print("Loading benchmark results...")

    results = load_results()

    print("Generating graphs...")

    plot_execution_time(results)
    plot_congestion(results)
    plot_acceptance_rate(results)

    print("\nAll graphs generated successfully!")

    print("Output directory:")
    print(OUTPUT_DIR)


if __name__ == "__main__":
    main()
