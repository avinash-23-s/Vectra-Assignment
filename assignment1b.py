import numpy as np
import matplotlib.pyplot as plt
from shapely.geometry import Polygon

# 1. Input Data
vertices = np.array([
    (9.05, 7.76),
    (12.5, 3.0),
    (10.0, 0.0),
    (5.0, 0.0),
    (2.5, 3.0)
])

# Close the polygon (repeat first point)
poly = Polygon(vertices)
n = len(vertices)

# 2. Edges as vectors
edges = np.roll(vertices, -1, axis=0) - vertices

# 3. Area
shoelace_area = 0.5 * abs(np.dot(vertices[:,0], np.roll(vertices[:,1], -1)) -
                          np.dot(vertices[:,1], np.roll(vertices[:,0], -1)))
shapely_area = poly.area

# 4. Edge Lengths
edge_lengths = np.linalg.norm(edges, axis=1)

# 5. Interior Angles
angles = []
for i in range(n):
    A = vertices[i-1]        # prev
    B = vertices[i]          # current
    C = vertices[(i+1) % n]  # next
    BA = A - B
    BC = C - B
    cos_theta = np.dot(BA, BC) / (np.linalg.norm(BA) * np.linalg.norm(BC))
    angle = np.degrees(np.arccos(np.clip(cos_theta, -1.0, 1.0)))
    angles.append(angle)

# 6. Convexity
is_convex = all(a < 180 for a in angles)

# 7. Centroid
centroid = vertices.mean(axis=0)
shapely_centroid = (poly.centroid.x, poly.centroid.y)

# ---- Console Output ----
print("Polygon Area (Shoelace):", round(shoelace_area, 3))
print("Polygon Area (Shapely):", round(shapely_area, 3))
print("Edge Lengths:", np.round(edge_lengths, 2).tolist())
print("Interior Angles (deg):", np.round(angles, 2).tolist())
print("Is Convex:", is_convex)
print("Centroid (Average):", tuple(np.round(centroid, 3)))
print("Centroid (Shapely):", tuple(np.round(shapely_centroid, 3)))

# ---- Visualization ----
plt.figure(figsize=(6,6))
plt.fill(vertices[:,0], vertices[:,1], color="lightblue", alpha=0.5, edgecolor="black")

# Label vertices
for i, (x, y) in enumerate(vertices):
    plt.text(x, y, f"V{i+1}", fontsize=10, ha="center", va="bottom", color="blue")

# Centroid
plt.scatter(*centroid, color="red", zorder=5)
plt.text(*centroid, "Centroid", fontsize=9, ha="left", va="bottom", color="red")

# Annotate angles
for i, (x, y) in enumerate(vertices):
    plt.text(x, y-0.3, f"{angles[i]:.1f}°", fontsize=8, ha="center", color="darkgreen")

plt.title("Polygon Geometry with Centroid & Angles")
plt.axis("equal")
plt.show()
