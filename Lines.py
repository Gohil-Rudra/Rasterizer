from Interpolate import Interpolate

def Lines(p0,p1,color,canvas):

    # REMEMBER THAT TRIANGLE MALFUNCTION :)
    P0 = p0.copy()
    P1 = p1.copy()

    dx = abs(P1.x-P0.x)
    dy = abs(P1.y-P0.y)

    if dx > dy: # horizontal-ish -> do y = f(x)
        if P0.x > P1.x: #swap
            P0,P1 = P1,P0

        y_s = Interpolate(int(P0.x),P0.y,int(P1.x),P1.y)

        for x in range(int(P0.x),int(P1.x)+1):
            canvas.PutPixel(x,y_s[int(x-P0.x)],color)

    else: # vertical-ish -> do x = f(y)

        if P0.y > P1.y: #swap
            P0,P1 = P1,P0
        x_s = Interpolate(int(P0.y),P0.x,int(P1.y),P1.x)

        for y in range(int(P0.y),int(P1.y)+1):
            canvas.PutPixel(x_s[int(y-P0.y)],y,color)


