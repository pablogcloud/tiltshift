"""Trinity Commons. Copper-coloured piers and blue glass behind the churchyard."""
from art import circle, clear_glass, glass, metal, room_window, window

# Local x runs away from Greenwich Street, y runs north along Trinity Place.
PLACE = dict(name="Trinity Commons", at=[-74.0129812, 40.7084167], angle=-26.63,
             group="tower", detail=85, view=[0, 0, 70, 17.95, 50, -78],
             anchor=[-3, -2, 131.98], replace=[[-2, 0, 9, 9]])

# NYC footprint, turned to the north lot line.
SE, NE, NW, SW = (21.10, -15.95), (21.45, 24.72), (-26.16, 13.21), (-20.46, -20.68)
EAR, EAR_N, STEP = (6.06, 13.22), (6.04, 23.82), (21.33, 10.5)
BASE, HALL, TERRACE, MID, PODIUM = 6., 14.4, 18.9, 27.9, 32.4
FLOOR, LEVELS, SHOULDER = 4.15, 20, 11
CROWN, TOP = PODIUM+FLOOR*LEVELS, 131.98

COPPER, BRONZE, DARK = metal("a06a4a"), metal("7c4f39"), metal("4b352d")
PODIUM_GLASS, BLUE, SPANDREL = glass("46545e"), glass("88aac2"), glass("5a7a91")
WINDOW = "4a6577"
DECK, ROOF, PALE, STEEL = "ab8b6d", "777d80", "d9d2c3", metal("a9b2b5")
GREEN = "66814d"


def bar(w, s, z, width, depth, h, tint, out=0):
    w.model.box(*w.xy(s, out), z, width, depth, h, tint, w.angle, bottom=False)


