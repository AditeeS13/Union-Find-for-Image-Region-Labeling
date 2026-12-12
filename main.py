"""
Case Study 39: Union-Find for Image Region Labeling
Input: rectangular binary grid (0 = background, 1 = foreground)
Connectivity: 4 or 8
Output: (label_grid, component_count); background is always label 0.
Labels are assigned in row-major order for easy comparison.
"""
from collections import deque

def _validate(grid, connectivity):
    if connectivity not in (4, 8):
        raise ValueError("connectivity must be 4 or 8")
    if not grid:
        return 0, 0
    width = len(grid[0])
    if any(len(row) != width for row in grid):
        raise ValueError("grid must be rectangular")
    if any(cell not in (0, 1) for row in grid for cell in row):
        raise ValueError("grid cells must be 0 or 1")
    return len(grid), width

def _canonicalize(raw):
    """Renumber non-zero component IDs by first row-major appearance."""
    mapping, next_label = {}, 1
    result = []
    for row in raw:
        out = []
        for value in row:
            if value == 0:
                out.append(0)
            else:
                if value not in mapping:
                    mapping[value] = next_label
                    next_label += 1
                out.append(mapping[value])
        result.append(out)
    return result, next_label - 1

class DisjointSet:
    """Disjoint Set Union with path compression and union by size."""
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]  # path compression
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True

def label_dsu(grid, connectivity=4):
    """Connected-component labeling using Disjoint Set Union."""
    h, w = _validate(grid, connectivity)
    if h == 0 or w == 0:
        return [], 0
    dsu = DisjointSet(h * w)
    # Only inspect previously visited neighbours to avoid duplicate unions.
    if connectivity == 4:
        previous = [(-1, 0), (0, -1)]
    else:
        previous = [(-1, -1), (-1, 0), (-1, 1), (0, -1)]
    for r in range(h):
        for c in range(w):
            if grid[r][c] == 0:
                continue
            current = r * w + c
            for dr, dc in previous:
                nr, nc = r + dr, c + dc
                if 0 <= nr < h and 0 <= nc < w and grid[nr][nc] == 1:
                    dsu.union(current, nr * w + nc)
    raw = [[0] * w for _ in range(h)]
    for r in range(h):
        for c in range(w):
            if grid[r][c] == 1:
                raw[r][c] = dsu.find(r * w + c) + 1
    return _canonicalize(raw)

def label_flood_fill(grid, connectivity=4):
    """Baseline connected-component labeling using iterative flood fill."""
    h, w = _validate(grid, connectivity)
    if h == 0 or w == 0:
        return [], 0
    neighbours = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    if connectivity == 8:
        neighbours += [(-1, -1), (-1, 1), (1, -1), (1, 1)]
    labels = [[0] * w for _ in range(h)]
    component = 0
    for r in range(h):
        for c in range(w):
            if grid[r][c] == 1 and labels[r][c] == 0:
                component += 1
                labels[r][c] = component
                queue = deque([(r, c)])
                while queue:
                    cr, cc = queue.popleft()
                    for dr, dc in neighbours:
                        nr, nc = cr + dr, cc + dc
                        if (0 <= nr < h and 0 <= nc < w
                            and grid[nr][nc] == 1 and labels[nr][nc] == 0):
                            labels[nr][nc] = component
                            queue.append((nr, nc))
    return labels, component

def format_grid(grid):
    return "\n".join(" ".join(str(x) for x in row) for row in grid)

if __name__ == "__main__":
    sample = [
        [1, 0, 1, 1, 0],
        [1, 1, 0, 1, 0],
        [0, 0, 1, 1, 0],
        [1, 0, 0, 0, 1],
    ]
    for conn in (4, 8):
        labels, count = label_dsu(sample, conn)
        print(f"{conn}-connectivity: {count} regions")
        print(format_grid(labels), "\n")
