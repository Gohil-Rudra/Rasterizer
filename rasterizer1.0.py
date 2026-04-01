from Pygame import Screen
from Lines import Lines
from Point import Point
import numpy as np
from Triangles import WireFrameTriangle,FilledTriangle
from ProjectVertex import ProjectVertex



canvas = Screen(600,600)
GREEN = np.array([0,255,0])
RED = np.array([255,0,0])
BLUE = np.array([0,0,255])
##################### Co-ordinate System(y-down) ###########################

Lines(Point(0,0),Point(1000,0),GREEN,canvas)  # +x axis
Lines(Point(0,0),Point(-1000,0),GREEN,canvas) # -x axis
Lines(Point(0,0),Point(0,1000),GREEN,canvas)  # +y axis
Lines(Point(0,0),Point(0,-1000),GREEN,canvas) # -y axis

###################################################################

#Lines(Point(-100,-100),Point(100,100),(255,0,0),canvas)
#WireFrameTriangle(Point(-200,250),Point(200,50),Point(20,250),BLUE,canvas)
#FilledTriangle(Point(-200,250,h = 0.01),Point(200,50),Point(20,250),GREEN,canvas)


# The four "front" vertices
vAf =  Point(-2, -0.5, 5)
p = ProjectVertex(vAf)
print(p.x,p.y)
vBf =  Point(-2,  0.5, 5)
vCf =  Point(-1,  0.5, 5)
vDf =  Point(-1, -0.5, 5)

# The four "back" vertices
vAb =  Point(-2, -0.5, 6)
vBb =  Point(-2, 0.5, 6)
vCb =  Point(-1,  0.5, 6)
vDb =  Point(-1, -0.5, 6)

Lines(ProjectVertex(vAf),ProjectVertex(vBf),RED,canvas)
Lines(ProjectVertex(vBf),ProjectVertex(vCf),RED,canvas)
Lines(ProjectVertex(vCf),ProjectVertex(vDf),RED,canvas)
Lines(ProjectVertex(vDf),ProjectVertex(vAf),RED,canvas)

Lines(ProjectVertex(vAb),ProjectVertex(vBb),GREEN,canvas)
Lines(ProjectVertex(vBb),ProjectVertex(vCb),GREEN,canvas)
Lines(ProjectVertex(vCb),ProjectVertex(vDb),GREEN,canvas)
Lines(ProjectVertex(vDb),ProjectVertex(vAb),GREEN,canvas)

Lines(ProjectVertex(vAf),ProjectVertex(vAb),BLUE,canvas)
Lines(ProjectVertex(vBf),ProjectVertex(vBb),BLUE,canvas)
Lines(ProjectVertex(vCf),ProjectVertex(vCb),BLUE,canvas)
Lines(ProjectVertex(vDf),ProjectVertex(vDb),BLUE,canvas)

canvas.Display()
