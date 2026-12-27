"""80 Pine Street. Dark curtain wall on stepped terraces, with a long tower slab."""
from math import hypot
from art import edges, glass, lit, metal, rectangle, room_window, warm, window

PLACE = dict(name="80 Pine Street", at=[-74.0068050, 40.7061586], angle=0,
             group="tower", detail=88, view=[0, 0, 62, 17.5, 47, -92],
             anchor=[-3, 0, 153], replace=[[0, 0, 8, 8]])

PANE = "2c3d49"
SPANDREL = metal("465a69")
FRAME = metal("b3bdc4")
COPING = "c3c8ca"
DECK = "585d62"
LOUVRE = "23282e"
GRANITE = "202329"
LIMESTONE = "d5cdbd"

# Corners run counterclockwise from the Water Street and Maiden Lane corner.
E, N, W, S = (48.05, 2.05), (0, 49), (-46.59, -11.27), (-3.37, -44.79)
LEDGE = [(-11.72, 33.68), (-8.97, 31.63), (-33.66, -.68), (-36.55, 1.72)]
STRIP = [(-37.34, -18.44), (-36.41, -17.06), (-14.41, -33.93), (-15.47, -35.41)]
BASE = [E, N, W, S]
LOW = [E, N, *LEDGE, W, S]
MID = [E, N, *LEDGE, W, *STRIP, S]
TIER_14 = [(45.09, 2.32), (1.34, 45.13), (-41.84, -11.25), (-2.84, -40.93)]
TIER_18 = [(38.34, 2.6), (1.09, 38.88), (-36.84, -10.56), (-4.03, -36.06)]
TIER_20 = [(34.28, 2.65), (.72, 35.07), (-33.84, -9.5), (-4.59, -32.25)]
# The wing has no wall where it meets the tower.
WING = [(-9.22, -20.81), (-2.53, -25.87), (28.28, 2.13), (17.03, 13.57)]
TOWER = [(18.59, 15.57), (7.16, 24.44), (1.78, 28.63), (-2.16, 23.5), (-3.59, 24.57),
         (-25.53, -3.75), (-23.91, -5), (-27.78, -10), (-22.34, -14.25), (-10.91, -23.06)]
SLAB = [TOWER[0], TOWER[1], TOWER[8], TOWER[9]]
TANK_ROOM = [(12.59, -4), (6.91, .32), (.97, -7.5), (6.59, -11.87)]
HATCH = [(-5.41, -6.68), (-7.59, -4.87), (-9.72, -7.5), (-7.47, -9.31)]


def inset(path, d):
    """Shift an open path to its left and join neighbouring segments."""
    lines = []
    for (x, y), (u, v) in zip(path, path[1:]):
        k = hypot(u-x, v-y)
        a, b = (u-x)/k, (v-y)/k
        lines.append((x-b*d, y+a*d, a, b))
    out = [lines[0][:2]]
    for (x, y, a, b), (u, v, p, q) in zip(lines, lines[1:]):
        t = ((u-x)*q-(v-y)*p)/(a*q-b*p)
        out.append((x+a*t, y+b*t))
    (x, y), (u, v) = path[-2:]
    a, b = lines[-1][2:]
    return out + [(u-b*d, v+a*d)]


def curtain_wall(m, a, b, z, top, floors, side, vents=(), crown=0):
    """Alternate spandrels and panes, then lay the bright mullions over them."""
    w = m.wall(a, b)
    h = (top-crown-z)/floors
    c = w.length/2
    low = z
    for j in range(floors):
        sill, head = z+(j+.29)*h, z+(j+.77)*h
        w.panel(c, low, w.length, sill-low, SPANDREL, 0)
        w.panel(c, sill, w.length, head-sill, LOUVRE if j in vents else glass(PANE), 0)
        low = head
    w.panel(c, low, w.length, top-crown-low, SPANDREL, 0)
    if crown:
        w.panel(c, top-crown, w.length, crown, LOUVRE, 0)
    n = max(1, round(w.length/1.53))
    step = w.length/n
    # Three window modules make a room. The same rooms are lit at both scales.
    for j in range(floors):
        if j in vents:
            continue
        sill = z+(j+.29)*h
        for i in range(0, n-2, 3):
            s = (i+1.5)*step
            paint = room_window(PANE, *w.pt(s+side, sill))
            if paint == window(PANE):
                w.panel(s, sill+.06, 3*step-.18, .48*h-.12, paint, .05)
        if m.detail:
            for i in range(j % 2, n, 2):
                w.panel((i+.5)*step, sill+.2*h, step-.12, .1, FRAME, .07)
    if m.detail:
        for i in range(n+1):
            s = min(max(i*step, .07), w.length-.07)
            m.quad(w.pt(s-.07, z), w.pt(s-.07, z, .2), w.pt(s-.07, top, .2), w.pt(s-.07, top), FRAME)
            w.panel(s, z, .14, top-z, FRAME, .2)
            m.quad(w.pt(s+.07, z, .2), w.pt(s+.07, z), w.pt(s+.07, top), w.pt(s+.07, top, .2), FRAME)
    else:
        for i in range(0, n+1, 3):
            s = min(max(i*step, .1), w.length-.1)
            w.panel(s, z, .2, top-z, FRAME, .1)


