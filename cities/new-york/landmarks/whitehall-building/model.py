"""Two joined office slabs behind Battery Park, below a round-headed crest."""
from math import cos, pi, sin
from art import (ashlar, brick, glass, lit_stone, metal, rectangle, room_window,
                 warm)

PLACE = dict(name="Whitehall Building", at=[-74.0159933, 40.7054703],
             angle=-16.5, group="tower", detail=105, replace=[[0, 0, 6, 6]],
             view=[4, 0, 62, 17.75, 60, 38], anchor=[-2, 0, 135])

LIME = ashlar("e0d6c0")
STONE = "d8ccb4"
TAN = brick("a88b69")
BUFF = brick("d3ae7c")
STRIPE = "b87c55"
RED = brick("bd6b4b")
GOLD = brick("cfab74")
TERRA = "b9a88a"
CROWN = ashlar("c2b498")
RECESS = "a59478"
DARK = metal("3a3d40")
IRON = metal("b9beb9")
ROOF = "a59d8e"
TAR = "55575a"
PANE = "3f4e5a"

SOUTH, LINK, NORTH = -36.9, -15.9, 55.3   # original / court / annex limits
TOWER = -2.9
ANNEX = [(-18.7, TOWER), (14.8, TOWER), (14.9, 12), (2.3, 12),
         (2.3, 55.2), (-18.7, 55.4)]


def bays(m, w, n, z, floors, pitch, width=1.25, height=2.0, a=0, b=None,
         pair=True, out=.10, sill=STONE, gap=.18, hidden=0):
    """Occupancy is chosen once a room and is shared by both detail levels.

    The distant mesh omits rows below hidden, which neighbors or the narrow
    court conceal from every distant camera.
    """
    b = w.length if b is None else b
    step = (b-a)/n
    for j in range(floors):
        if not m.detail and z+j*pitch < hidden:
            continue
        for i in range(n):
            s, low = a+(i+.5)*step, z+j*pitch+.75
            paint = room_window(PANE, *w.pt(s, low))
            if m.detail and pair:
                for side in (-1, 1):
                    w.panel(s+side*(width+gap)/2, low, width, height, paint, out)
            else:
                w.panel(s, low, 2*width if pair else width, height, paint, out)
            if m.detail and sill:
                w.panel(s, low-.24, (2*width+gap if pair else width)+.3, .24,
                        sill, out+.04)


def band(w, z, h, tint, proud=.3, a=0, b=None):
    b = w.length if b is None else b
    if w.model.detail:
        w.box((a+b)/2, z, b-a, proud+.3, h, tint, proud/2-.15)
        return
    s = (a+b)/2
    w.panel(s, z, b-a, h, tint, proud)
    w.model.quad(w.pt(a, z+h, proud), w.pt(b, z+h, proud),
                 w.pt(b, z+h), w.pt(a, z+h), tint)


def crest(m, w, profile, base, depth, tint):
    """Extrude a varying parapet profile inward from the wall face."""
    for (s, z), (t, y) in zip(profile, profile[1:]):
        for sign, out in ((1, .25), (-1, .25-depth)):
            p = [w.pt(s, base, out), w.pt(t, base, out), w.pt(t, y, out), w.pt(s, z, out)]
            m.quad(*p[::sign], tint)
        m.quad(w.pt(s, z, .25), w.pt(t, y, .25), w.pt(t, y, .25-depth),
               w.pt(s, z, .25-depth), tint)
    for (s, z), flip in ((profile[0], 1), (profile[-1], -1)):
        p = [w.pt(s, base, .25-depth), w.pt(s, base, .25), w.pt(s, z, .25),
             w.pt(s, z, .25-depth)]
        m.quad(*p[::flip], tint)


def parapet(m, w, z, h, tint):
    x, y = w.xy(w.length/2, -.25)
    m.box(x, y, z, w.length, .5, h, tint, w.angle, bottom=False)


