"""Línea 3 · Viaducto sobre Santa Lucía · Monterrey, Nuevo León. Local study."""
from art import metal

PLACE = {'name': 'Línea 3 · Viaducto sobre Santa Lucía',
 'at': [-100.298409927, 25.672437336],
 'angle': -7.1141,
 'group': 'bridge',
 'view': [0, 28, 16, 17.53, 63, -63],
 'detail': 290,
 'railCut': [[0, 59.5, 11, 459], [-2.48, 500.0, 12.0, 422]]}

# The Monterrey pack uses the 519 m test pool here. The south and north
# approach elevations below are adjusted to its existing two-metre grid.
# Platform ends at -170 / -52 m and 593 / 711 m. Include both
# station through tracks. Clear the side streets with the intermediate bays.
SUPPORTS = [-170, -145, -119, -92, -60, -26, 23, 52, 79, 109, 139, 169,
            199, 229, 259, 289, 327, 348, 377, 399, 429, 459, 489, 519,
            549, 576, 593, 621, 651, 678, 711]


def axis(y):
    # Follow the subtle lateral swing into the northern road median.
    return max(-2.86, min(0, -(y-248)*.034))


def floor(y):
    if -92 <= y <= 289:
        return road(y)+.15
    return -.89


def road(y):
    grades = [(-115.5,.27), (-92,1.59), (-60,3.56),
              (-26,5.44), (23,6.78), (79,7.47), (169,8.66),
              (229,8.37), (259,6.64), (289,4.38), (314.1,2.29)]
    for (a,h),(b,k) in zip(grades,grades[1:]):
        if y <= b:
            return h+(k-h)*(y-a)/(b-a)
    return grades[-1][1]


def height(y):
    if y < -52:
        return 17.11 + .006*(y+52)
    if y < 255:
        return 17.32 + .004*y
    return max(15.66, 18.34-.015*(y-255))


def build(m):
    ivory = "ddcfb1"
    rail = metal("665e57")
    for i,y in enumerate(SUPPORTS):
        h=height(y)
        x=axis(y)
        m.column(x,y,floor(y),1.14,h-2.27-floor(y),"c3b699",10)
        p=[(x-1.4,y-1),(x+1.4,y-1),(x+1.4,y+1),(x-1.4,y+1)]
        q=[(x-4.9,y-1.28),(x+4.9,y-1.28),(x+4.9,y+1.28),(x-4.9,y+1.28)]
        m.prism(p,h-2.38,h-1.32,"c6bcab",roof=q)
        m.box(x,y,h-1.32,9.8,2.56,.43,ivory)
        if m.detail and -52 < y < 593:
            m.column(x,y,h+1.04,.129,5.29,metal("67655e"),6)
            m.box(x,y,h+6.04,6.06,.17,.17,"685e51")
            for s in (-1,1):
                m.beam((x,y,h+4.88),(x+s*2.53,y,h+6.04),.068,rail,4)
        if i==0:
            continue
        a=SUPPORTS[i-1]
        for s in (-1,1):
            center=s*2.39

            def face(x,z,u,v,color):
                def at(dx,t,k):
                    return axis(t)+center+dx,t,height(t)+k
                m.quad(at(x,a,z),at(u,a,v),at(u,y,v),at(x,y,z),color)

            face(-2.31,0,2.31,0,"9a8f7c")
            face(2.13,-.89,-2.13,-.89,"b5a993")
            for side in (-1,1):
                face(side*2.13,-.89,side*2.31,1.21,ivory)
                if m.detail:
                    face(side*2.31,1.21,side*2,1.21,"f3e5ca")
                    face(side*2,1.21,side*1.86,0,"aa9c82")
                x=center+side*.72
                m.beam((axis(a)+x,a,height(a)+.22),(axis(y)+x,y,h+.22),.107,rail,4)
            if i==1 or y==SUPPORTS[-1]:
                end=a if i==1 else y
                m.box(axis(end)+center,end,height(end)-.89,4.36,.094,.89,"ae9d84")
            if m.detail:
                for j in range(round(y-a)):
                    t=a+j+.48
                    x=axis(t)+center
                    z=height(t)+.112
                    m.quad((x-1.26,t-.11,z),(x+1.26,t-.11,z),
                           (x+1.26,t+.11,z),(x-1.26,t+.11,z),"6d625b")
                for dz in (5.25,6.03):
                    m.wire((axis(a)+center,a,height(a)+dz),(axis(y)+center,y,h+dz),.035,rail)
                m.beam((axis(y)+center,y,h+5.25),(axis(y)+center,y,h+6.03),.052,rail,4)
