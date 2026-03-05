import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np




def fill_space_between_points_3d(points):
    """
    Fyller rymden mellan 3 punkter.
    """
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')
    print(points[2])
    ax.scatter(*zip(points[2]), c='purple', marker='o', s=200)
    # Plot the points
    ax.scatter(*zip(points[0], points[1], points[3]), c='red', marker='o', s=100)

    vertices = [points[0], points[1], points[3]]
    ax.add_collection3d(Poly3DCollection([vertices], facecolors='cyan', linewidths=1, edgecolors='r', alpha=0.3))

    ax.set_xlabel('X-axis')
    ax.set_ylabel('Y-axis')
    ax.set_zlabel('Z-axis')
    ax.set_title('Filled Space Between Given Points in 3D')

    plt.show()




x_list = []
y_list = []
z_list = []

def txt_file_to_constraint_list(file_name): 
    """Funktion som öppnar en fil med text och gör om texten till lista med begränsningar"""
    constraint_list = []
    with open(str(file_name),  encoding = "utf8") as file: #Använder 'with' för att filen ska stängas efter den har lästs.
        string_list = file.readlines()
    for row in string_list:
        row_list = row.split()
        for number in range(4):
            row_list[number] = float(row_list[number])
        constraint_list.append(row_list)
    return constraint_list


constraint_list = txt_file_to_constraint_list("constraints.txt")

operators = {"<=": (lambda x,y: x<=y), ">=": (lambda x,y: x >= y)}

x = [0,0]

def in_feasible_region(constraint_list, x):
    for constraint in constraint_list:
        in_feasible_region = operators[constraint[4]](constraint[0]*x[0] + constraint[1]*x[1]+constraint[2]*x[2], constraint[3])
        if in_feasible_region == False:
            #print(constraint)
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
            try:
                x = np.linalg.solve(matrix, solutions)
            except:
               pass
            if in_feasible_region(constraint_list, x):
                z = objective_function(x)
                x_list.append(x[0])
                y_list.append(x[1])
                z_list.append(x[2])
                if z > z_max:
                    z_max = z
                    x_solution = x


print(z_max)
print(x_solution)

points = []
for i in range(len(x_list)):
    points.append((x_list[i], y_list[i], z_list[i]))





fill_space_between_points_3d(points)