def original(m):
    def front(s, inset=0):
        t = s/54.93
        return (-18.7+54.9*t-inset*.031, SOUTH+1.7*t+inset)
    marks = [front(0), front(13.7), front(13.7, .55), front(41.23, .55),
             front(41.23), front(54.93)]
    ring = marks+[(36.1, LINK), (-18.7, LINK)]
    for z, top, tint in ((-.6, 10.5, LIME), (10.5, 27, TAN), (27, 64.4, BUFF),
                         (64.4, 77.7, BUFF)):
        m.prism(ring, z, top, tint, cap=ROOF if top > 77 else False)
    walls = m.walls(ring)
    faces = [(walls[0], 3), (walls[2], 6), (walls[4], 3),
             (walls[5], 4), (walls[7], 5)]
    for k, (w, n) in enumerate(faces):
        middle = k == 1
        step = w.length/n
        if middle:
            w.panel(w.length/2, 27, w.length, 37.4, RED, .035)
        elif m.detail:
            for j in range(11):
                for lift in (.18, .62, 2.92):
                    w.panel(w.length/2, 27+j*3.4+lift, w.length, .12, STRIPE, .035)
        if not middle:
            bays(m, w, n, .6, 1, 6, 1.35, 4.0)
            bays(m, w, n, 6.5, 1, 4, 1.25, 2.2)
        bays(m, w, n, 10.7, 4, 4.05, 1.2, 2.35)
        bays(m, w, n, 27, 11, 3.4, 1.12, 1.95, sill="b88d64")
        bays(m, w, n, 65, 1, 4, 1.1, 2.15)
        bays(m, w, n, 70.3, 2, 3.55, 1.05, 2.0)
        band(w, 10.1, .55, STONE, .32)
        band(w, 26.5, .7, TERRA, .5)
        band(w, 64, .55, TERRA, .35)
        street = k < 3
        band(w, 69.1, .85, DARK if street else TERRA, 1.25 if street else .25)
        band(w, 77.3, .55, DARK, .65 if street else .3)
        parapet(m, w, 77.7, 1.25, BUFF)
        if m.detail:
            for i in range(n+1):
                s = min(max(i*step, .35), w.length-.35)
                w.box(s, 65.4, .65, .35, 2.7, TERRA, .15)
                w.box(s, 70.2, .7, .3, 6.9, BUFF, .1)
            if not middle:
                for i in range(n):
                    s = (i+.5)*step
                    m.tri(w.pt(s-1.7, 25.1, .2), w.pt(s+1.7, 25.1, .2),
                          w.pt(s, 25.95, .2), STONE)
                for z in (2, 4, 6, 8):
                    w.panel(w.length/2, z, w.length, .1, "b9ad97", .05)
            for i in range(n):
                s = (i+.5)*step
                w.box(s, 73.9, 2.3, .4, .75, DARK, .22)

    # Three large entries span the six recessed bays. Panels stay blank.
    w = walls[2]
    for i in range(3):
        s = (i+.5)*w.length/3
        w.arch(s, .2, 6.2, 9.2, STONE, .12, 12 if m.detail else 6)
        w.arch(s, .2, 5, 8.3, glass("36434b"), .2, 12 if m.detail else 6)
        w.panel(s, .5, 3.0, 2.8, warm("bd8f59"), .27)
        w.box(s, 3.8, 5, .3, .6, DARK, .3)
        if m.detail:
            for q in (-1.5, 1.5):
                w.panel(s+q, .5, .14, 7, DARK, .32)
            for q in range(3):
                w.box(s, -.5, 5.2, 1.8-q*.5, .7+q*.2, STONE, 1.2-q*.25)
        x, y = w.xy(s, 2)
        m.light(x, y, 3, 7, "ffbf82")

    # The front gable and its blank oculus surround.
    mid = w.length/2
    crest(m, w, [(1.2, 79), (mid-2.5, 82.5), (mid, 83.1), (mid+2.5, 82.5),
                 (w.length-1.2, 79)], 77.9, .8, BUFF)
    n = 16 if m.detail else 7
    for r, tint, out in ((2.05, TERRA, .4), (1.05, glass(PANE), .55)):
        for i in range(n):
            p, q = 2*pi*i/n, 2*pi*(i+1)/n
            m.tri(w.pt(mid, 81.8, out), w.pt(mid+r*cos(p), 81.8+r*sin(p), out),
                  w.pt(mid+r*cos(q), 81.8+r*sin(q), out), tint)
    for x, y in [marks[0], marks[1], marks[4], marks[5]]:
        x += .8 if x < -10 else -.8
        m.box(x, y+.8, 77.7, 1.35, 1.35, 2, TERRA, bottom=False)
        m.column(x, y+.8, 79.7, .85, 2.5, TERRA, 4, .12, phase=pi/4)

    for a, b, n in ((14.8, 36.1, 4), (-18.7, 1, 3)):
        w = m.wall((b, LINK), (a, LINK))
        bays(m, w, n, 11, 19, 3.42, 1.1, 1.8, pair=False, hidden=62)
        parapet(m, w, 77.7, .9, BUFF)

    # Roof functions differ from west terrace to east equipment deck.
    m.box(-10.6, -26.2, 77.75, 11.5, 11.5, 1.0, "b7aa97", bottom=False)
    m.box(-10.6, -26.2, 78.75, 9.2, 9.2, .16, "a7987f", bottom=False)
    m.box(3.1, -25, 77.75, 6.7, 9, 3.1, metal("869093"), top=metal("9ca6a7"), bottom=False)
    m.box(12, -26.3, 77.75, 8, 10, .8, TAR, bottom=False)
    m.box(18.1, -20.2, 77.75, 3.2, 3.2, 3.6, metal("6fa089"), bottom=False)
    m.box(19.4, -28.7, 77.75, 3.6, 5.2, 2.2, metal("85949c"), bottom=False)
    m.box(28, -25.8, 77.75, 8.3, 13.5, 1.5, "8f654e", bottom=False)
    if m.detail:
        for y in (-29.8, -25.8, -21.8):
            m.box(28, y, 79.25, 5.4, 2.7, 1.1, metal("8c8780"), bottom=False)


