# Case Study 39 — Union-Find for Image Region Labeling

## Requirements
- Python 3.9 or newer
- No third-party Python packages are required for the algorithms or tests.
- Matplotlib is needed only if you want to regenerate plots; the supplied report already includes plots.

## Files
- `main.py`: DSU primary solution and Flood Fill baseline.
- `test_cases.py`: edge cases and 200 randomized comparisons.
- `benchmark.py`: repeated runtime and peak-memory experiment.
- `benchmark_results.csv`: benchmark data generated in the reference run.
- `algorithm_design.docx`: formal problem, pseudocode, invariants and complexity.
- `analysis_report.docx`: 5–7 page report.
- `presentation.pptx`: four-slide presentation.
- `figures/`: labelled graph and connectivity illustration.

## Run on macOS
Open Terminal and move into this folder:
```bash
cd ~/Downloads/CaseStudy39_UnionFind
python3 --version
python3 test_cases.py
python3 main.py
python3 benchmark.py
```
If you extracted the ZIP somewhere else, use that folder's actual path.

## Input and output
Input is a rectangular list of lists containing only 0 and 1.
- 0 = background pixel (never labelled)
- 1 = foreground pixel
- connectivity = 4 or 8
Output is `(label_grid, component_count)`. Background labels are 0; each connected foreground region receives a positive integer.

## Connectivity
4-connectivity considers up, down, left and right.
8-connectivity additionally considers the four diagonal neighbours.
The benchmark uses 4-connectivity consistently.

## Reproducibility
The benchmark uses fixed random seeds, square masks of sizes 64, 128 and 256, 10% and 70% foreground density, five repetitions, median runtime, and Python `tracemalloc` peak memory. Run on the same machine/interpreter for comparable measurements. Results can vary across machines.

## Important interpretation
The DSU implementation allocates parent/size arrays for every grid position, including background cells. Flood Fill stores a label grid and a queue. Consequently, actual memory and speed depend on Python object overhead and mask density; do not claim DSU always wins.
