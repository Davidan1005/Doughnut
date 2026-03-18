import math as mt
import os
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
        _ = os.system('cls') # For Windows
    else:
        _ = os.system('clear') # For Linux/macOS/POSIX

class Screen():

    def __init__(self, cols, rows):

        self.cols = cols
        self.rows = rows

        self.height = rows//2
        self.width = cols

        self.screen = []
        self.row = [' ']*self.width
        
        for i in range(self.height):
            self.screen.append(self.row.copy())
            
    def update_screen(self, coords: tuple, new_pixel: str):
        self.screen[coords[1]][coords[0]] = new_pixel

    def display_screen(self):
        for row in self.screen:
            print(''.join(row))

    def test_animation(self):
        for x in range(self.width):
            clear_screen()
            self.update_screen((x,2),'#')

            if x>0:
                self.update_screen((x-1,2),' ')

            self.display_screen()
            time.sleep(0.5)
            
            

    def draw_to_screen(self):
        pass
            
class Circle():
    """Practice to understand plotting geometry to terminal using parametric equations"""
    def __init__(self,minor_r, major_r,screen) -> None:
        self.minor_r = minor_r
        self.major_r = major_r
        
        theta = 0

        for i in range(20):
            theta += (2*mt.pi)/20
            self.circle = ((int(2*minor_r*mt.cos(theta))+20), int((minor_r*mt.sin(theta))+7) )
            print(self.circle)

            screen.update_screen(self.circle,'.')
            
class Doughnut():

screen = Screen(160,30)
screen.display_screen()