def connector(m):
    # The plain court bays bend outward into the taller annex.
    n = 5
    curve = [(3-6.1*cos(t), TOWER-6.1*sin(t))
             for t in [i*1.237/n for i in range(n+1)]]
    ring = [(1, LINK), (14.8, LINK), (14.8, TOWER)]+curve
    m.prism(ring, 10, 88, GOLD, cap=TAR)
    for i, w in enumerate(m.walls(ring)):
        if 3 <= i < 3+n:
            w.panel(w.length/2, 10.5, w.length, 77.5, IRON, .03)
            bays(m, w, 1, 11, 21, 3.65, .92, 2.15, pair=False, sill=None, hidden=60)
            if m.detail:
                for j in range(21):
                    w.panel(w.length/2, 10.8+j*3.65, w.length, .2, "8f9894", .08)
        elif i == 3+n:
            bays(m, w, 2, 11, 21, 3.65, 1.1, 1.9, pair=False, hidden=60)
        if i != 2:
            parapet(m, w, 88, .9, GOLD)
    top = m.wall((1, LINK), (14.8, LINK))
    bays(m, top, 3, 79.6, 2, 3.8, 1.1, 1.8, pair=False)
    if m.detail:
        for i in range(4):
            m.box(7.8, -14+i*2.7, 88.05, 11.8, .2, .3, "777872", bottom=False)

    # Two-story street link, court terrace and the arch high above it.
    m.prism([(-18.7, LINK), (2, LINK), (2, TOWER), (-18.7, TOWER)],
            -.6, 10.5, LIME, cap=ROOF)
    w = m.wall((-18.7, TOWER), (-18.7, LINK))
    bays(m, w, 2, .6, 1, 6, 1.6, 4)
    bays(m, w, 2, 6.5, 1, 4, 1.5, 2.2)
    band(w, 10.1, .55, STONE, .32)
    parapet(m, w, 10.5, 1, STONE)
    pieces = 10 if m.detail else 6
    arc = [(w.length/2-w.length/2*cos(pi*i/pieces), 21+5.2*sin(pi*i/pieces))
           for i in range(pieces+1)]
    for (s, z), (t, y) in zip(arc, arc[1:]):
        for sign, out in ((1, 0), (-1, -1.6)):
            q = [w.pt(s, z, out), w.pt(t, y, out), w.pt(t, 28, out), w.pt(s, 28, out)]
            m.quad(*q[::sign], LIME)
        m.quad(w.pt(s, z, -1.6), w.pt(t, y, -1.6), w.pt(t, y), w.pt(s, z), STONE)
    w.box(w.length/2, 28, w.length, 2, .8, STONE, -.7)


