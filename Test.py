
import numpy as np

A = np.array([[0.5,1/3],[1/2,2/3]])
b = np.array([130,170])

x = np.linalg.solve(A, b)

print(x)