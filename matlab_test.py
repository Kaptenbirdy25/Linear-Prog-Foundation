import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

# Define the coordinates of the 3D polygon vertices
x = [5, 8.335, 1.47]
y = [5, 7.001, 5.51]
z = [10, 3.33, 11.804]

a = [1, 1, 0]
b = [1, 1, 0]
c = [0, 1, 0]

d = [0, 1, 1]
e = [0, 0, 1]
f = [0, 0, 1]

# Create a 3D plot
fig = plt.figure()

ax = fig.add_subplot(1,1,2, projection='3d')
ax.plot(1,1,1)

# Define the vertices of the polygon
vertices = [list(zip(x, y, z))]

# Create a Poly3DCollection from the vertices
poly3d1 = Poly3DCollection(vertices, alpha=1, facecolors='cyan', edgecolors='black')

# Add the Poly3DCollection to the plot
ax.add_collection3d(poly3d1)

vertices = [list(zip(a, b, c))]

poly3d2 = Poly3DCollection(vertices, alpha=1, facecolors='red', edgecolors='black')

ax.add_collection3d(poly3d2)

vertices = [list(zip(d, e, f))]

poly3d3 = Poly3DCollection(vertices, alpha=1, facecolors='green', edgecolors='black')

#ax.add_collection3d(poly3d3)

# Set labels and title
ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')
ax.set_title('3D Polygon Plot from Points')

# Show the plot
plt.show()