def annex_front(m, w, n, hidden=0):
    step = w.length/n
    bays(m, w, n, .6, 1, 6, 1.45, 4, hidden=hidden)
    bays(m, w, n, 6.5, 1, 4, 1.35, 2.2, hidden=hidden)
    bays(m, w, n, 11, 5, 3.95, 1.25, 2.35, hidden=hidden)
    bays(m, w, n, 31, 16, 3.7, 1.18, 2.05, sill="bba27a", hidden=hidden)
    if m.detail or not hidden:
        band(w, 10.1, .55, STONE, .32)
        band(w, 25.9, .5, STONE, .35)
        band(w, 30.5, .75, TERRA, .7)
        for s in (.9, w.length-.9):
            w.panel(s, 31.2, 1.7, 58.8, "b8ab97", .06)
            if m.detail:
                for j in range(29):
                    w.panel(s, 32+j*2, 1.7, .13, "968a78", .09)
    crown(m, w, [(i*step, (i+1)*step) for i in range(n)])
    if m.detail:
        for i in range(1, n):
            w.box(i*step, 11, .9, .3, 14.8, LIME, .08)
            for z, h in ((31.4, 2.3), (87, 2.7)):
                w.box(i*step, z, .8, .28, h, TERRA, .1)


def crown(m, w, spans):
    """Floors 23 to 31, with long recessed arcades between broad piers."""
    band(w, 90, .55, TERRA, .55)
    band(w, 94, .65, TERRA, .75)
    band(w, 119.1, .6, STONE, .4)
    band(w, 124.4, .75, STONE, 1.0)
    for a, b in spans:
        s = (a+b)/2
        bays(m, w, 1, 90.3, 1, 3.7, 1.15, 2, a, b)
        w.arch(s, 95, 3.4, 23.4, RECESS, .05, 8 if m.detail else 4)
        bays(m, w, 1, 95, 6, 3.4, 1.1, 2.1, a, b, sill="b9a98c")
        bays(m, w, 1, 115.4, 1, 3, .8, 1.35, a, b, sill=None)
        bays(m, w, 1, 120, 1, 4, 1.0, 2.3, a, b)
        if m.detail:
            w.box(s, 94.7, 3.1, .9, .35, STONE, .35)
            for q in (a+.4, b-.4):
                w.box(q, 95.2, .4, .3, 20.8, CROWN, .1)
                w.box(q, 116.2, .75, .5, 2.8, TERRA, .2)
                w.box(q, 119.8, .7, .35, 4.5, TERRA, .12)


