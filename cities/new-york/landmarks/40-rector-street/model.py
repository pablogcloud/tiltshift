"""The former Barrett Building: brown brick over a rusticated arcade, with a stone loggia."""
from math import pi, cos, sin
from art import ashlar, brick, glass, metal, warm, room_window

PLACE = dict(name="40 Rector Street", at=[-74.0146785, 40.7086226], angle=-17,
             group="tower", detail=95, view=[-6, -4, 33, 18.6, 40, 72],
             anchor=[0, 0, 78], replace=[[0, 0, 6, 6]])

# Local axes follow West Street. Outlines and roof heights come from city surveys.
MAIN = [(-26.2, -21.6), (20.4, -25), (20.4, -4.7), (19.1, -4.7), (19.1, 24.7), (-26.2, 24.8)]
WING = [(20.4, -24.95), (28.5, -24.5), (28.5, -4.6), (20.4, -4.6)]
PENT = [(-22.8, -1.2), (-15, -1.2), (-15, -20.7), (18.4, -22.9), (18.4, -7.2), (17.5, -7.2),
        (17.5, 23.9), (1.5, 23.9), (1.5, 3.9), (-1.1, 3.9), (-1.1, 19.3), (-22.8, 19.3)]
DECK = [(1.8, -4.1), (6, -4.1), (6.1, -2.4), (13.1, -2.4), (13.2, 13.9), (3.3, 13.9),
        (3.3, .5), (1.8, .5)]

ROOF, BASE, CROWN = 61.2, 15.6, 57.5
FIFTH, PITCH = 16.05, 3.22
BROWN = brick("7a5b4c")
PIER = brick("846454")
TAN = brick("bda68a")
STONE = ashlar("cbc1b0")
TRIM = "d6ccbb"
JOINT = "aaa08f"
SPANDREL = metal("353b45")
FRAME = metal("4a5359")
COPPER = metal("5b8576")
STEEL = metal("99a3a6")
GRAVEL = "c9c4b8"
PALE = "dedace"


def sill(floor):
    return FIFTH+(floor-5)*PITCH


def pane(m, w, s, z, width, high, out=.1, ledge=TRIM):
    w.panel(s, z, width, high, room_window("71868f", *w.pt(s, z)), out)
    if m.detail:
        w.panel(s, z+high*.72, width, .09, FRAME, out+.05)
        if ledge:
            w.panel(s, z-.2, width+.3, .2, ledge, out+.03)


def grid(m, w, places, floors, width=1.35, high=1.95, ledge=TRIM):
    for f in floors:
        for s in places:
            pane(m, w, s, sill(f), width, high, ledge=ledge)


def skin(w, z, top, tint):
    w.panel(w.length/2, z, w.length, top-z, tint, 0)


def opening(m, w, s, width=3.65, z=.9, high=7.5):
    """Double-height shopfront with a louvre above eye level."""
    n = 12 if m.detail else 6
    if m.detail:
        w.arch(s, z, width+.75, high+.38, TRIM, .07, n)
    w.arch(s, z, width, high, FRAME, .12, n)
    w.panel(s, z+.2, width-.4, 2.65, warm("7c8580"), .18)
    w.arch(s, z+4.05, width-.4, high-4.25, glass("5b737e"), .18, n)
    if m.detail:
        for x in (-.72, .72):
            w.panel(s+x, z, .13, high-.65, FRAME, .24)
        w.panel(s, z+5.55, width-.4, .13, FRAME, .24)


def base(m, w, places):
    skin(w, 0, BASE, STONE)
    if m.detail:
        w.panel(w.length/2, 0, w.length, .85, ashlar("a89f92"), .045)
        for z in (1.85, 2.8, 3.75, 4.7, 5.65, 6.6, 7.55, 8.5):
            w.panel(w.length/2, z, w.length, .07, JOINT, .035)
    w.box(w.length/2, 11.35, w.length+.8, .8, .35, TRIM, .4)
    w.box(w.length/2, BASE-.55, w.length+.3, .35, .5, TRIM, .16)
    if m.detail:
        w.box(w.length/2, 12.32, w.length, .28, .16, TRIM, .55)
        n = round(w.length/.62)
        for i in range(n):
            w.panel((i+.5)*w.length/n, 11.7, .24, .62, TRIM, .55)
    else:
        w.panel(w.length/2, 11.7, w.length, .78, JOINT, .55)
    for s in places:
        pane(m, w, s, 9, 1.4, 2.05, ledge=None)
        pane(m, w, s, 12.62, 1.4, 2.1, ledge=None)


