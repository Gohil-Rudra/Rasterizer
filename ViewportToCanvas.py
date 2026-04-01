from Point import Point
Cw = 600
Ch = 600

# viewport i took 1200 * 800
Vw = 500
Vh = 500

def ViewportToCanvas(P): # HERE P_ is P'
    Cx = P.x * Cw/Vw * 200
    Cy = P.y * Ch/Vh * 200
    return Point(Cx,Cy)