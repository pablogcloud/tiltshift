"""Centro Médico AVE · Monterrey, Nuevo León."""
from math import cos, pi, sin, sqrt
from math import cos, pi, sin, sqrt
from math import cos, pi, sin, sqrt
from art import floodlit, glass, glow, metal, silvered, warm


PLACE = dict(
    name='Centro Médico AVE',
    at=[-100.35334229, 25.66956821],
    angle=-18.2,
    group='building',
    view=[-3.19, 2.55, 51.75, 18.34, 59, -19],
    detail=108,
    replace=[[[-25.2, -17.6], [-21.2, -18.1], [21.09, -18.1], [21.09, 20.17], [-25.2, 20.17]]],
    lot={'ground': [[-26.2, -18.6], [-22.3, -19.1], [-13.42, -19.15], [21.97, -19.1],
                [21.97, 21.24], [-13.42, 21.24], [-26.2, 21.08]],
     'surface': 'plaza'},
    anchor=[1.53, 0.52, 110.8],
)


# The front and back shells meet at two vertical fins. Their unequal radii
# also set the runs of the two opposing inclines at the head of the tower.
RIDGE, EAST, WEST, SPAN = 0.64, 15.14, 10.81, 13.27
DECK, SILL, HEAD = 11.47, 55.08, 61.62
WALL, BACK, EDGE = "ebe8df", "dedbd3", "c3c0b7"
STONE, DARK = "d3d1cb", "555658"
PANE, SHADOW = glass("2c474a"), glass("203338")
ROOM, FOYER = warm("40595a"), warm("706353")
BLUE, DEEP = silvered("436c7f"), silvered("33586c")
FRAME, LIP = metal("8a9a9b"), "cec8b7"
FADE = floodlit("985915")
UPLIGHT = ((DECK, 15, "b97920"), (15, 20, "da8d19"), (20, 26, "e8990d"),
           (26, 32, "e9940b"), (32, 38, "de8810"), (38, 43, "c57912"),
           (43, 47, "a86512"), (47, 51, "8a5013"), (51, SILL, "603710"))


def edge(side, j, count):
    t = pi*(j/count-.5)
    return RIDGE+side*(EAST if side == 1 else WEST)*cos(t), side*SPAN*sin(t)


def incline(x, side=1):
    if side == 1:
        return 99.55-1.36*(x-RIDGE)
    return 110.54+1.35*(x-RIDGE)


def patch(m, a, b, lo, hi, z, h, offset, paint):
    x, y = a
    dx, dy = b[0]-x, b[1]-y
    r = offset / sqrt(dx*dx+dy*dy)
    p = (x+lo*dx+r*dy, y+lo*dy-r*dx)
    q = (x+hi*dx+r*dy, y+hi*dy-r*dx)
    m.quad((*p, z), (*q, z), (*q, z+h), (*p, z+h), paint)


def apertures(m, side, j, n, a, b):
    # Rows break into long dark slits at the transfer levels. At the top
    # and bottom the same precast module is increasingly left blank.
    at = min(j, n-1-j)
    limit = min(incline(a[0], side), incline(b[0], side))-.34
    for r in range(43):
        z = 12.69+2.19*r
        if z+.96 > limit or (at < 2 and SILL-1 < z < HEAD):
            continue
        strip = ((side == 1 and ((r == 10 and at >= 2) or (r == 20 and at >= 7)
                  or (r == 27 and at >= 2) or (r == 35 and at < 3)
                  or (r == 37 and at < 2))) or
                 (side == -1 and r in (16, 32, 35, 37) and 1 <= at <= 6))
        if not strip:
            if r < 5 and at > 0 and (j*11+r*17)%7 > r:
                continue
            if r >= 29 and side == 1 and at:
                if r > 34 or (r > 30 and at not in (3, 6, 9)) or (r+j)%6 == 0:
                    continue
            if r >= 34 and side == -1 and at and (r+2*j)%7 > 1:
                continue
        if strip:
            patch(m, a, b, 0, 1, z, .9, .082, PANE)
            if m.detail:
                patch(m, a, b, .477, .523, z, .9, .126, FRAME)
            continue
        paint = ROOM if r > 18 and (37*j+17*r+side*r*j)%23 == 5 else PANE
        if m.detail:
            patch(m, a, b, .235, .765, z-.06, 1.065, .047, EDGE)
            patch(m, a, b, .266, .734, z+.025, .94, .086, SHADOW)
            patch(m, a, b, .293, .718, z+.04, .829, .13, paint)
        else:
            patch(m, a, b, .255, .745, z, .98, .118, paint)


def recess(m, sign):
    # Each side has a genuine break in the wall, with glazing behind a red pier.
    y = sign*9.45
    right = edge(1, 2 if sign < 0 else 18, 20)
    left = edge(-1, 16 if sign < 0 else 2, 18)
    a, b = (left, right) if sign < 0 else (right, left)
    u, v = (a[0], y), (b[0], y)
    for p, q, shade in ((a, u, EDGE), (u, v, DEEP), (v, b, EDGE)):
        patch(m, p, q, 0, 1, SILL, HEAD-SILL, 0, shade)
    ring = [a, (RIDGE, sign*SPAN), b, v, u]
    m.cap(ring, SILL, STONE)
    m.cap(ring, HEAD, EDGE)
    m.box(RIDGE, sign*12.55, SILL, 1.14, 1.35, HEAD-SILL, "b32d30")
    for h in (0, 3.17):
        patch(m, u, v, .08, .28, SILL+.28+h, 2.61, .082, FOYER)
    if m.detail:
        for i in range(1, 7):
            patch(m, u, v, i/7-.007, i/7+.007, SILL, HEAD-SILL, .17, DARK)
        patch(m, u, v, 0, 1, SILL+3, .45, .16, DARK)
        m.light(RIDGE+1.6, sign*11.68, 58.5, 8.65, "ff9236")