def annex(m):
    for z, top, tint in ((-.6, 26, LIME), (26, 31, CROWN), (31, 90.2, GOLD),
                         (90.2, 125, CROWN)):
        m.prism(ANNEX, z, top, tint, cap=ROOF if top == 125 else False)
    south, inner, step, east, north, west = m.walls(ANNEX)
    annex_front(m, west, 11)
    annex_front(m, east, 8, 78)
    annex_front(m, inner, 3)
    annex_front(m, north, 3, 78)
    annex_front(m, step, 2, 78)
    side = m.wall((14.8, LINK), (14.8, TOWER))
    for args in ((.6, 1, 6, 1.35, 4), (11, 5, 3.95, 1.2, 2.3), (31, 15, 3.7, 1.18, 2.05)):
        bays(m, side, 2, *args)
    band(side, 30.5, .75, TERRA, .7)
    low = m.wall((-18.7, TOWER), (-3.1, TOWER))
    bays(m, low, 3, 11, 21, 3.7, 1.1, 1.95, pair=False, hidden=60)
    south.panel(.9, 31.2, 1.7, 58.8, "b8ab97", .06)

    # South crown: arched ends, two narrow bays and the great central arch.
    width = south.length
    crown(m, south, [(0, 5.8), (width-5.8, width)])
    mid = width/2
    for s in (7.5, width-7.5):
        bays(m, south, 1, 90.3, 8, 3.65, .65, 2, s-1.5, s+1.5, pair=False)
    crest(m, south, [(mid-8.8, 126.6), (mid-7.6, 128.2), (mid-6.4, 131),
                     (mid-4.4, 132.9), (mid-2.2, 134), (mid, 134.4),
                     (mid+2.2, 134), (mid+4.4, 132.9), (mid+6.4, 131),
                     (mid+7.6, 128.2), (mid+8.8, 126.6)], 119.6, 2.6, CROWN)
    n = 16 if m.detail else 7
    south.arch(mid, 95, 12.4, 36, STONE, 1.10, n)
    south.arch(mid, 95, 10.8, 34.7, RECESS, 1.18, n)
    for j in range(9):
        z = 95.6+j*3.5
        for i in range(4):
            s = mid+(i-1.5)*2.25
            if j == 8 and i in (0, 3):
                continue
            south.panel(s, z, 1.35, 2.1, room_window(PANE, *south.pt(s, z)), 1.26)
            if m.detail:
                south.panel(s, z-.3, 1.6, .22, STONE, 1.3)
    # Return faces join the shallow central bay to the main tower.
    for s, flip in ((mid-6.2, 1), (mid+6.2, -1)):
        q = [south.pt(s, 95), south.pt(s, 95, 1.1), south.pt(s, 125, 1.1), south.pt(s, 125)]
        m.quad(*q[::flip], CROWN)
    south.box(mid, 94.2, 12.4, 1.4, .8, STONE, .6)
    for sign in (-1, 1):
        south.box(mid+sign*8.3, 125.2, 1.8, 1.8, 3.4, TERRA, -.6)
        south.box(mid+sign*7.6, 119.8, 2.0, 1.1, 5.2, TERRA, .4)
    if m.detail:
        for i in range(-6, 7):
            s = mid+i*.68
            south.box(s, 132.1-abs(i)*.13, .24, .22, 1.0, STONE, .36)

    for w in (inner, step, east, west):
        parapet(m, w, 125, 1.8, CROWN)
    for a, b in ((0, mid-8.8), (mid+8.8, width)):
        south.box((a+b)/2, 125, b-a, .5, 1.8, CROWN, -.25)
    crest(m, north, [(0, 126.8), (3, 127.4), (7.5, 129.4), (13.5, 129.4),
                     (18, 127.4), (north.length, 126.8)], 125, .9, CROWN)
    if m.detail:
        for i in range(9):
            north.box(6.5+i, 125.6, .3, .2, 3.2, STONE, .35)

    # West Street portico with an empty entablature and paired columns.
    s = 9.5*west.length/11
    west.panel(s, .1, 3.5, 6.4, warm("a88054"), .16)
    west.box(s, 6.7, 6.4, 1.9, 1.3, LIME, .8)
    west.box(s, 8, 5.2, 1.5, .8, STONE, .7)
    for q in (-2.7, -2.0, 2.0, 2.7):
        m.column(*west.xy(s+q, 1.25), -.4, .28, 7.1, STONE, 8 if m.detail else 4)
    m.light(*west.xy(s, 2.4), 3, 6, "ffbf82")

    # Penthouses, tank and services seen in recent overhead images.
    for x, y, w, d, h in ((-3.3, 32.3, 5.2, 20.5, 3.4), (-14.2, 28.5, 5, 11.5, 3.3),
                          (-14.2, 12.8, 5, 10, 3.3), (-3.3, 16.8, 5.2, 6, 3.3)):
        m.box(x, y, 125.05, w, d, h, metal("757b7d"), top=TAR, bottom=False)
        for sign in (-1, 1):
            wall = (m.wall((x-w/2, y+d/2), (x-w/2, y-d/2)) if sign < 0 else
                    m.wall((x+w/2, y-d/2), (x+w/2, y+d/2)))
            count = max(2, round(d/3.3))
            bays(m, wall, count, 125, 1, 3, 1.05, 2, pair=False, sill=None,
                 hidden=130)
    m.box(-9, 50.3, 125.05, 12, 5, 2.4, metal("848e92"), bottom=False)
    m.box(6.7, 5.5, 125.05, 12, 7.2, 3.2, metal("64696b"), top=TAR, bottom=False)
    m.box(-1.6, 8.3, 125.05, 3.4, 4, 4.8, metal("7c8583"), bottom=False)
    x, y = -9.5, 4.5
    for a in range(4):
        m.box(x+1.6*cos(pi/4+a*pi/2), y+1.6*sin(pi/4+a*pi/2), 125.05,
              .3, .3, 2.2, DARK, top=False, bottom=False)
    n = 16 if m.detail else 7
    m.column(x, y, 127.2, 2.55, 4.4, "bd9b70", n, cap=False)
    m.column(x, y, 131.6, 2.75, 1.4, "a88a66", n, .12)
    if m.detail:
        for z in (128, 129, 130, 131):
            m.edge([(x+2.6*cos(i*pi/6), y+2.6*sin(i*pi/6)) for i in range(12)],
                   z, .06, "806a50", 3)
        m.column(-4.2, 1.7, 125.1, .85, 2.2, metal("b9bcba"), 10)
        for i in range(4):
            m.box(4+i*2.3, 5.5, 128.25, 1.5, 3.4, .7, metal("8f9695"), bottom=False)


def build(m):
    original(m)
    connector(m)
    annex(m)
