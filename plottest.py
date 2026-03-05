import matplotlib.pyplot as plt
import numpy as np

ax = plt.axes(projection='3d')

x_data = np.arange(0, 10, 1)
y_data = np.arange(0, 10, 1)

X, Y = np.meshgrid(x_data, y_data)
Z = 3.33

ax.plot_surface(X, Y, Z)
plt.show()