def street(m, w, west):
    """End bays frame fourteen narrow bays, paired over seven street arches."""
    length = w.length
    step = (length-12.8)/13
    middle = [6.4+step*i for i in range(14)]
    ends = [3.1, length-3.1]
    places = [ends[0], *middle, ends[1]]
    base(m, w, places)
    skin(w, BASE, CROWN, BROWN)
    if m.detail:
        for a, b in zip(places, places[1:]):
            for x in (-.29, .29):
                w.panel((a+b)/2+x, 13.05, .42, 1.15, BROWN, .05)

    for i in range(7):
        s = (middle[2*i]+middle[2*i+1])/2
        opening(m, w, s)
        if west and i == 3:
            w.box(s, 0, 3.75, .5, 5.2, STONE, .28)
            w.panel(s, .1, 1.9, 4, warm("817661"), .58)
            w.box(s, 4.65, 4.4, .9, .85, TRIM, .55)
            if m.detail:
                for x in (-1.45, 1.45):
                    m.column(*w.xy(s+x, .85), 0, .3, 4.65, TRIM, 10, upper=.25, cap=False)
                m.light(*w.pt(s, 3.5, 1.7), 5, "ffce93")
        if not west and i < 3:
            w.panel(s, 4.2, 3.65, .65, STEEL, .27)
            if i == 1:
                w.box(s, 3.95, 4.7, 1.5, .22, STEEL, .85)
                if m.detail:
                    m.light(*w.pt(s, 3.4, 1.7), 5, "ffce93")
    for s in ends:
        w.panel(s, 1.1, 1.45, 3.5, glass("5b737e"), .12)
        if m.detail:
            w.panel(s, 4.6, 2, .3, TRIM, .15)
        n, r = (12, .72) if m.detail else (6, .75)
        ring = [w.pt(s+r*cos(2*pi*k/n), 7+r*sin(2*pi*k/n), .12) for k in range(n)]
        for k in range(n):
            m.tri(w.pt(s, 7, .12), ring[k], ring[(k+1) % n], glass("566d77"))

    # Dark metal spandrels run continuously between the brick piers.
    for s in middle:
        w.panel(s, BASE, 1.42, sill(14)+2.05-BASE, SPANDREL, .055)
    if m.detail:
        for a, b in zip(middle, middle[1:]):
            w.box((a+b)/2, BASE, step-1.5, .22, sill(14)+2.05-BASE, PIER, .1)
    grid(m, w, middle, range(5, 15), ledge=None)
    grid(m, w, ends, range(5, 18))

    # Three upper storeys: corbelled windows below a two-storey stone loggia.
    left, right = middle[0]-step/2, middle[-1]+step/2
    shelf = sill(16)-.75
    for s in middle:
        w.panel(s, sill(15)-.25, 1.8, 2.5, TRIM, .055)
        pane(m, w, s, sill(15), 1.35, 1.95, ledge=None)
    w.panel((left+right)/2, shelf, right-left+.5, CROWN-shelf, STONE, .05)
    w.box((left+right)/2, shelf-.1, right-left+1, .75, .42, TRIM, .4)
    for s in middle:
        w.panel(s, sill(16)-.2, 1.72, 5.6, SPANDREL, .1)
        for f in (16, 17):
            pane(m, w, s, sill(f), 1.55, 2.15, .16, None)
    for i in range(15):
        s = left+i*step
        if m.detail:
            w.box(s, shelf+.3, .68, .32, 5.75, TRIM, .2)
            w.box(s, 56.85, .98, .48, .5, TRIM, .26)
            w.box(s, shelf-1.05, .45, .6, .95, TRIM, .3)
        else:
            w.panel(s, shelf+.3, .75, 6.2, TRIM, .2)

    for s in (.5, length-.5):
        w.panel(s, BASE, 1, CROWN-BASE, STONE, .06)
        if m.detail:
            side = 1 if s < 1 else -1
            for i in range(32):
                w.panel(s+side*.68, BASE+.2+i*1.3, .36, .65, TRIM, .06)

    # The projecting copper cornice is absent here in the 2026 photograph.
    w.panel(length/2, CROWN, length, ROOF-CROWN, STONE, .08)
    w.box(length/2, CROWN, length+.2, .35, .35, TRIM, .18)
    w.box(length/2, 59.85, length+.5, .6, .4, TRIM, .3)
    w.box(length/2, ROOF-.35, length+.3, .5, .35, JOINT, .1)


