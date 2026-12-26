"""La Nube · Arboleda, San Pedro Garza García, Nuevo León."""
from math import cos, sin, pi
from art import along, edges, glass, metal, rectangle, silvered, warm, water


PLACE = dict(
    name='La Nube',
    at=[-100.3550026, 25.64810343],
    angle=25.7,
    group='building',
    view=[-4.61, -19.72, 56.27, 17.94, 56, 124.3],
    detail=87,
    replace=[[[-14.0, 16.1], [-14.0, -23.1], [-16.1, -31.9], [-23.7, -38.7], [-29.3, -48.6],
      [-28.2, -54.8], [-21.5, -59.7], [3, -71.5], [10.4, -73.2], [16.1, -68.9],
      [18.1, -59.6], [14.6, -54.1], [2, -44.8], [-2.7, -39.7], [-3.5, -34.6], [-0.2, -28.4],
      [9.2, -21.0], [13.86, -14.44], [14.61, 8.43], [14.44, 17.42], [10.5, 23.6],
      [5.3, 24.6], [-8, 23.3], [-12.7, 20]]],
    lot={'ground': [[-15.66, 16.85], [-15.66, -22.85], [-17.48, -31], [-25.1, -37.83],
                [-30.95, -48.45], [-29.61, -55.89], [-22.28, -61.25], [2.5, -73.1],
                [10.8, -74.95], [17.68, -69.62], [19.85, -59.34], [15.9, -52.85], [3, -43.6],
                [-1.14, -38.94], [-1.88, -34.78], [1.13, -29.52], [10.43, -22.16],
                [15.44, -15.1], [16.3, 8.4], [16.08, 18], [11.83, 25.1], [5.3, 26.3],
                [-8.66, 24.88], [-14.1, 20.93]],
     'surface': 'plaza'},
    anchor=[0, 0, 130],
)


SKY = silvered("718fa2")
GRILLE = metal("95a0a7")
ROOM = warm("7293a5")
SHADOW = glass("385061")
EDGE = "c3b7a8"
CLAY = "d8b593"
FLOOR = "b6a698"
VESTIBULE = glass("476370")

# The two narrow ends split into a pair of lobes. The long faces have
# deeper balcony valleys at roughly a third and two thirds of the span.
SHAFT = [
    (-13.4,-16.5), (-12.8,-23.9), (-6.8,-26.1), (-1.8,-20.6),
    (4.2,-24.0), (9.5,-20.1), (14.7,-16.0), (14.5,-11.6),
    (9.7,-8.2), (14.8,-4.4), (15.1,4.2), (9.4,7.0),
    (14.4,11.7), (14.8,18.7), (9.3,25.0), (2.5,24.3),
    (-.5,19.9), (-5.3,24.2), (-11.0,21.1), (-14.3,16.7),
    (-13.8,11.4), (-9.4,7.2), (-14.1,3.0), (-14.5,-4.5),
    (-9.6,-9.2), (-14.0,-12.3),
]
VILLAS = [
    (-12,-15), (-14,-31), (-22,-36), (-27,-43), (-29.5,-50),
    (-26,-56), (-18,-62), (-13,-60), (-8,-66.6), (5,-72.5),
    (12,-73), (18.4,-63), (16.8,-56), (9,-51), (2.2,-44.7),
    (-6,-42), (-2.7,-32.5), (2.1,-19), (-6.5,-17),
]
STEP = [
    (-12,-16), (-14,-31), (-23.3,-39), (-26.5,-49),
    (-22,-54), (-16.4,-54.4), (-11,-52), (-6,-57.3),
    (4,-61), (10.3,-56), (3,-48), (-9,-42), (-5.5,-31), (-2,-19),
]
CLUB = [
    (-12,-16), (-14,-31), (-21.4,-39), (-20.7,-44),
    (-15.3,-48.3), (-8.4,-44), (-8.2,-34), (-2,-19),
]


def sweep(points, n):
    """Quadratic spans meet at their shared midpoint."""
    line = []
    for a,b,c in zip(points[-1:]+points[:-1], points, points[1:]+points[:1]):
        start, end = along(a,b,.5), along(b,c,.5)
        for j in range(n):
            t = j / n
            line.append(along(along(start,b,t), along(b,end,t), t))
    return line


def profile(points, n, deep):
    # Set the glass back into the balcony valleys under the continuous edge.
    outer = sweep(points, n)
    inner = []
    for i,(a,b) in enumerate(edges(outer)):
        dx,dy = b[0]-outer[i-1][0], b[1]-outer[i-1][1]
        radius = 1.32 if i//n in deep else .34
        f = radius / (dx*dx + dy*dy)**.5
        inner.append((a[0]-dy*f,a[1]+dx*f))
    return inner, outer