def envelope(m, side, n):
    face = WALL if side == 1 else BACK
    for j in range(n):
        a, b = edge(side, j, n), edge(side, j+1, n)
        cut = min(j, n-1-j) < 2
        levels = UPLIGHT if m.detail else ((DECK, 40, "e59617"), (40, SILL, "9b6017"))
        for lo, hi, paint in levels:
            patch(m, a, b, 0, 1, lo, hi-lo, 0, floodlit(paint))
        z = HEAD if cut else SILL
        p, q = (*a, incline(a[0], side)), (*b, incline(b[0], side))
        m.quad((*a, z), (*b, z), q, p, face)
        m.tri((RIDGE, 0, incline(RIDGE, side)), p, q, BLUE if side == 1 else EDGE)
        if m.detail:
            m.beam(p, q, .185, LIP, 5)
            if j%2 == 0:
                patch(m, a, b, 0, .024, z, min(p[2], q[2])-z-.25, .046, STONE)
        apertures(m, side, j, n, a, b)


def crown(m):
    # The white head wall projects above the steep blue fan. The fan is
    # planar, so the ribs can follow the actual intersection with the shell.
    m.box(RIDGE-.17, 0, 99.15, .48, 2*SPAN, 11.39, WALL)
    m.box(RIDGE+.38, 0, 99.01, .88, 2*SPAN+.24, .87, LIP)
    for s in (-1, 1):
        for z, top, color in ((DECK, SILL, FADE), (HEAD, 110.54, EDGE)):
            m.box(RIDGE-.21, s*SPAN, z, .54, 1.36, top-z, color)
        m.box(RIDGE-.18, s*(SPAN-.16), 110.54, .34, .34, .26, glow("ff703e"))
    if not m.detail:
        return
    for i in range(-10, 11):
        y = i*1.18
        x = RIDGE+EAST*sqrt(1-(y/SPAN)**2)
        m.beam((RIDGE+.29, y, 99.31), (x, y, incline(x)+.142), .066, FRAME, 4)
    for i in range(1, 9):
        x = RIDGE+1.68*i
        y = SPAN*sqrt(1-((x-RIDGE)/EAST)**2)
        z = incline(x)+.18
        m.beam((x, -y, z), (x, y, z), .09, DEEP, 4)
    m.box(RIDGE-.22, 0, 110.38, .62, 2*SPAN+.22, .16, STONE)
    m.light(RIDGE+2.35, 0, 103.8, 12, "66aeff")


def podium(m):
    # Two roof levels. The principal entries are set back from the south
    # edge of the slab, with the older block to the northeast left free.
    foot = [(-13.46, -18.72), (-12.4, -18.72), (-12.4, -15.2),
            (1.86, -15.2), (1.86, -18.72), (21.53, -18.72),
            (21.53, 20.95), (-13.46, 20.95)]
    m.prism(foot, 0, 5.15, STONE, cap=False)
    m.box(4.035, 1.115, 5.15, 34.99, 39.67, DECK-5.15, WALL, top="b9b8b2")
    m.box(-19.57, 1.18, 0, 12.22, 38.6, 9.58, BACK, top="898982")
    m.box(-5.24, -15.28, .18, 14, .32, 4.77, DEEP)
    m.box(-5.24, -15.52, .16, 5.38, .23, 3.79, FOYER)
    for x in (-11.48, .85):
        m.box(x, -18.08, 0, .74, .74, 5.15, EDGE)
    m.box(-5.25, -17.03, 4.91, 14.8, 3.66, .36, BACK)
    if not m.detail:
        return
    for x in (-10.45, -8.18, -5.24, -2.3, -.03):
        m.box(x, -15.71, .1, .17, .19, 4.84, DARK)
    for y in (-17.3, 19.65):
        m.box(-19.62, y, 9.58, 12.1, .37, .47, EDGE)
    for y in (-18.5, 20.72):
        m.box(4, y, DECK, 34.89, .3, .47, BACK)
    for x in (-13.21, 21.3):
        m.box(x, 1.1, DECK, .32, 39.24, .47, BACK)
    for j in range(24):
        t = j*pi/12
        x = RIDGE+(19 if cos(t) > 0 else 13.07)*cos(t)
        y = 16.14*sin(t)
        m.box(x, y, DECK, .79, .59, .18, DARK, t)
        m.beam((x, y, DECK+.18), (x-.29*cos(t), y-.29*sin(t), DECK+.66), .29, DARK, 4)
        m.light(x, y, DECK+.72, 4.23, "ffac51", bulb=True)


def build(m):
    podium(m)
    envelope(m, 1, 20)
    envelope(m, -1, 18)
    for side in (-1, 1):
        recess(m, side)
    crown(m)
