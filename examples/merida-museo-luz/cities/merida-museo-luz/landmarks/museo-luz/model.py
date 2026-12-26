"""Museo de la Luz, Mérida. Local coordinates in metres."""
from math import cos, radians, sin
from art import glass, leaf, lit, metal, pavers, rectangle, silvered, window

PLACE = dict(at=[-89.61366111, 20.97693889],
             name='Museo de la Luz', group='attraction', view=[0, 0, 6.39, 19.65, 58, 48],
             detail=112,
             replace=[[[-19.4, -6.5],
                       [-5.8, -9.94],
                       [-5.8, -18.7],
                       [15.1, -18.7],
                       [15.1, -7.09],
                       [21.63, -7.09],
                       [21.63, 15.51],
                       [14.04, 15.51],
                       [14.04, 20.44],
                       [12.1, 20.44],
                       [-9.81, 25.05],
                       [-13.1, 17.8]]],
             lot=dict(surface="plaza", ground=[[-20.16, -7.19],
                                               [-19.98, -16.5],
                                               [-16.83, -18.31],
                                               [-6.65, -18.31],
                                               [-6.28, -19.69],
                                               [15.9, -19.69],
                                               [15.9, -7.96],
                                               [22.46, -7.96],
                                               [22.46, 16.41],
                                               [15.07, 16.41],
                                               [15.07, 21.42],
                                               [-10.59, 26.16],
                                               [-13.86, 18.57]]),
)


def room(i, j, side=0, rate=25):
    # Fixed apartment lights survive the switch to the overview mesh.
    return (i*239 + j*167 + (i+11)*(j+43)*7 + side*19 + i*i*13 + j*j*17) % 101 < rate


def rot(x, y, u, v, a):
    return x+u*cos(a)-v*sin(a), y+v*cos(a)+u*sin(a)


def planter(m, x, y, z, w, d, h=.62, a=0, tint="d4b397"):
    m.box(x, y, z, w, d, h, tint, a, top="76764e", bottom=False)
    m.box(x, y, z+h, w-.16, d-.16, .36, leaf("577247"), a, top=leaf("73905a"), bottom=False)


def shade(m, x, y, z, w, d, h, tint="aa714d", a=0):
    for s in (-1, 1):
        for t in (-1, 1):
            p = rot(x, y, s*(w/2-.32), t*(d/2-.28), a)
            m.box(*p, z, .23, .23, h, tint, a, bottom=False)
        m.box(*rot(x, y, 0, s*(d/2-.28), a), z+h-.14, w, .19, .29, tint, a)
    if m.detail:
        for i in range(round(w/.47)):
            p = rot(x, y, -w/2+.23+i*.47, 0, a)
            m.box(*p, z+h+.15, .17, d, .18, tint, a)
    else:
        m.box(x, y, z+h+.15, w, d, .14, tint, a)


def rooftop(m, x, y, z, w, d, height, a=0, tint="ccbea7"):
    m.box(x, y, z, w, d, height, tint, a, top="8a8780", bottom=False)
    if m.detail:
        for f in m.walls(rectangle(x, y, w+.05, d+.05, a)):
            f.box(f.length*.5, z+height-.1, f.length+.08, .18, .24, tint)
        if w > 2.8 and d > 1.9 and height > 1.15:
            for s in (-1, 1):
                m.box(*rot(x, y, w*s*.21, 0, a), z+height, w*.24, d*.55, .26,
                      metal("a4a8a0"), a, "6c7374", False)


CHALK = "eee5d2"
ALUMINIUM = metal("d6d9d2")
SCREEN = "d7d3c7"
GLAZING = glass("474f4c")
ROOF = "d4caba"
STONE = "c4ad91"


