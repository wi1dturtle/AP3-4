import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import Delaunay, Voronoi, voronoi_plot_2d
import math

n=5
station_coords = np.random.uniform(low=0, high=15, size=(n, 2))


your_location = np.random.uniform(low=0, high=15, size=2)

# Compute Delaunay Triangulation
tri = Delaunay(station_coords)

# Compute Voronoi Diagram
vor = Voronoi(station_coords)

# 4. Find Closest Gas Station
dist=math.inf
close=[0,0]
for point in station_coords:
    cur=np.linalg.norm( point-your_location)
    if dist>cur:
        dist=cur
        close=point


# 5. Visualization
fig, ax = plt.subplots(figsize=(8, 8))

# Plot Voronoi diagram
voronoi_plot_2d(vor, ax=ax, show_vertices=False, line_colors='orange')

# Plot Delaunay triangulation
for simplex in tri.simplices:
    pts = station_coords[simplex]
    ax.plot(np.append(pts[:, 0], pts[0, 0]),np.append(pts[:, 1], pts[0, 1]),'b-')

# Plot gas stations
ax.scatter(station_coords[:, 0], station_coords[:, 1], c='red', s=100, label='Gas Stations')

# Plot your location
ax.scatter(your_location[0], your_location[1], c='blue', s=150, marker='*', label='Your Location')

# Draw line to the closest station
closest_x, closest_y = close[0], close[1]
ax.plot([your_location[0], closest_x], [your_location[1], closest_y], 'g--', label='Closest')

ax.set_xlim(0, 15)
ax.set_ylim(0, 15)
ax.set_title("Fuel Decision")
ax.set_xlabel("X Coordinate")
ax.set_ylabel("Y Coordinate")
ax.legend()
ax.grid(True)

plt.show()


print(f"Your location: ({your_location[0]}, {your_location[1]})")
print(f"Closest station: {close[0]} at ({closest_x}, {closest_y})")
print(f"Distance: {dist} units")