"""Repeatable runtime and peak-memory benchmark.
Run: python benchmark.py
Results are written to benchmark_results.csv.
"""
import csv, random, statistics, time, tracemalloc
from main import label_dsu, label_flood_fill

SIZES = [64, 128, 256]
DENSITIES = [("sparse", 0.10), ("dense", 0.70)]
REPEATS = 5

def make_grid(n, probability, seed):
    rng = random.Random(seed)
    return [[1 if rng.random() < probability else 0 for _ in range(n)] for _ in range(n)]

def measure(function, grid):
    times, peaks = [], []
    for _ in range(REPEATS):
        tracemalloc.start()
        start = time.perf_counter()
        function(grid, 4)
        elapsed = time.perf_counter() - start
        _, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        times.append(elapsed * 1000)
        peaks.append(peak / 1024)
    return statistics.median(times), statistics.median(peaks)

def main():
    rows = []
    for n in SIZES:
        for name, density in DENSITIES:
            grid = make_grid(n, density, seed=3900+n)
            for algo_name, func in (("DSU", label_dsu), ("Flood Fill", label_flood_fill)):
                ms, kb = measure(func, grid)
                rows.append([n, name, density, algo_name, REPEATS, round(ms, 3), round(kb, 1)])
                print(rows[-1])
    with open("benchmark_results.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["size", "mask_type", "foreground_density", "algorithm",
                         "repeats", "median_runtime_ms", "median_peak_memory_kb"])
        writer.writerows(rows)
    print("\\nSaved benchmark_results.csv")

if __name__ == "__main__":
    main()