def north(m, w):
    skin(w, 0, ROOF, BROWN)
    cols = [w.length-s for s in (4.2, 6.7, 12.7, 15.2, 21.2, 23.7, 30, 32.5)]
    grid(m, w, cols, range(5, 18), 1.2, 1.85)
    w.panel(w.length-.5, 0, 1, CROWN, STONE, .06)
    for s, tint in ((9.1, STEEL), (10.5, "c8b45e")):
        w.box(w.length-s, 18, .55 if s < 10 else .25, .4, 41.8, tint, .28)
    w.box(w.length/2, 59.7, w.length, .55, .7, COPPER, .3)
    w.box(w.length/2, 60.4, w.length+1, 1.2, .8, COPPER, .55)
    if m.detail:
        for i in range(34):
            w.box((i+.5)*w.length/34, 60.02, .42, .5, .38, COPPER, .75)


def rear(m):
    """Plain Washington Street addition with stepped upper walls."""
    for x, z, top, floors in ((23.3, 0, 43.2, range(2, 13)), (22.1, 43.2, 50.1, (14,))):
        ring = [(19.1, -4.7), (x, -4.7), (x, 24.7), (19.1, 24.7)]
        m.prism(ring, z, top, TAN, cap=GRAVEL)
        w = m.wall((x, -4.7), (x, 24.7))
        cols = [(i+.5)*w.length/9 for i in range(9)]
        grid(m, w, cols, floors, 1.5, 1.85)
        w.box(w.length/2, top, w.length, .3, .55, TRIM, -.18)
        if not z:
            skin_top = 4.4
            w.panel(w.length/2, 0, w.length, skin_top, "aaa9a4", .04)
            w.panel(w.length/2, .15, 4.6, 3.4, warm("6f7d80"), .1)
            w.box(w.length/2, 3.65, 5.6, 1.5, .25, STEEL, .75)
            for i in (0, 1, 2, 6, 7, 8):
                w.panel(cols[i], .8, 2.35, 2.7, glass("5b737e"), .1)
    grid(m, m.wall((19.1, -4.7), (19.1, 24.7)), [3+3.9*i for i in range(7)], (16, 17), 1.4, 1.85)


def wing(m):
    m.cap(WING, 29.1, GRAVEL)
    walls = m.walls(WING)
    skin(walls[2], 0, 29.8, BROWN)
    for w, bays in ((walls[0], 3), (walls[1], 7)):
        cols = [(i+.5)*w.length/bays for i in range(bays)]
        base(m, w, cols)
        skin(w, BASE, 29.8, BROWN)
        grid(m, w, cols, (5, 6, 7))
        for s in cols:
            pane(m, w, s, sill(8)+.2, 1.35, 1.3)
        w.box(w.length/2, 28.65, w.length+.2, .5, .4, TRIM, .2)
        w.box(w.length/2, 29.45, w.length, .4, .35, TRIM, -.12)
        if bays == 7:
            for i in range(3):
                opening(m, w, (i+.5)*w.length/3)
        else:
            for f in (.28, .72):
                w.panel(w.length*f, .9, 2.8, 6.8, FRAME, .12)
                w.panel(w.length*f, 1.1, 2.4, 2.6, warm("7c8580"), .18)
                w.panel(w.length*f, 4.9, 2.4, 2.6, glass("5b737e"), .18)


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .5, metal("bcc5c7"), 14 if m.detail else 8, cap="4d585d")
    if m.detail:
        for k in range(6):
            a = k*pi/3
            c, s = cos(a), sin(a)
            m.quad((x-.13*s, y+.13*c, z+.53), (x+.13*s, y-.13*c, z+.53),
                   (x+.87*r*c+.2*s, y+.87*r*s-.2*c, z+.53),
                   (x+.87*r*c-.2*s, y+.87*r*s+.2*c, z+.53), "d5dadb")


