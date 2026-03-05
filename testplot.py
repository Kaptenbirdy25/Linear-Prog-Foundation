import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

# Define the coordinates of the 3D polygon vertices
x = [5, 8.335, 1.47, 8.335, 1.47]
y = [5, 7.001, 5.51, 2, 2]
z = [10, 3.33, 11.804, 3.33, 3.33]

X1 = [5, 8.335, 8.335, 4.9]
Y1 = [5, 7.001, 2, 4.5005]
Z1 = [10, 3.33, 3.33, 3.33]

# Create a 3D plot
fig = plt.figure()
ax = fig.add_subplot(1, 2, 2, projection='3d')

ax.set_xlabel('X-Axis')
ax.set_ylabel('Y-Axis')
ax.set_zlabel('Z-Axis')
ax.plot_trisurf(X1, Y1, Z1,color='purple')

#bx = fig.add_subplot(1, 2, 1, projection='3d')
#bx.set_xlabel('X-Axis')
#bx.set_ylabel('Y-Axis')
#bx.set_zlabel('Z-Axis')
ax.plot_trisurf(x, y, z,color='purple')
#ax.plot_trisurf(x, y, z,color='red')
#ax.plot_tri
# Showing the above plot
plt.show()

# Define the vertices of the polygon
"""vertices = [list(zip(x, y, z))]

# Create a Poly3DCollection from the vertices
poly3d = Poly3DCollection(vertices, alpha=0.3, facecolors='cyan', edgecolors='black')

# Add the Poly3DCollection to the plot
ax.add_collection3d(poly3d)

# Set labels and title
ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')
ax.set_title('3D Polygon Plot from Points')

# Show the plot
plt.show()"""
