import numpy as np
import os
import time

# remember that infor being sent to screen needs to be 
# divided by 2 or it will be vertically stretched

class Screen():
    """ Screen class designed to emulate width and height in terms of pixels"""
    def __init__(self, width, height) -> None:
        # width and height values are in terms of x and y values I will manipulate
        # Initialising the screen takes care of aspect ratio troubles 
        self.height = height
        self.width = width

        self.cols = self.width
        self.rows = self.height//2

        self.pixel_rows = []
        self.zbuffer = []
        self.screen = [self.pixel_rows, self.zbuffer]

        # build blank screen
        row = ['#']* self.width 
        z_row = [0]* self.width

        for i in range(self.rows):
            self.screen[0].append(row.copy())
            self.screen[1].append(z_row.copy())
        # build blank screen 

        self.blank_screen = self.screen.copy()
        

    def display_screen(self):
        """Display screen's current state"""
        screen = ""
        for row in self.screen[0]:
            rowstr = "".join(row) +"\n"
            screen = screen + rowstr 
        print(screen)

    def draw_pixel(self, coords, new_pixel, z=0):
        """Only function that can directly modify screen buffer"""
        self.screen[0][(coords[1]//2)-1][coords[0]-1] = new_pixel

        if z!=0:
            self.screen[1][(coords[1]//2)-1][coords[0]-1] = z


    def test_animation(self):
        for x in range(self.width):
            clear_terminal()
            self.draw_pixel([x,4], '0')

            if x>1:
                self.draw_pixel((x-1, 4), ' ')
            self.display_screen()
            time.sleep(1)

    def clear_screen(self):
        self.screen = self.blank_screen

    def check_pixel_z(self, coords):
        z_value = self.screen[1][coords[1//2-1]][coords[0]-1]
        return z_value
    
    def plot_to_screen(self,plot_info):
        """Takes in plot info as 2d point array with z values and plots them to screen conditionally based on z values"""
        num_of_points = len(plot_info[0])

        for i in range(num_of_points):
            if plot_info[1][i] > self.check_pixel_z(plot_info[0][i]):
                self.draw_pixel(plot_info[0][i], ".", z = plot_info[1][i])





def clear_terminal():
    if os.name == 'nt':
        _ = os.system('cls')
    else:
        _ = os.system('clear')

def map_to2d(points3d):
    points2d = []
    zs = []

    for point in points3d:
        x = point[0]/(2*point[2]) + 30
        y = point[1]/(2*point[2]) + 30

        point2d = [x, y]

        points2d.append(point)
        zs.append(point[2])

    return [points2d, zs]



def get_points():
    pass
# THE DONUT

# Static stuff
small_step = np.pi/72
large_step = np.pi/36

r = 2
R = 4
# Static stuff

# angle increments to build the donut
phi = 0
theta  = 0
# angle increments to build the donut

# points to be rotated for the motion and shit
original_points = []
# points to be rotated for the motion and shit

# Range of values:

# biggest x: 6.0
# biggest y: 6.0
# biggest z: -1.2924356595460694e-14
# smallest x: -6.0
# smallest y: -6.0
# smallest z :-2.0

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
        original_points.append(point)
    
    theta = 0
    phi+=large_step

bigx = point[0]
bigy = point[1]
bigz = point[2]

smallx = point[0]
smally = point[1]
smallz = point[1]

for point in original_points:
    if point[0]>bigx:
        bigx = point[0]
    if point[1]>bigy:
        bigy = point[1]
    if point[2]>bigz:
        bigx = point[2]

    if point[0] < smallx:
        smallx = point[0]
    if point[1] < smally:
        smally = point[1]
    if point[2] < smallz:
        smallz = point[2]

print(bigx)
print(bigy)
print(bigz)
print(smallx)
print(smally)
print(smallz)
    
    



screen1 = Screen(140,70)

