from src.plotting import plot_structure_metrics

CSV_PATH = "results/data/structure_results.csv"

METRICS = [
    "comparisons",
    "loop_iterations",
    "recursive_calls",
    "max_recursion_depth",
]

def main():
    for metric in METRICS:
        print(f"\nPlotting {metric}...")
        plot_structure_metrics(CSV_PATH, metric)


if __name__ == "__main__":
    main()