import numpy as np 

#This code is funny and convoluted but it will produce points from a jagged torus. Strong linear algebra applications

# Satic stuff

R1 = 6
R2 = 2
PI = np.pi
increment = PI/6

# Satic stuff



# Genereate circle points

unrotated_circle_points = []

sweep_angle = 0

start_point = [R2, 0, 0]

X = start_point[0]
Y = start_point[1]
Z = start_point[2]


while sweep_angle < 2*PI:
    point = [X*np.cos(sweep_angle) + Z*np.sin(sweep_angle),  Y, -X*np.sin(sweep_angle) + Z*np.cos(sweep_angle)]
    unrotated_circle_points.append(point)
    sweep_angle += increment

 
# Genereate circle points


#Generate donut points

donut_points = []

offset_vector = [R1, 0, 0]

sweep_angle = 0

while sweep_angle < 2*PI:

    circle = unrotated_circle_points.copy()
    for point in circle:
        
        x = point[0]
        y = point[1]
        z = point[2]

        rotated_circle_point = [x*np.cos(sweep_angle) - y*np.sin(sweep_angle), x*np.sin(sweep_angle)+ y*np.cos(sweep_angle), z]
        rotated_offset = [offset_vector[0]*np.cos(sweep_angle)- offset_vector[1]*np.sin(sweep_angle), offset_vector[0]*np.sin(sweep_angle) + offset_vector[1]*np.cos(sweep_angle), offset_vector[2]]

        point = [(rotated_circle_point[0]+ rotated_offset[0]), (rotated_circle_point[1]+ rotated_offset[1]), (rotated_circle_point[2]+ rotated_offset[2])]
        donut_points.append(point)

    sweep_angle += increment


unique_tuples = set(tuple(sublist) for sublist in donut_points)
donut_points = [list(sublist_tuple) for sublist_tuple in unique_tuples]

print(donut_points)

    



#Generate donut points