def residences(m, points, deep, base, dz, count, clay_to, offset):
    n = 2 if m.detail else 1
    inner, outer = profile(points,n,deep)
    roof = base + dz*count
    for j,side in enumerate(m.walls(inner)):
        bay = j//n
        recess = bay in deep
        width = side.length
        side.panel(width/2,base,width,roof-base,SHADOW if recess else SKY,0)
        # Dark rails and warm cladding diminish toward the upper glass.
        if m.detail and not recess:
            side.panel(.09,base,.113,roof-base,GRILLE,.07)
        if recess:
            if m.detail:
                for level in range(count):
                    side.panel(width/2,base+level*dz+.23,width,.81,glass("527285"),.68)
        elif bay%3 != 0:
            height = min(count, clay_to+bay%4) * dz
            fraction = .49 if bay%3 == 1 else .18
            side.panel(width*.56,base,width*fraction,height,CLAY,.11)
            if m.detail and height < roof-base:
                side.panel(width*.56,base+height,width*.18,roof-base-height,
                           silvered("a1aab2"),.08)
        # One deterministic set of occupied rooms at both detail levels.
        if j%n == 0:
            for floor in range(count):
                if (floor*23+bay*31+floor*bay+offset)%19 in (0,2):
                    side.panel(width*.29,base+floor*dz+.49,min(1.88,width*.44),
                               min(2.38,dz-.84),ROOM,.175)
    for k in range(count+1):
        z = base + k*dz
        lip = .43 if k in (0, count) else .32
        if m.detail:
            m.sides(inner,z-lip,outer,z-lip,"74685f")
            m.sides(outer,z,inner,z,FLOOR)
        m.sides(outer,z-lip,outer,z,EDGE)
    m.cap(inner,roof,FLOOR)
    return outer


def plinth(m, points, deep, front):
    n = 2 if m.detail else 1
    inner, outer = profile(points,n,deep)
    m.prism(inner,0,4.56,VESTIBULE,False)
    for i,side in enumerate(m.walls(inner)):
        w = side.length
        if m.detail:
            side.row(2,.26,3.71,w*.38,SHADOW,.19,.1)
        if i%n == 0:
            side.box(.21,0,.38,.64,4.57,"d8c6ad",.23)
        if i//n in front:
            side.panel(.5*w,.14,.91*w,3.07,warm("63818a"),.17)
            side.box(.5*w,3.44,w,1.55,.32,GRILLE,.65)
            if m.detail:
                side.box(.5*w,.0,.105,.28,3.46,GRILLE,.19)


def villa_terraces(m):
    plinth(m,VILLAS,(7,15),(12,))
    residences(m,VILLAS,(7,15),4.48,4.7,8,7,2)
    residences(m,STEP,(6,),42.08,3.57,2,2,3)
    residences(m,CLUB,(),49.22,3.57,3,2,6)
    # Private upper terraces and the club pool where the two wings meet.
    m.box(-12.8,-38.2,59.94,5.5,11.4,.24,"ddd2c2",.42)
    m.box(-12.8,-38.2,60.18,4.6,10.5,.09,water("549394"),.42)
    for x,y,z,a in ((5.6,-65,42.08,-.49),(-16.8,-54.6,42.08,-.49),
                    (-1,-53,49.22,-.51),(-18.2,-49.5,49.22,-.51)):
        m.box(x,y,z,5.3,1.6,.64,"ac9681",a,top="748153")
        if m.detail:
            m.tree(x,y,z+.62,2.66)
    m.light(-12,-38,61.67,6.9,"97ddd8")


def crown(m,ring,z):
    # The glass crest rises and dips over an open terrace.
    for i,(a,b) in enumerate(edges(ring)):
        def edge(j):
            theta = 2*pi*j/len(ring)
            return z+5.02+1.24*cos(5*theta-.43)+.45*sin(2*theta)
        za,zb = edge(i),edge(i+1)
        m.quad((*a,z),(*b,z),(*b,zb),(*a,za),silvered("728d9c"))
        m.quad((*b,z),(*a,z),(*a,za),(*b,zb),glass("4f7380"))
        if m.detail:
            m.wire((*a,za),(*b,zb),.09,GRILLE)
            m.wire((*a,z),(*a,za),.05,GRILLE)
    m.box(-1,-1,z,10.7,12.1,(129.6 if m.detail else 130)-z,glass("426479"),-.39,top="7e888d")
    m.box(1.35,-1,z,6.6,8.7,128.0-z,silvered("8c9ea7"),.22)
    if m.detail:
        for side in m.walls(rectangle(-1,-1,10.7,12.1,-.39)):
            side.row(6,z+.1,129.54-z,.12,GRILLE,out=.11)
            side.panel(side.length/2,z+3.2,side.length,.2,GRILLE,.14)
        m.box(-1,-1,129.56,8.8,9.9,.26,"657681",-.39)
        m.box(-1,-1,129.8,7.2,8.5,.2,"586875",-.39)
    # Curved swimming pool and two shaded lounges on the opposite ends.
    pool = sweep([(-11,-14),(-8,-19),(-1,-20),(5,-18),(8,-14),
                  (4,-11),(-2,-13),(-6,-11),(-10,-10)],2 if m.detail else 1)
    m.prism(pool,z,z+.38,"efe7d6",water("499dac"))
    for x,y,a in ((5.3,13.8,-.25),(-6.7,11.8,.32)):
        m.box(x,y,z+2.8,7.3,7.1,.22,"d4d3c8",a)
        for u,v in rectangle(x,y,6.91,6.71,a):
            m.box(u,v,z,.21,.21,2.86,GRILLE)
        if m.detail:
            for delta in range(-3,4):
                m.box(x+cos(a)*delta,y+sin(a)*delta,z+3,.12,7.12,.22,
                      "9da4a3",a)
    m.light(-3,-15,z+1.4,7.0,"84d7da")
    m.light(5,14,z+1.8,5.6)


def build(m):
    deep = (3,8,11,16,21,24)
    plinth(m,SHAFT,deep,(15,16))
    villa_terraces(m)
    rim = residences(m,SHAFT,deep,4.48,3.47,33,14,1)
    crown(m,rim,118.99)
    m.light(-1,21.62,3.2,6.3)
    m.light(12,-54.3,3.2,4.68)
