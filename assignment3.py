import matplotlib.pyplot as plt
import random


def place_bins(container_w, container_h, bins):
    placed, unplaced = [], []
    positions = {}  # store bin positions

    x, y = 0, 0
    row_height = 0

    for bid, bw, bh in bins:
        # Check if bin fits in container at all
        if bw > container_w or bh > container_h:
            unplaced.append(bid)
            continue

        # If doesn't fit in current row → move to next row
        if x + bw > container_w:
            x = 0
            y += row_height
            row_height = 0

        # If doesn't fit vertically → unplaced
        if y + bh > container_h:
            unplaced.append(bid)
            continue

        # Place bin
        positions[bid] = (x, y, bw, bh)
        placed.append(bid)

        # Update row
        x += bw
        row_height = max(row_height, bh)

    return positions, placed, unplaced


def visualize(container_w, container_h, positions):
    fig, ax = plt.subplots(figsize=(8, 6))

    # Draw container outline
    ax.add_patch(plt.Rectangle((0, 0), container_w, container_h,
                               fill=False, edgecolor="black", linewidth=2))

    # Draw bins
    for bid, (x, y, bw, bh) in positions.items():
        color = (random.random(), random.random(), random.random())
        ax.add_patch(plt.Rectangle((x, y), bw, bh, facecolor=color, edgecolor="black"))
        ax.text(x + bw / 2, y + bh / 2, str(bid), ha="center", va="center", fontsize=12, color="black")

    ax.set_xlim(0, container_w)
    ax.set_ylim(0, container_h)
    ax.set_aspect("equal")
    plt.title("Bin Packing (Row-wise)")
    plt.show()


# --------------------------
# MAIN PROGRAM
# --------------------------
if __name__ == "__main__":
    # Take container input
    container_w = int(input("Enter container width: "))
    container_h = int(input("Enter container height: "))

    # Take bins input
    bins = []
    n = int(input("Enter number of bins: "))
    for i in range(1, n + 1):
        bw = int(input(f"Enter width of bin {i}: "))
        bh = int(input(f"Enter height of bin {i}: "))
        bins.append((i, bw, bh))

    # Process
    positions, placed, unplaced = place_bins(container_w, container_h, bins)

    # Output
    print("\nPlaced bins:", placed)
    print("Unplaced bins:", unplaced)

    # Visualization
    visualize(container_w, container_h, positions)
