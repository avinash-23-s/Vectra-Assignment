import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

# Tile definitions (size: color)
tiles = {
    4: "lightgreen",
    3: "khaki",
    2: "lightcoral",
    1: "skyblue"
}


def spiral_order(M, N):
    """Generate coordinates in spiral order starting from center."""
    cx, cy = M // 2, N // 2
    steps = 1
    x, y = cx, cy
    yield x, y
    while steps < max(M, N):
        # directions: right, down, left, up
        for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            for _ in range(steps):
                x, y = x + dx, y + dy
                if 0 <= x < M and 0 <= y < N:
                    yield x, y
            if dx != 0:  # after horizontal move, increase step
                steps += 1


def can_place(grid, x, y, size):
    """Check if tile of given size fits starting at (x,y)."""
    M, N = grid.shape
    if x + size > M or y + size > N:  # boundary check
        return False
    return np.all(grid[x:x + size, y:y + size] == 0)


def place_tile(grid, x, y, size, tile_id):
    """Mark tile on grid."""
    grid[x:x + size, y:y + size] = tile_id


def fill_room(M, N):
    grid = np.zeros((M, N), dtype=int)
    tile_counts = {1: 0, 2: 0, 3: 0, 4: 0}
    tile_id = 1

    for x, y in spiral_order(M, N):
        if grid[x, y] != 0:
            continue
        for size in [4, 3, 2, 1]:  # try largest first
            if can_place(grid, x, y, size):
                place_tile(grid, x, y, size, tile_id)
                tile_counts[size] += 1
                tile_id += 1
                break
    return grid, tile_counts


def visualize(grid, tile_counts):
    M, N = grid.shape
    fig, ax = plt.subplots(figsize=(8, 6))
    for tid in np.unique(grid):
        coords = np.argwhere(grid == tid)
        if coords.size == 0: continue
        x0, y0 = coords.min(axis=0)
        x1, y1 = coords.max(axis=0)
        size = max(x1 - x0 + 1, y1 - y0 + 1)
        color = tiles.get(size, "white")
        ax.add_patch(Rectangle((y0, M - x1 - 1), size, size,
                               facecolor=color, edgecolor="black", lw=0.7))
    ax.set_xlim(0, N)
    ax.set_ylim(0, M)
    ax.set_aspect("equal")
    plt.gca().invert_yaxis()
    plt.title("Room Tiling with Minimum Tiles (Spiral Fill)")
    plt.axis("off")
    plt.show()

    print("Tile Counts:", tile_counts)


# --------------------------
# MAIN PROGRAM
# --------------------------
if __name__ == "__main__":
    M = int(input("Enter room height (rows): "))
    N = int(input("Enter room width (columns): "))

    grid, counts = fill_room(M, N)
    visualize(grid, counts)
