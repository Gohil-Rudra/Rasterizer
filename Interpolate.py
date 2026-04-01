def Interpolate(i0,d0,i1,d1): # assuming i0 < i1
    # for our project i's will be integers(as they represent pixel) and
    # d's can be floats as they generic linear function values
    if i0 == i1:
        return [d0]

    intermediate = [] # will store f(i) for i in range [i_0,i_1] => intermediate[i_n-i_0] = f(i_n)
    a = (d1-d0) / (i1-i0)
    d = d0

    for i in range(i0,i1+1):
        intermediate.append(d)
        d += a # y(x+1) = a(x+1) + b = ax + b + a = y(x) + a

    return intermediate