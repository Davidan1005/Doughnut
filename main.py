import numpy as np
import os
import time

def clear_screen():
    if os.name == 'nt':
        _ = os.system('cls')
    else:
        _ = os.system('clear')

# to do 
# implement z buffer
# clean up screen logic
# investigate and fix math math may be okay actually
# I want this code to make a set of points for the donut then each frame, compute a new set of points that were obtained from roatating the original points
# re-render and repeat
# The behaviour of the rendering is still mysterious to me

# Static stuff
small_step = np.pi/72
large_step = np.pi/36

r = 2
R = 4
# Static stuff

phi = 0
theta  = 0

points = []

# needs to become unrotated points

while phi < 2*np.pi:
    cosphi = np.cos(phi)
    sinphi = np.sin(phi)

    while theta < 2*np.pi:
        costheta = np.cos(theta)
        sintheta = np.sin(theta)

        x = cosphi*(R + r*costheta)
        y = sinphi*(R + r*costheta)
        z = r*sintheta

        theta += small_step
        point = [x,y,z]
        points.append(point)
    
    theta = 0
    phi+=large_step

def map_to_2d(point3):
    if point3[2] > 1:
        x = point3[0]/(point3[2])*3 + 60
        y = point3[1]/(point3[2])*3 + 15
    else:
        x =0
        y = 0
    mapped_point = [x,y]

    

    return mapped_point
    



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

    def draw_pixel(self, coords, new_pixel: str):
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
            time.sleep(0.01)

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


screen = Screen(160,80)

wait_time = 0

while wait_time < 1000:
    original_points = points.copy()

    for point in original_points:
        x = point[0].copy()
        y = point[1].copy()
        z = point[2].copy()
        
        point[0] = x
        point[1] = y*np.cos(small_step) - z*np.sin(small_step)
        point[2] = y*np.sin(small_step) + z*np.cos(small_step)

        point2d = map_to_2d(point)
        point2d[0] = int(point2d[0])*2
        point2d[1] = int(point2d[1])

        if point2d[0]<150 and point2d[1]<40 and point2d[0]>2 and point2d[1]>2:

            screen.draw_pixel(point2d, ".")
            

    time.sleep(0.000001)
    wait_time+=1
        
    screen.display_screen()
    screen.clear_screen()

    







            
