import numpy as np

import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

import itertools

J = 0.544
B = 2.5
Ä = 2.25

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
strict_operators = {"<=": (lambda x,y: x<y), ">=": (lambda x,y: x > y)}

x = [0,0]

def in_feasible_region(constraint_list, x):
    for constraint in constraint_list:
        in_feasible_region = operators[constraint[4]](constraint[0]*x[0] + constraint[1]*x[1]+constraint[2]*x[2], constraint[3])
        if in_feasible_region == False:
            #print(constraint)
            return False
    return True

def strictly_in_feasible_region(constraint_list, x):
    for constraint in constraint_list:
        in_feasible_region = strict_operators[constraint[4]](constraint[0]*x[0] + constraint[1]*x[1]+constraint[2]*x[2], constraint[3])
        if in_feasible_region == False:
            #print(constraint)
            return False
    return True

def objective_function(x):
    z = J*x[0]+B*x[1]+Ä*x[2]
    return z


z_max = -99999

eq_matrix = np.array([constraint[:3] for constraint in constraint_list])

sol_matrix = np.array([constraint[3] for constraint in constraint_list])

rader = np.shape(eq_matrix)[0]

print("Möjliga lösningar är: (ha jordgubbar, ha bananer, ha äpplen)")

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
                #print(x)
                print([round(x[0],2),round(x[1],2),round(x[2],2)])
                #print(z)
                print(f"Omsättning: {round(z,2)} miljoner kr")
                x_list.append(x[0])
                y_list.append(x[1])
                z_list.append(x[2])
                if z > z_max:
                    z_max = z
                    x_solution = x

point_list=[np.array([x_list[i],y_list[i],z_list[i]]) for i in range(len(x_list))]
triangle_list=list(itertools.combinations(point_list,3))
boundary_triangles=[triangle for triangle in triangle_list if not strictly_in_feasible_region(constraint_list,sum(triangle)/3)]
#print(len(boundary_triangles))

print("\nMaximal vinst ges av:")
print([round(x_solution[0],2),round(x_solution[1],2),round(x_solution[2],2)])
print(f"Omsättning: {round(z_max,2)} miljoner kr")

fig = plt.figure()
ax = fig.add_subplot(1, 1, 1, projection='3d')

ax.set_xlabel('Jordgubbar')
ax.set_ylabel('Bananer')
ax.set_zlabel('Äpplen')
ax.set_title("Livet på farmen!")

for i in range(len(x_list)):
    ax.scatter(x_list[i],y_list[i], z_list[i], color="red", s=80)
ax.scatter(x_solution[0],x_solution[1], x_solution[2], color="orange", s=80)

for triangle in boundary_triangles:
    #print(*[[triangle[i][j] for j in range(3)] for i in range(3)])
    try:
        ax.plot_trisurf(*[[triangle[i][j] for i in range(3)] for j in range(3)], color='cyan', alpha=0.5)
    except:
        pass

ax.set_xlim(min(x_list)-2, max(x_list)+2)
ax.set_ylim(min(y_list)-2, max(y_list)+2)
ax.set_zlim(min(z_list)-2, max(z_list)+2)

plt.show()

#Gör en plot för varje enskild trialngel