def screen(m, a, b, h, ny, d, sill=4.02):
    # Thin horizontal shelves and paired fins sit in front of recessed glazing.
    f = m.wall(a, b)
    w = f.length
    f.panel(w*.5, sill, w, h, glass("6c7472"), .07)
    nx = round(w/.62)
    pitch = w/nx
    for k in range(ny):
        z = sill+.01+k*h/ny
        for j in range(nx):
            if room(j, k, ny, 13):
                f.panel((j+.5)*pitch, z+.06, pitch-.11, h/ny-.12, window("a5b9b5"), .18)
        if m.detail:
            f.box(w/2, z, w, d, .097, SCREEN, d*.5+.3)
        else:
            f.panel(w/2, z, w, .18, SCREEN, .32)
    for j in range(nx+1):
        if m.detail:
            f.box(j*pitch, sill-.01, .11, d+.13, h+.06, ALUMINIUM, d*.5+.34)
            if j%2 == 0:
                f.box(j*pitch+.16, sill, .058, d*.93, h-.08, CHALK, d*.49+.31)
        elif j%2 == 0:
            f.panel(j*pitch, sill+.08, .2, h-.12, SCREEN, .42)


def wing(m, footprint, high, shade, base=None):
    # Low limestone plinth and a set-back door beneath each projecting gallery.
    m.prism(footprint if base is None else base, .03, 4, STONE, cap=False)
    m.prism(footprint, 4, high, CHALK, cap=shade, bottom=True)
    for f in m.walls(footprint):
        f.box(f.length*.5, high-.035, f.length+.08, .27, .51, "efebdd", -.07)
        if m.detail:
            f.panel(f.length*.5, 3.88, f.length, .11, "a08b6d", .038)


def entry(m, a, b, count, depth):
    f = m.wall(a, b)
    dx = f.length/count
    for j in range(count):
        painted = "554f4b" if j < count-2 else window("a7b3a9")
        f.panel((j+.5)*dx, .15, dx-.04, 3.75, painted, -depth+.14)
        f.box(j*dx, .13, .07, .13, 3.8, ALUMINIUM, -depth+.25)
        f.box((j+.5)*dx, 3.86, .65*dx, .14, .11, lit("ffeacc"), -depth/2)
        if j%2 == 0:
            m.light(*f.xy((j+.5)*dx, -.61), 3.48, 6.45, "ffecc9", True)
    f.box(f.length, .11, .1, .15, 3.88, ALUMINIUM, -depth+.21)


def galleries(m):
    # The western gallery runs obliquely into the older street grid.
    wing(m, [(-19.4,-6.5),(-5.6,-10),(.4,14.31),(-13.1,17.8)],
         13.82, "c1bfba",
         [(-19.4,-6.5),(-5.6,-10),(.4,14.31),(-13.1,17.8),
          (-14.14,13.79),(-11.31,13.05),(-15.23,-2.01),(-18.05,-1.28)])
    screen(m, (-14.14,13.79), (-18.05,-1.28), 8.8, 10, .43)
    entry(m, (-14.14,13.79), (-18.05,-1.28), 8, 2.9)

    # South return and the small open vestibule in its limestone plinth.
    wing(m, [(-5.8,-18.7),(15.1,-18.7),(15.1,2.68),(-.15,2.68),(-2.94,-7.53)],
         12.62, "c8c6c2",
         [(-5.8,-18.7),(-3.31,-18.7),(-3.31,-16.12),(8.88,-16.12),
          (8.88,-18.7),(15.1,-18.7),(15.1,2.68),(-.15,2.68),(-2.94,-7.53)])
    screen(m, (-3.3,-18.71), (9.61,-18.71), 5.08, 7, .28, 6.18)
    entry(m, (-3.31,-18.7), (8.88,-18.7), 6, 2.58)
    link = [(-6.86,-14.28),(-4.62,-15.18),(.93,5.41),(-3.53,6.15)]
    m.prism(link, .03, 10.65, GLAZING, cap=ROOF)
    f = m.wall((-3.53,6.15),(-6.86,-14.28))
    if m.detail:
        for i in range(16):
            f.box((i+.5)*f.length/16, 0, .085, .17, 10.64, ALUMINIUM)

    # Park side. The dark central field is deliberately left blank.
    wing(m, [(1.1,-7.09),(21.63,-7.09),(21.63,15.51),
             (14.04,15.51),(14.04,20.44),(-3.5,20.44),(-3.5,1.35)],
         11.66, "bdc0bd")
    f = m.wall((21.63,-7.09),(21.63,15.51))
    f.panel(11.33, 4.51, 8.67, 5.69, metal("403e3e"), .091)
    for s in (3.12, 19.64):
        f.panel(s, 6.72, 1.94, 1.86, STONE, .08)
        f.panel(s, 6.82, 1.7, 1.66, window("b4b5ac"), .12)
        m.light(*f.xy(s,.84), 2.05, 5.1, "f4d9ad")
    for a,b in ((6.97,14.91),(16.11,22.48)):
        f.panel((a+b)/2, .15, b-a, 3.31, "56514c", .11)
    for j in range(7):
        f.box(.46+j, .14, .033, .11, 3.76, "a79780", .045)
    if m.detail:
        for j in range(14):
            f.panel(j*1.6+.78, .28, .028, 3.51, "867963", .123)
    # Raised rear pavilion and a smaller projecting terrace.
    wing(m, [(-12.91,12.5),(-6.61,10.92),(-.6,13.38),(8.8,12.03),
             (12.15,20.67),(-9.81,25.05)], 14.98, "c5c5bf")
    f = m.wall((-9.81,25.05),(-12.91,12.5))
    f.panel(f.length*.58, 7.3, 5.9, 3.16, GLAZING)
    for i in range(4):
        f.box(f.length*.58+(i-1.5)*1.45, 7.3, .07, .2, 3.17, ALUMINIUM)
    f.panel(f.length*.8, .24, 4.76, 3.29, "595450")
    m.box(-2.27, 5.71, .04, 10.61, 13.5, 13.77, CHALK, top="b5b3af", bottom=False)