def podium(m, a, b, levels, n, hall=0):
    """A tartan grid. `hall` bays at the start join into tall paired openings."""
    w = m.wall(a, b)
    bay = w.length/n
    for z, top in zip(levels, levels[1:]):
        for i in range(n):
            if i < hall and z < HALL:
                continue
            s = (i+.5)*bay
            pane = room_window("596a73", *w.pt(s, z))
            if pane.kind == 67:
                w.panel(s, z+.3, bay-.45, top-z-.6, pane, .05)
            if m.detail:
                w.panel(s-bay*.2, z+.2, .13, top-z-.3, BRONZE, .12)
                w.panel(s, z+1.05, bay-.4, .09, DARK, .1)
    for k in range(hall//2):
        s = (2*k+1)*bay
        for z, top, lit in ((.7, BASE-.6, k != 0), (BASE+.5, HALL-.5, k in (1, 2))):
            w.panel(s, z, 2*bay-.9, top-z, (window if lit else glass)("75695f"), .05)
            if m.detail:
                w.panel(s, z, .15, top-z, DARK, .12)
                w.panel(s, top-1.2, 2*bay-.9, .1, DARK, .1)
    if hall and m.detail:
        w.panel(3*bay, .1, 2.7, 3, DARK, .14)
        for x in (-.66, .66):
            w.panel(3*bay+x, .25, 1.12, 2.65, glass("7d8b8e"), .18)
    for z in levels[1:]:
        bar(w, w.length/2, z-.32, w.length, .42, .42, BRONZE, .1)
    if hall:
        # The blank frieze between street and hall.
        bar(w, hall*bay/2, BASE-.55, hall*bay, .5, 1.05, BRONZE, .14)
    for i in range(n+1):
        s = min(max(i*bay, .2), w.length-.2)
        low = i < hall and i % 2
        z = HALL-.3 if low else levels[0]
        top = levels[-1]+1.15
        if m.detail:
            for x in (-.17, .17):
                bar(w, s+x, z, .2, .62, top-z, COPPER, .2)
        else:
            bar(w, s, z, .5, .5, top-z, COPPER, .2)
    # Glass guard above the roof edge.
    if m.detail:
        bar(w, w.length/2, levels[-1]+.1, w.length, .08, .95, glass("9fb4bb"), -.05)


def shaft(m, a, b, first, last, n, solid=False, start=0, end=None, top=None):
    """Tower bays from floor `first` to `last`, with fins between them."""
    w = m.wall(a, b)
    end = w.length if end is None else end
    bay = (end-start)/n
    z0, z1 = PODIUM+first*FLOOR, PODIUM+last*FLOOR
    mid, width = (start+end)/2, end-start
    if solid:
        w.panel(mid, z0, width, z1-z0, metal("925f47"), .04)
    for f in range(first, last):
        z = PODIUM+f*FLOOR
        if not solid:
            w.panel(w.length/2, z, w.length, .95, SPANDREL, .05)
        for i in range(n):
            s = start+(i+.5)*bay
            pane = room_window(WINDOW, *w.pt(s, z))
            if solid:
                w.panel(s, z+1.05, bay*.68, 2.7, pane, .08)
            elif pane.kind == 67:
                w.panel(s, z+1.05, bay-.3, 2.8, pane, .07)
            elif m.detail and (i*5+f*3) % 7 == 0:
                # Fritted panes break up the reflective glass.
                w.panel(s, z+1.05, bay-.3, 2.8, glass("a3bfcf"), .07)
    step = 1 if m.detail else 2
    for i in range(0, n+1, step):
        s = min(max(start+i*bay, .12), w.length-.12)
        bar(w, s, z0, .2 if m.detail else .3, .5, (top or z1)-z0, COPPER, .2)


def crown(m, a, b, n):
    w = m.wall(a, b)
    w.panel(w.length/2, CROWN, w.length, 14.9, BRONZE, .04)
    w.panel(w.length/2, CROWN, w.length, .7, DARK, .07)
    if not m.detail:
        n = max(2, n//2)
    for i in range(n):
        bar(w, (i+.5)*w.length/n, CROWN+.4, .24 if m.detail else .42, .62, TOP-CROWN-.4,
            COPPER, .26)


def rooftop(m):
    z = CROWN+7
    m.box(-11.6, -8.3, z, 12.2, 6.2, 7.2, PALE, bottom=False)
    m.box(3.2, -8.1, z, 12, 3.5, 4.3, "b9b3a5", bottom=False)
    m.box(-11, 3.2, z, 13.6, 7.4, 1.2, PALE, bottom=False)
    for x in (-14.4, -8.4):
        m.column(x, 3.2, z+1.2, 2.5, 5.2, "a77b59", 20 if m.detail else 10, cap=False)
        m.column(x, 3.2, z+6.4, 2.65, 1.1, "c0906a", 20 if m.detail else 10, .1, cap=False)
    m.box(5.8, 1.6, z, 6.8, 9.2, 6.4, STEEL, bottom=False)
    for y in (-.7, 3.9):
        m.column(5.8, y, z+6.4, 1.95, .75, "929b9e", 20 if m.detail else 10, cap="3d484e")
        if m.detail:
            for a in (.5, 2.07):
                m.box(5.8, y, z+7.18, 3.5, .35, .08, STEEL, a, bottom=False)
    if m.detail:
        for x in (-6, -4.4, -2.8):
            m.box(x, -2.9, z, 1.3, 1.8, 2, PALE, bottom=False)
            m.column(x, -2.9, z+2, .5, .3, "4d565a", 10)
        for y in (-1.9, -1.4, -.9):
            m.beam((-13, y, z+.5), (-13, y+2.3, z+1), .13, STEEL, 4)
        # Braces hold the open screen above the plant deck.
        for x in (-16, -8, 0, 8):
            m.beam((x, 9.1, z+7), (x, 6.9, z+.1), .12, STEEL, 4)
        for x in (-12, -5, 9):
            m.box(x, -8.2, z+7.2 if x == -12 else z+4.3, 1.6, 1.2, .55, "8d9495", bottom=False)


def planting(m, points, z):
    for x, y in points:
        if m.detail:
            m.column(x, y, z, .62, .65, "6f655a", 8)
            m.ellipsoid(x, y, z+1.2, .8, .8, .75, GREEN, 6, 4)
        else:
            m.box(x, y, z, 1.3, 1.3, 1.5, GREEN, bottom=False)


def build(m):
    # Glass podium. The Greenwich pavement is lower than Trinity Place.
    south = [SW, SE, STEP, (14, 10.5), (14, 13.22), NW]
    m.prism(south, -3.5, PODIUM, PODIUM_GLASS, ROOF)
    m.prism([STEP, NE, (14, 24.35), (14, 10.5)], -3.5, TERRACE, PODIUM_GLASS, DECK)
    m.prism([(14, 13.22), (14, 24.35), EAR_N, EAR], -3.5, MID, PODIUM_GLASS, DECK)
    low = [0, BASE, HALL, TERRACE]
    high = low+[23.4, MID, PODIUM]
    podium(m, SE, STEP, high, 9, 8)
    podium(m, STEP, NE, [0, BASE, 10.2, HALL, TERRACE], 5)
    podium(m, STEP, (14, 10.5), high[3:], 2)
    podium(m, (14, 13.22), (14, 24.35), [TERRACE, 23.4, MID], 4)
    podium(m, NW, SW, [-3.3, 2, BASE, 10.2, HALL, TERRACE, 23.4, MID, PODIUM], 11)

    # The lower office floors reach farther north and west than those above.
    shoulder = PODIUM+SHOULDER*FLOOR
    lower = [(-20.4, -12.4), (-19.2, -12.4), (-19.2, 9.3), (9.6, 9.3), (9.6, 13), (-20.4, 13)]
    m.prism(lower, PODIUM, shoulder, BLUE, ROOF)
    shaft(m, lower[-1], lower[0], 0, SHOULDER, 13)
    shaft(m, lower[3], lower[4], 0, SHOULDER, 2)
    shaft(m, lower[4], lower[5], 0, SHOULDER, 15)

    upper = [(-19.2, -12.4), (1.5, -12.4), (1.5, -13.9), (12, -13.9), (12, -12.7),
             (13.2, -12.7), (13.2, 8.1), (12, 8.1), (12, 9.3), (-19.2, 9.3)]
    m.prism(upper, PODIUM, CROWN, BLUE, cap=False)
    walls = list(zip(upper, upper[1:]+upper[:1]))
    shaft(m, *walls[0], 0, LEVELS, 10)
    shaft(m, *walls[2], 0, LEVELS, 5)
    for i in (1, 3, 4, 6, 7):
        w = m.wall(*walls[i])
        if m.detail:
            for f in range(LEVELS):
                w.panel(w.length/2, PODIUM+f*FLOOR, w.length, .95, SPANDREL, .04)
    # A copper field on the church side, with clear glass at its south edge.
    shaft(m, *walls[5], 0, LEVELS, 9, True, 3.2)
    w = m.wall(*walls[5])
    for f in range(LEVELS):
        z = PODIUM+f*FLOOR
        w.panel(1.6, z, 3.1, .95, SPANDREL, .05)
    shaft(m, *walls[8], SHOULDER, LEVELS, 15)
    # The part of the north face east of the shoulder.
    shaft(m, (12, 9.3), (9.6, 9.3), 0, SHOULDER, 1)
    shaft(m, *walls[9], SHOULDER, LEVELS, 11)
    for i, (a, b) in enumerate(walls):
        crown(m, a, b, (22, 2, 11, 2, 2, 22, 2, 2, 33, 23)[i])

    # An open copper screen encloses the plant deck.
    inner = [(-18.7, -11.9), (2, -11.9), (2, -13.4), (11.5, -13.4), (11.5, -12.2),
             (12.7, -12.2), (12.7, 7.6), (11.5, 7.6), (11.5, 8.8), (-18.7, 8.8)]
    m.cap(inner, CROWN+7, "555d61")
    for (a, b), (c, d) in zip(walls, zip(inner, inner[1:]+inner[:1])):
        z = CROWN+14.9
        m.quad((*d, CROWN+7), (*c, CROWN+7), (*c, z), (*d, z), DARK)
        m.quad((*a, z), (*b, z), (*d, z), (*c, z), BRONZE)
    rooftop(m)

    # Planted terraces overlook the churchyard.
    m.box(18.9, -2.2, PODIUM, 2.1, 22, .35, "c1b8a5", bottom=False)
    planting(m, [(18.9, -11.5+3.1*i) for i in range(7)], PODIUM+.35)
    m.box(19.1, 17.6, TERRACE, 1.9, 11, .35, "c1b8a5", bottom=False)
    planting(m, [(19.1, 13.4+2.8*i) for i in range(4)], TERRACE+.35)
    m.box(7.4, 18.5, MID, 1.5, 8, .8, "7c7063", top=GREEN, bottom=False)
    if m.detail:
        for y in (15.4, 18.4, 21.4):
            m.column(11.3, y, MID+.72, .75, .07, "c8ad8d", 10)
            for x in (-1.1, 1.1):
                m.box(11.3+x, y, MID, .55, .8, .5, "71523e", bottom=False)