def roof(m):
    m.cap(MAIN, ROOF, GRAVEL)
    m.prism(PENT, ROOF, 64.7, "c6bdac", cap="dfddd4")
    for k in (0, 1, 2, 10, 11):
        w = m.wall(PENT[k], PENT[(k+1) % 12])
        n = round(w.length/3.7)
        for i in range(n):
            x = (i+.5)*w.length/n
            w.panel(x, 62.1, 2.3, 1.95, room_window("71868f", *w.pt(x, 62)), .05)
            if m.detail:
                w.panel(x, 62.1, .1, 1.95, FRAME, .09)
    for x, y, w, d, top, tint in ((-10.25, -8.75, 9.7, 15.1, 66.8, "d5cbb9"),
                                 (-14.35, 1.4, 7.9, 5.2, 68.9, "ded3bf"),
                                 (-7.95, -.35, 5.1, 1.7, 66.2, "d5cbb9"),
                                 (.8, -.95, 2, 6.3, 67.7, "aa9f91")):
        m.box(x, y, 64.7, w, d, top-64.7, tint, top=PALE, bottom=False)
    m.prism(DECK, 64.7, 70.7, brick("a4978a"), cap="aaa394")
    m.box(8.25, 18.9, 64.7, 9.9, 9.7, 7.8, "cbc3b5", top="eceae3", bottom=False)
    # Twin-fan cooling unit replaced the earlier slatted enclosure by 2024.
    m.box(7.95, 6.6, 71.5, 5, 10, 4.5, metal("9eafb7"))
    for y in (4.1, 9.1):
        fan(m, 7.95, y, 76, 1.95)
    m.box(24.45, -19.6, 29.1, 3.6, 5.8, 2.6, metal("bfc4c1"), bottom=False)
    m.box(24.45, -12.2, 29.1, 3.2, 3.6, 3, metal("93aaa7"), bottom=False)
    fan(m, 24.45, -12.2, 32.1, 1.3)
    for y in (-21.4, -19.6, -17.8):
        fan(m, 24.45, y, 31.7, .75)
    # Schematic north lights and equipment, spaced evenly within the surveyed roof tiers.
    for x, y in ((-19.2, 11.6), (-12, 11.6), (-4.8, 11.6), (6.5, -19), (6.5, -11)):
        a, b = [(x-1.6, y-1.5), (x+1.6, y-1.5), (x+1.6, y+1.5), (x-1.6, y+1.5)], 64.72
        p = [(*q, b) for q in a]
        q = [(*a[2], b+1.4), (*a[3], b+1.4)]
        m.quad(p[0], p[1], q[0], q[1], PALE)
        m.quad(p[2], p[3], q[1], q[0], glass("4c5e66"))
        m.tri(p[1], p[2], q[0], PALE)
        m.tri(p[3], p[0], q[1], PALE)
    m.box(-15.6, 11.6, 64.7, 2, 5.6, 1.5, STEEL, bottom=False)
    m.box(-10.25, -8.75, 66.8, 1.6, 2, 1.1, "99725f", bottom=False)
    if not m.detail:
        return
    for x in (6, 9.9):
        for y in (2.4, 6.6, 10.8):
            m.box(x, y, 70.7, .25, .25, .8, STEEL, bottom=False)
    for y in (9.9, 11.6, 13.3):
        m.column(-15.6, y, 66.2, .65, .3, "616c70", 10)
    for x, y, h in ((.5, -11, 1.7), (.5, -13, 1.3), (.5, -9, 1.2)):
        m.box(x, y, 64.7, 1.3, 1.2, h, STEEL, bottom=False)
    for x in (5.6, 6.8):
        m.column(x, 21, 72.5, .32, .8, STEEL, 8)
    # Service frame over the southeast penthouse and terrace braces on two sides.
    for y in (-14.2, -12.2, -10.2, -8.2):
        m.beam((12.4, y, 66.4), (17.4, y, 66.4), .1, STEEL, 4)
    for x in (12.4, 17.4):
        m.beam((x, -14.2, 66.4), (x, -8.2, 66.4), .1, STEEL, 4)
        for y in (-14.2, -8.2):
            m.beam((x, y, 64.7), (x, y, 66.4), .1, STEEL, 4)
    for y in (3, 8, 13, 18):
        m.beam((-25.7, y, 61.9), (-22.8, y, 63.8), .09, STEEL, 4)
    for i in range(7):
        x = -13+5*i
        y = -21.6-(x+26.2)*.073
        m.beam((x, y+.4, 61.9), (x, y+2, 63.8), .09, PALE, 4)
    # Eastern terrace guard.
    path = [(17.25, -6.8, 65.75), (17.25, 23.6, 65.75), (13.5, 23.6, 65.75)]
    m.rail(path, .05, STEEL, 4)
    for i in range(11):
        m.beam((17.25, -6.8+i*3.04, 64.7), (17.25, -6.8+i*3.04, 65.75), .04, STEEL, 4)


def build(m):
    walls = m.walls(MAIN)
    street(m, walls[0], False)
    street(m, walls[5], True)
    north(m, walls[4])
    for w in walls[1:4]:
        skin(w, 0, ROOF, BROWN)
        w.box(w.length/2, ROOF-.35, w.length, .4, .35, JOINT, .05)
    grid(m, walls[1], [2.2+3.1*i for i in range(6)], range(10, 18), 1.3, 1.9)
    rear(m)
    wing(m)
    # The surviving copper turns the northwest corner for a short length.
    west = walls[5]
    west.box(1.1, 60.4, 2.2, 1.2, .8, COPPER, .55)
    roof(m)
