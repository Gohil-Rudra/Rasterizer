r"""
Lines :

Horizontalish :

P = P0 + t*(P1-P0)
X = X0 + t(X1-X0) -> t = (X-X0)/(X1-X0)
Y = Y0 + t(Y1-Y0) -> Y = Y0 + (X-X0) * (Y1-Y0)/(X1-X0)
Y = Y0 + a(X-X0)
Y = aX + (Y0-aX0)
Y = aX + b

or

Verticalish :

t = (Y-Y0) / (Y1-Y0)
X = X0 + (Y-Y0) (X1-X0)/ (Y1-Y0)
a' = (X1-X0)/ (Y1-Y0)
X = X0 + (Y-Y0) * a'
X = a'Y + (X0 - a'Y0)
X = a'Y + b'

"""
from Pygame import Screen
import numpy as np

# Rasterize
def Line_horizontalish(p0,p1):
    x0, y0 = p0
    x1, y1 = p1

    if x0 > x1:
        x0,y0 , x1,y1 = x1,y1 , x0,y0

    a = (y1 - y0) / (x1 - x0)
    b = y0 - a * x0

    pixels = []

    y = a*x0 + b # y = y0
    for x in range(x0,x1+1):
        pixels.append( ( x, int(y) ) )
        y += a

    return pixels

def Line_verticalish(p0,p1):
    x0, y0 = p0
    x1, y1 = p1

    if y0 > y1:
        x0, y0, x1, y1 = x1, y1, x0, y0 # swap p0,p1

    a = (x1 - x0) / (y1 - y0)
    b = x0 - a * y0

    pixels = []

    x = a * y0 + b  # y = y0
    for y in range(y0, y1 + 1):
        pixels.append((int(x),y))
        x += a

    return pixels

def Line(p0,p1):
    x0,y0 = p0
    x1,y1 = p1
    dx = abs(x1-x0)
    dy = abs(y1-y0)

    if dx > dy: # horizontalish
        return Line_horizontalish(p0,p1)
    else:
        return Line_verticalish(p0,p1)

if __name__ == "__main__":
    canvas = Screen(600,700)
    Pixels = Line(np.array([1,50]) , np.array([100,50]))
    for x_pixel,y_pixel in Pixels:
        canvas.PutPixel(x_pixel,y_pixel,(255,0,0),2)
    canvas.Display()