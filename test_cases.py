"""Correctness and edge-case tests for Case Study 39."""
import random
from main import label_dsu, label_flood_fill

def same_partition(a, b):
    # Compare whether each pair of cells has the same component relationship.
    h = len(a)
    w = len(a[0]) if h else 0
    for r1 in range(h):
        for c1 in range(w):
            for r2 in range(h):
                for c2 in range(w):
                    if (a[r1][c1] == 0) != (b[r1][c1] == 0):
                        return False
                    if a[r1][c1] and b[r1][c1]:
                        if ((a[r1][c1] == a[r2][c2]) !=
                            (b[r1][c1] == b[r2][c2])):
                            return False
    return True

def run_tests():
    tests = [
        ("all empty", [[0,0],[0,0]], 4, 0),
        ("all filled", [[1,1],[1,1]], 4, 1),
        ("isolated cells", [[1,0,1],[0,0,0],[1,0,1]], 4, 4),
        ("diagonal 4-connectivity", [[1,0],[0,1]], 4, 2),
        ("diagonal 8-connectivity", [[1,0],[0,1]], 8, 1),
        ("single pixel", [[1]], 4, 1),
        ("empty grid", [], 4, 0),
    ]
    for name, grid, conn, expected in tests:
        dsu, count = label_dsu(grid, conn)
        flood, count2 = label_flood_fill(grid, conn)
        assert count == expected, (name, count, expected)
        assert count2 == expected, (name, count2, expected)
        assert same_partition(dsu, flood), name
        print(f"PASS: {name} -> {count} region(s)")

    random.seed(39)
    for conn in (4, 8):
        for _ in range(100):
            grid = [[random.randint(0,1) for _ in range(8)] for _ in range(7)]
            dsu, _ = label_dsu(grid, conn)
            flood, _ = label_flood_fill(grid, conn)
            assert same_partition(dsu, flood)
    print("PASS: 200 randomized oracle comparisons")

if __name__ == "__main__":
    run_tests()
