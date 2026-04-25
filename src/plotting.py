from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def compute_slope(x, y):
    x_log = np.log(x)
    y_log = np.log(y)

    slope, _ = np.polyfit(x_log, y_log, deg=1)
    return slope


def plot_time_results(csv_path: str) -> None:
    df = pd.read_csv(csv_path)

    for case in df["case"].unique():
        subset = df[df["case"] == case]

        plt.figure(figsize=(10, 6))

        for algorithm in subset["algorithm"].unique():
            algo_data = subset[subset["algorithm"] == algorithm].dropna()

            if len(algo_data) < 3:
                continue

            x = algo_data["size"].to_numpy()
            y = algo_data["time_seconds"].to_numpy()

            slope = compute_slope(x, y)

            label = f"{algorithm} (α≈{slope:.2f})"

            plt.plot(
                x,
                y,
                marker="o",
                label=label,
            )

        plt.xscale("log")
        plt.yscale("log")

        plt.xlabel("Input size (n)")
        plt.ylabel("Time (seconds)")
        plt.title(f"Sorting Time Complexity - Case: {case}")
        plt.legend()
        plt.grid(True)

        output_path = f"results/plots/time_{case}.png"
        plt.savefig(output_path)
        plt.close()

        print(f"Saved plot: {output_path}")

def plot_structure_metrics(csv_path: str, metric: str) -> None:
    import pandas as pd
    import matplotlib.pyplot as plt

    df = pd.read_csv(csv_path)

    for case in df["case"].unique():
        subset = df[df["case"] == case]

        plt.figure(figsize=(10, 6))

        for algorithm in subset["algorithm"].unique():
            algo_data = subset[
                (subset["algorithm"] == algorithm)
                & (subset["status"] == "OK")
            ]

            if len(algo_data) == 0:
                continue

            plt.plot(
                algo_data["size"],
                algo_data[metric],
                marker="o",
                label=algorithm,
            )

        plt.xscale("log")
        plt.yscale("log")

        plt.xlabel("Input size (n)")
        plt.ylabel(metric)
        plt.title(f"{metric} - Case: {case}")
        plt.legend()
        plt.grid(True)

        output_path = f"results/plots/{metric}_{case}.png"
        plt.savefig(output_path)
        plt.close()

        print(f"Saved plot: {output_path}")

def plot_entropy(csv_path: str) -> None:
    df = pd.read_csv(csv_path)

    for case in df["case"].unique():
        subset = df[df["case"] == case]

        plt.figure(figsize=(10, 6))

        for algorithm in subset["algorithm"].unique():
            algo_data = subset[
                (subset["algorithm"] == algorithm)
                & (subset["status"] == "OK")
            ].dropna()

            if len(algo_data) == 0:
                continue

            plt.plot(
                algo_data["size"],
                algo_data["entropy"],
                marker="o",
                label=algorithm,
            )

        plt.xscale("log")

        plt.xlabel("Input size (n)")
        plt.ylabel("Execution entropy")
        plt.title(f"Execution Entropy - Case: {case}")
        plt.legend()
        plt.grid(True)

        output_path = f"results/plots/entropy_{case}.png"
        plt.savefig(output_path)
        plt.close()

        print(f"Saved plot: {output_path}")