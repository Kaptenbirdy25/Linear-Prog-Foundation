import numpy as np

from matplotlib import *


"""with open("ekvationer","r", encoding="utf-8") as file:
    new_file = file.read()
    constrains = new_file.split()"""


constraint_list = [[1/2, 1/3, 1/4, 130, "<="], [1/2, 2/3, 1/8, 170, "<="], [1, 0, 0, 0, ">="], [0, 1, 0, 0, ">="],[0,0,1,0, ">="]]

operators = {"<=": (lambda x,y: x<=y), ">=": (lambda x,y: x >= y)}

x = [0,0]

def in_feasible_region(constraint_list, x):
    for constraint in constraint_list:
        in_feasible_region = operators[constraint[4]](constraint[0]*x[0] + constraint[1]*x[1]+constraint[2]*x[2], constraint[3])
        if in_feasible_region == False:
            return False
    return True

def objective_function(x):
    z = 2*x[0]+1.25*x[1]+3.5*x[2]
    return z


z_max = -99999

eq_matrix = np.array([constraint[:3] for constraint in constraint_list])

sol_matrix = np.array([constraint[3] for constraint in constraint_list])

rader = np.shape(eq_matrix)[0]

for i in range(0,rader-2):
    for j in range(i+1, rader-1):
        for k in range(j+1,rader):
            matrix = np.array([eq_matrix[i],eq_matrix[j],eq_matrix[k]])
            solutions = np.array([sol_matrix[i], sol_matrix[j],sol_matrix[k]])
            x = np.linalg.solve(matrix, solutions)
            if in_feasible_region(constraint_list, x):
                z = objective_function(x)
                if z > z_max:
                    z_max = z
                    x_solution = x
print(z_max)
print(x_solution)