def roof(m):
    # Tank, short vent runs and a single dark light well.
    m.box(-6.04, 1.62, 13.82, 2.15, 2.14, 1.16, "316394", top="4575a0", bottom=False)
    m.box(-7.1, 8.46, 13.83, 5.75, 3.78, .31, CHALK, radians(-14), bottom=False)
    m.box(-7.1, 8.46, 14.14, 5.56, 3.6, .08, silvered("37485c"), radians(-14), bottom=False)
    for x,y,z,n in [(-8.2,17.21,15,5),(18.7,4.43,11.68,5),(10.92,-14.9,12.63,4)]:
        for j in range(n):
            m.column(x, y+j*1.69, z, .23, .49, ALUMINIUM, 8, cap="676e6b")
            if m.detail:
                m.column(x, y+j*1.69, z+.49, .32, .055, ALUMINIUM, 8)
    rooftop(m, 3.2, -6.06, 12.64, 5.23, 3.62, .88)
    m.box(12.32, -10.41, 12.64, 3.33, 2.64, .45, CHALK, top="7f8580", bottom=False)
    for x,y in [(9.81,2.72),(10.59,4.16)]:
        m.box(x, y, 11.71, .95, 1.04, .49, ALUMINIUM, top="7a827e", bottom=False)


def build(m):
    galleries(m)
    roof(m)
    m.prism([(-19.2,-16.1),(-17.82,-5.1),(-6.6,-6.75),(-4.41,-16.82),
             (-6.1,-17.44),(-16.63,-17.44)], .021, .106, pavers("dbceba"))
    planter(m, -14.5, -13.32, .11, 2.13, 2.27, .29, tint=CHALK)
    m.tree(-14.5, -13.32, .57, 8.44, "oak")
    m.light(-13.31, -13.59, .93, 5.97, "ffcf93")
    for x,y in [(-16.86,-14.69),(-11.88,-13.39),(-9.17,-15.49)]:
        m.box(x, y, .11, 1.73, .79, .48, CHALK, bottom=False)
    f = m.wall((-19.4,-6.5),(-5.6,-10))
    f.panel(6.77, .18, 7.54, 3.3, "515153", .11)
    for j in range(6):
        f.box(3.11+j*1.45, .22, .079, .21, 3.32, STONE, .32)
    if m.detail:
        for j in range(12):
            f.panel((j+.5)*f.length/12, 4.07, .027, 9.59, "dacebe", .089)
    m.light(*f.xy(1.61, 1.87), 1.56, 6.8, "f7cea6")