def tier(m, ring, z, top, floors, vents={}, tops=None, crown=0, skip=()):
    for i, (a, b) in enumerate(edges(ring)):
        if i not in skip:
            curtain_wall(m, a, b, z, tops[i] if tops else top, floors, i, vents.get(i, ()),
                         crown+((tops[i]-top) if tops else 0))


def coping(m, a, b, z, height=.4):
    w = m.wall(a, b)
    w.box(w.length/2, z, w.length, .4, height, COPING, -.2)
    if m.detail:
        path = [w.pt(.3, z+1.15, -.25), w.pt(w.length-.3, z+1.15, -.25)]
        m.wire(*path, .035, "b9c0c4")


def terrace(m, ring, z, flush=()):
    m.cap(ring, z, DECK)
    for i, (a, b) in enumerate(edges(ring)):
        if i not in flush:
            coping(m, a, b, z)


def portal(m, w, centre, count):
    """Limestone frame, luminous glass above and a recessed glazed lobby."""
    bay = 8.5
    left = centre-count*bay/2
    for i in range(count+1):
        w.box(left+i*bay, -1, .95, .7, 9.1, LIMESTONE, .35)
    w.box(centre, 7.55, count*bay+.95, .7, .55, LIMESTONE, .35)
    for i in range(count):
        s = left+(i+.5)*bay
        w.panel(s, 4.05, bay-.95, 3.5, lit("d9c9a2"), .42)
        w.box(s, 3.8, bay-.95, .55, .25, metal("67727b"), .28)
        w.panel(s, .1, bay-.95, 3.7, warm("b5a68e"), .05)
        if m.detail:
            for j in range(7):
                w.panel(s+(j/6-.5)*(bay-1.1), 4.05, .13, 3.5, metal("646d74"), .47)
            for j in (-1, 0, 1):
                w.panel(s+j*1.9, .1, .1, 3.7, metal("59616a"), .1)
            w.panel(s, 2.6, bay-.95, .1, metal("59616a"), .1)
    m.light(*w.xy(centre, 2.2), .3, 8, "ffd9a0")


def street_front(m):
    m.sides(BASE, -1.2, BASE, 8.35, GRANITE)
    m.sides(BASE, 8.35, BASE, 9, metal("aeb5b9"))
    # Pearl Street and Maiden Lane have the broad entrances. Pine Street has one bay.
    doors = {0: (34, 3), 1: (37.5, 3), 2: (27.3, 1)}
    for i, w in enumerate(m.walls(BASE)):
        n = round(w.length/6.4)
        step = w.length/n
        span = (0, 0)
        if i in doors:
            centre, count = doors[i]
            portal(m, w, centre, count)
            span = (centre-count*4.25-.5, centre+count*4.25+.5)
        for j in range(n):
            s = (j+.5)*step
            if s+step*.41 > span[0] and s-step*.41 < span[1]:
                continue
            # Shop windows and blank metal bands. A few bays hold service grilles.
            grille = (3*j+i) % 7 == 2
            paint = LOUVRE if grille else room_window("5d7180", *w.pt(s, .5))
            w.panel(s, .35, step*.8, 3.5, paint, .06)
            w.panel(s, 3.95, step*.8, .75, metal("55697a"), .1)
            if m.detail:
                w.panel(s, 5.5, step*.8, 1.7, glass("36454f"), .06)
                if not grille:
                    w.panel(s, .35, .1, 3.5, FRAME, .1)
        if m.detail:
            for j in range(1, n):
                s = j*step
                if not span[0]-.3 < s < span[1]+.3:
                    w.panel(s, -1, .16, 9.35, metal("8b9399"), .08)


def fan(m, x, y, z):
    n = 16 if m.detail else 8
    m.column(x, y, z, 2.95, 1.2, "a49b8b", n, cap="3b4146")
    if m.detail:
        for i in range(3):
            m.box(x, y, z+1.24, 5.2, .75, .08, "d3d7d6", i*1.0472, bottom=False)
        m.column(x, y, z+1.3, .55, .25, "9aa3a8", 8)


