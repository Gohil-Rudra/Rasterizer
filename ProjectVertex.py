from Point import Point
from ViewportToCanvas import ViewportToCanvas
d = 1
def ProjectVertex(P):
    P_x = ( P.x * d ) / P.z
    P_y = ( P.y * d ) / P.z
    P_ = Point(P_x,P_y)
    return ViewportToCanvas(P_)
    # note we return Point here too as ViewPort Return Point