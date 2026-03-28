import os
import numpy as np
import time

# to do:
# make screen abstraction in terminal
# represent 3d object and map it to 2d with lighting
# print to screen
# start new frame
# apply rotations
# map rotated object to 2d
# continue

# things I learnt:
# I now know how to check if python is using aliasing: Id


def clear_screen():
    if os.name == 'nt':
        _ = os.system('cls')  # For Windows
    else:
        _ = os.system('clear')  # For Linux/macOS/POSIX


class Screen():

    def __init__(self, cols, rows):

        self.cols = cols
        self.rows = rows

        self.height = rows//2
        self.width = cols

        self.screen = []
        self.row = [' ']*self.width

        # Build the screen's initial state
        for i in range(self.height):
            self.screen.append(self.row.copy())

    def draw_pixel(self, coords: tuple, new_pixel: str):
        """Only function that directly modifies screen's state"""
        self.screen[coords[1]][coords[0]] = new_pixel

    def display_screen(self):
        """Display screen's current state"""
        for row in self.screen:
            print(''.join(row))

    def test_animation(self):
        for x in range(self.width):
            clear_screen()
            self.draw_pixel((x, 2), '#')

            if x > 0:
                self.draw_pixel((x-1, 2), ' ')

            self.display_screen()
            time.sleep(0.5)

    def draw_to_screen(self, points, pixel: list):
        """draw a set of pixels to screen with different optical density"""
        #  @%#*+=-:.
        #  .,-~:;=!*#$@
        for i in range(len(points)):
            self.draw_pixel(points[i], pixel[i])

    def clear_screen(self):
        self.screen = []
        for i in range(self.height):
            self.screen.append(self.row.copy())



class Circle():
    def __init__(self, radius, centre) -> None:
        self.points = []
        self.centre = centre
        num_of_points = 20
        increment = 2*np.pi/num_of_points
        angle = 0
        self.radius = radius

        for i in range(num_of_points) :
            point = [int(radius*np.cos(angle)) + centre[0], int(((radius*np.sin(angle)) + centre[1])/2), 5]
            self.points.append(point)
            
                
    def rotate(self, angle):
        self.unrotated_points = self.points
        self.rotated_points = []

        print(self.unrotated_points)
        
           
    
        for point in self.unrotated_points:
            new_x = (point[0]- self.centre[0])*np.cos(angle) - (point[2]- self.centre[2])*np.sin(angle) + self.centre[0]
            new_z = (point[0]- self.centre[0])*np.sin(angle) + (point[2]- self.centre[2])*np.cos(angle) + self.centre[2]
            point = [int(new_x),point[1],int(new_z)]
            self.rotated_points.append(point)
            
            
        
        print(self.rotated_points)
        return self.rotated_points

        
        

    def rotation_animation(self, screen):
        angle = 0
        for i in range(50):
            new_points = self.rotate(angle)
            angle += np.pi/10

            screen.draw_to_screen(new_points, ["."]*100)
            # screen.draw_to_screen(self.points, ["."]*100)
            screen.display_screen()
        


            


screen = Screen(160, 60)
circle = Circle(20, (80,30,5))

circle.rotation_animation(screen)





# screen.display_screen()