def tower_roof(m):
    m.cap(SLAB, 150.5, "50555c", [HATCH])
    m.sides(HATCH[::-1], 147.6, HATCH[::-1], 150.5, "4a4f54")
    m.cap(HATCH, 147.6, "2f3338")
    for i in (0, 2, 3):
        coping(m, SLAB[i], SLAB[(i+1) % 4], 150.5, .3)
    # Cooling plant sits in a deep open well behind the western parapet.
    path = TOWER[1:9]
    inner = inset(path, .42)
    for a, b, c, d in zip(path, path[1:], inner, inner[1:]):
        m.quad((*a, 151.8), (*b, 151.8), (*d, 151.8), (*c, 151.8), COPING)
        m.quad((*d, 144.9), (*c, 144.9), (*c, 151.8), (*d, 151.8), "727a80")
    for a, b in ((path[0], inner[0]), (inner[-1], path[-1])):
        m.quad((*b, 150.5), (*a, 150.5), (*a, 151.8), (*b, 151.8), COPING)
    m.cap(path, 144.9, "5b6064")
    a, b = SLAB[2], SLAB[1]
    m.quad((*a, 144.9), (*b, 144.9), (*b, 150.5), (*a, 150.5), "687078")
    w = m.wall(TOWER[4], TOWER[5])
    w.box(18.2, 144.9, 31.6, 7, 4.1, "9c9383", -4.4)
    for i in range(4):
        fan(m, *w.xy(6.3+7.8*i, -4.4), 149)
        if m.detail and i:
            s = 2.4+7.8*i
            for q in (-2.8, 2.8):
                m.beam(w.pt(s-1.1, 150.7, -4.4-q), w.pt(s+1.1, 150.7, -4.4+q), .12, "7e8689", 4)
    m.column(2, 23.5, 144.9, 2.5, 4.4, "a7afb3", 14 if m.detail else 8, cap=False)
    m.dome(2, 23.5, 149.3, 2.5, 1.7, metal("c9d0d3"), 14 if m.detail else 8, 3 if m.detail else 2)
    angle = .919
    m.box(-22.6, -9.9, 144.9, 4.4, 3.6, 4, "8b9397", angle)
    if m.detail:
        for d in (-1, 1):
            m.column(-22.6+d*.65, -9.9+d*.85, 148.9, .8, .3, "3e454a", 10)


def tank(m):
    """Timber tank in its open screened room on the wing roof."""
    ring = TANK_ROOM
    inner = inset(ring+[ring[0], ring[1]], .22)
    inner = [inner[4], *inner[1:4]]
    m.sides(ring, 83.2, ring, 90.6, "858c90")
    m.sides(inner[::-1], 83.2, inner[::-1], 90.6, "6d7479")
    m.cap(ring, 90.6, COPING, [inner])
    n = 16 if m.detail else 8
    m.column(6.77, -5.76, 85, 2.7, 4.3, "8b6748", n, cap=False)
    m.column(6.77, -5.76, 89.3, 2.85, 1.2, "b99467", n, 0)


def roof_garden(m):
    # The 23rd-floor terrace opened after the 2022 aerial.
    m.cap(WING, 83.2, "c2bcae")
    for a, b in zip(WING, WING[1:]):
        coping(m, a, b, 83.2)
    w = m.wall(WING[1], WING[2])
    for x, y in ((18.8, 3.6), (-.2, -16.2)):
        angle = .739
        m.box(x, y, 86.1, 6, 4.8, .22, "8d7a66", angle)
        if m.detail:
            for a, b in rectangle(x, y, 5.6, 4.4, angle):
                m.beam((a, b, 83.2), (a, b, 86.1), .1, "8d9498", 4)
    if m.detail:
        for i in range(7):
            x, y = w.xy(3+i*5.8, -1.3)
            m.column(x, y, 83.2, .6, .7, "6b6f70", 8, .75)
            m.tree(x, y, 83.8, 2.1+.25*(i % 3), "")


def build(m):
    street_front(m)
    m.cap(LEDGE[::-1], 9, DECK)
    coping(m, LEDGE[0], LEDGE[3], 9)
    tier(m, LOW, 9, 36.1, 7, {7: (2,)})
    m.cap(STRIP[::-1], 36.1, DECK)
    coping(m, STRIP[0], STRIP[3], 36.1)
    tier(m, MID, 36.1, 42.7, 2)
    # The Pearl Street wall continues straight up behind its low ledge.
    terrace(m, MID, 42.7, (3,))
    tier(m, TIER_14, 42.7, 49.8, 2)
    terrace(m, TIER_14, 49.8)
    tier(m, TIER_18, 49.8, 64.2, 4)
    terrace(m, TIER_18, 64.2)
    tier(m, TIER_20, 64.2, 72.2, 2)
    terrace(m, TIER_20, 72.2)
    tier(m, WING, 72.2, 83.2, 3, skip=(3,))
    roof_garden(m)
    tank(m)
    tops = [150.5]+[151.8]*7+[150.5]*2
    tier(m, TOWER, 72.2, 150.5, 20, {4: (1,)}, tops, 5.8)
    tower_roof(m)
