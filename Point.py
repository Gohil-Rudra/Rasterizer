class Point:
    def __init__(self,x=0,y=0,z=0,h=1):
        self.x = x
        self.y = y
        self.z = z
        self.h = h # it's that shading thing...
    def copy(self):
        return Point(self.x,self.y,self.z,self.h)
