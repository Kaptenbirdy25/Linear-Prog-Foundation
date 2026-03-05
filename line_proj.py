import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np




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

operators = {"<=": (lambda x,y: x<=y or np.isclose(x,y)), ">=": (lambda x,y: x >= y or np.isclose(x,y))}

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



# Define your three-dimensional points (x, y, z)
points = []
for i in range(len(x_list)):
    points.append((x_list[i], y_list[i], z_list[i]))


# Extract x, y, z coordinates from the points
x, y, z = zip(*points)

# Create a 3D plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Plot points
ax.scatter(x, y, z, c='r', marker='o', s=100)

# Plot lines between points
for i in range(len(points)):
    for j in range(i + 1, len(points)):
        ax.plot([x[i], x[j]], [y[i], y[j]], [z[i], z[j]], c='b')

# Set labels
ax.set_xlabel('X Label')
ax.set_ylabel('Y Label')
ax.set_zlabel('Z Label')

# Show the plot
plt.show()