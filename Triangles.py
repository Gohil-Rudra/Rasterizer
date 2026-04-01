from Interpolate import Interpolate
from Lines import Lines
def WireFrameTriangle(P0,P1,P2,color,canvas):

    Lines(P0, P1, color,canvas)
    Lines(P1, P2, color,canvas)
    Lines(P0, P2, color,canvas)

def FilledTriangle(p0, p1, p2, color, canvas):

    P0 = p0.copy()
    P1 = p1.copy()
    P2 = p2.copy()

    # 6 4 2 -> 4 6 2 -> 4 2 6
    if P0.y > P1.y:
        P0,P1 = P1,P0
    if P1.y > P2.y:
        P1,P2 = P2,P1
    if P0.y > P1.y:
        P0,P1 = P1,P0

    # so now we have P0.y <= P1.y <= P2.y
    #         .P2

    #   .P1

    #            .P0

    # => P2-P0 is taller than P1-P0 (only considering the y-values)

    # Now find all the x's for a particular y
    # for each horizontal line y between the triangle's top and bottom
    # compute x_left and x_right for this y
    # DrawLine(x_left, y, x_right, y)

    # y => independent and x dependent
    x01 = Interpolate(P0.y, P0.x, P1.y, P1.x)
    h01 = Interpolate(P0.y, P0.h, P1.y, P1.h)

    x12 = Interpolate(P1.y, P1.x, P2.y, P2.x)
    h12 = Interpolate(P1.y, P1.h, P2.y, P2.h)

    x02 = Interpolate(P0.y, P0.x, P2.y, P2.x)
    h02 = Interpolate(P0.y, P0.h, P2.y, P2.h)

    # x_left and x_right so x01+x12 will form x_left and x02 will be x_right or vice versa


    x012 = x01 + x12[1:] # becz y1 will be in both we need to pop it from one...
    h012 = h01 + h12[1:]

    m = len(x012) // 2
    if x02[m] > x012[m]:
        x_left = x012
        h_left = h012

        x_right = x02
        h_right = h02

    else:
        x_left = x02
        h_left = h02

        x_right = x012
        h_right = h012

    for y in range(int(P0.y),int(P2.y)+1):

        x_l = int(x_left[y - int(P0.y)])
        h_l = h_left[y - int(P0.y)]

        x_r = int(x_right[y - int(P0.y)])
        h_r = h_right[y - int(P0.y)]

        all_h = Interpolate(x_l, h_l, x_r, h_r)

        for x in range(int(x_l),int(x_r)+1):
            canvas.PutPixel(x,y,color*all_h[x-x_l])







