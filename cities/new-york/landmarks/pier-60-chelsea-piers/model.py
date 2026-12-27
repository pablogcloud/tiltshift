"""Pier 60 at Chelsea Piers: the pier shed only, without the shared headhouse.

+X runs landward along the shed, +Y is upriver. Z=0 is the existing pier deck.
"""
from math import hypot
from art import glass, metal, room_window, rectangle

W, E = -78.3, 98.0          # river gable, landward end at the headhouse line
S, N = -19.3, 17.7          # long walls
TIP = -97.5                 # river front of the two-storey terrace
RIDGE, MS, MN = -1.5, -7.2, 4.1   # monitor ridge and walls
BAY = 6.08
BAYS = 29
TERRACE = 7.75

PLACE = dict(name="Pier 60, Chelsea Piers", at=[-74.01036523763347, 40.74667508016077],
             angle=-7.9043, group="attraction", view=[-22, -2, 6, 17.75, 57, 52],
             anchor=[0, RIDGE, 22], detail=170,
             buildingCut=[[-2, 0, 200, 42]])

BLUE, DEEP, PALE = "3a6fb5", "2d568f", "e4e8ea"
ROOF, ROOF2 = "4a5058", "555b63"
STEEL = metal("66798c")
RED, RUST = "dd5539", "7c3b34"
PANE = "5f8790"
SECTION = [(S, 14.7), (MS, 17.7), (MS, 20.2), (RIDGE, 21.3), (MN, 20.2), (MN, 17.8), (N, 14.5)]


def top(y):
    """Lower roof height at a distance across the shed."""
    return 14.7+(y-S)/(MS-S)*3 if y < RIDGE else 14.5+(N-y)/(N-MN)*3.3


def gable(m, x, face, tint):
    """Close the section with a river (-1) or landward (+1) facing wall."""
    def quad(y0, a, b, y1, c, d):
        p = [(x, y0, a), (x, y1, c), (x, y1, d), (x, y0, b)]
        m.quad(*(p if face > 0 else p[::-1]), tint)
    quad(S, 0, 14.7, MS, 0, 17.7)
    quad(MS, 0, 20.2, RIDGE, 0, 21.3)
    quad(RIDGE, 0, 21.3, MN, 0, 20.2)
    quad(MN, 0, 17.8, N, 0, 14.5)


def shed(m):
    for i, ((a, p), (b, q)) in enumerate(zip(SECTION, SECTION[1:])):
        tint = PALE if a == b else ROOF2 if i in (0, 3) else ROOF
        m.quad((W, a, p), (E, a, p), (E, b, q), (W, b, q), tint)
    m.quad((W, S, 0), (E, S, 0), (E, S, 14.7), (W, S, 14.7), BLUE)
    m.quad((E, N, 0), (W, N, 0), (W, N, 14.5), (E, N, 14.5), BLUE)
    gable(m, W, -1, BLUE)
    gable(m, E, 1, PALE)
    # The surveyed headhouse roof is a little higher. Close its cut end.
    for p, q, z in ((-19.1, -5.5, 18.1), (-5.5, 4.5, 22.4), (4.5, 17.2, 18.1)):
        m.quad((E-.05, q, 14), (E-.05, p, 14), (E-.05, p, z), (E-.05, q, z), "d8d4ce")


def long_wall(m, wall, south):
    """Bay 0 is at the river. The last four upper bays are blank panels."""
    def at(i):
        s = (i+.5)*BAY
        return s if south else wall.length-s
    glazed = 25
    mid = (at(0)+at(glazed-1))/2
    wall.panel(mid, 7.15, glazed*BAY, 1.15, PALE)
    dark = glass(PANE)
    if not m.detail:
        wall.panel(mid, 8.4, glazed*BAY-.8, 3.4, dark)
    for i in range(BAYS):
        s = at(i)
        if i < glazed:
            tint = room_window(PANE, *wall.pt(s, 8.4))
            if m.detail:
                for k in (-1, 0, 1):
                    wall.panel(s+k*1.72, 9.45, 1.6, 2.3, tint, .05)
                    wall.panel(s+k*1.72, 8.4, 1.6, .9, tint, .05)
            elif tint != dark:
                wall.panel(s, 8.4, 5.2, 3.4, tint, .07)
        # Ground floor: glazed event rooms toward the river, doors landward.
        event = i < (15 if south else 11) and i != 9
        if event:
            tint = room_window(PANE, *wall.pt(s, .7))
            wall.panel(s, .7, 5.3, 4.7, tint, .05)
            if m.detail:
                wall.panel(s, .1, 5.3, .6, PALE, .06)
                for z in (2.2, 3.8):
                    wall.panel(s, z, 5.3, .1, PALE, .09)
                for k in (-1.3, 0, 1.3):
                    wall.panel(s+k, .7, .1, 4.7, PALE, .1)
        elif i % 5 != 4:
            wall.panel(s, .1, 5.1, 4.9, PALE, .05)
            if m.detail:
                wall.panel(s, 3.6, 5.1, .12, "aeb8bf", .08)
                wall.panel(s-1.2, .1, 1.1, 2.2, DEEP, .08)
        else:
            wall.panel(s, .1, 5.1, 4.9, DEEP, .05)
        if m.detail:
            for k in (-1.5, 1.5):
                wall.panel(s+k, 5.75, .8, .4, PALE, .06)
    if m.detail:
        for i in range(BAYS+1):
            s = min(max(i*BAY, .25), wall.length-.25)
            wall.box(s, 0, .42, .4, 14.2, BLUE, .2)
        wall.box(wall.length/2, 13.9, wall.length, .3, .35, DEEP, .15)
        wall.box(wall.length/2, 6.6, wall.length, .2, .25, DEEP, .1)


def monitor(m):
    for y, a, b in ((MS, W, E), (MN, E, W)):
        wall = m.wall((a, y), (b, y))
        wall.panel(wall.length/2, 18.35, wall.length-1, 1.25, glass("6f929a"), .05)
        if m.detail:
            for i in range(BAYS*2+1):
                s = .5+(wall.length-1)*i/(BAYS*2)
                wall.panel(s, 18.35, .2, 1.25, PALE, .09)
            wall.box(wall.length/2, 20.02, wall.length, .3, .16, DEEP, .15)
    if m.detail:
        # Small roof boxes at the foot of the upriver clerestory.
        for i in range(1, 28):
            m.box(W+i*BAY, MN+.7, 17.5, 1.5, .8, .55, "a5abb0", bottom=False)


def truss(m, y, inward):
    """The old cargo-mast frame above each long wall."""
    first, last, z = -65.7, 93.0, 20.6
    base = top(y)-.15
    foot = y+inward*5
    n = 26
    xs = [first+(last-first)*i/n for i in range(n+1)]
    m.beam((first, y, z), (last, y, z), .2, STEEL, 4 if m.detail else 3)
    if m.detail:
        m.beam((first, y, z-1.5), (last, y, z-1.5), .11, STEEL, 3)
    for i, x in enumerate(xs):
        m.beam((x, y, base), (x, y, z), .17, STEEL, 4 if m.detail else 3)
        if m.detail:
            back = (x, foot, top(foot))
            m.beam(back, (x, y, z), .09, STEEL, 3)
            for j in (i-1, i+1):
                if 0 <= j <= n:
                    m.wire(back, (xs[j], y, z), .045, STEEL)
            if i < n:
                m.wire((x, y, z-1.5 if i % 2 else z), (xs[i+1], y, z if i % 2 else z-1.5), .05, STEEL)


def stair(m, x, y, out):
    """Covered fire stair, high at the river end and down toward land."""
    c = y+out*1.65
    a, b = c-1.3, c+1.3
    x1, x2 = x+3.2, x+18.2
    m.box((x+x1)/2, c, 9.7, 3.4, 2.8, .4, RED)
    m.box((x+x1)/2, c, 6.9, 3.2, 2.6, .25, RUST)

    def slope(z1, z2, h, tint, p, q):
        m.quad((x1, p, z1+h), (x2, p, z2+h), (x2, q, z2+h), (x1, q, z1+h), tint)
        m.quad((x1, q, z1), (x2, q, z2), (x2, p, z2), (x1, p, z1), tint)
        m.quad((x1, p, z1), (x2, p, z2), (x2, p, z2+h), (x1, p, z1+h), tint)
        m.quad((x2, q, z2), (x1, q, z1), (x1, q, z1+h), (x2, q, z2+h), tint)
        m.quad((x2, p, z2), (x2, q, z2), (x2, q, z2+h), (x2, p, z2+h), tint)
    slope(9.6, 2.7, .45, RED, a-.1, b+.1)
    slope(6.8, .1, .3, RUST, a, b)
    if m.detail:
        for px, z in ((x+.15, 9.7), (x1, 9.6), (x+8.2, 7.3), (x+13.2, 5.0), (x2-.2, 2.7)):
            for py in (a+.08, b-.08):
                m.beam((px, py, 0), (px, py, z), .09, RED, 4)
        edge = b if out > 0 else a
        m.rail([(x, edge, 8.1), (x1, edge, 8.1), (x2, edge, 1.2)], .05, RED, 3)


def plant(m):
    """Rooftop units. The city map keeps its surveyed fan tops at 17.8 m, so
    most bodies stop there and carry them. The rest are placed from lidar."""
    def unit(x, y, w, d, z, tint="d9d7ca"):
        low = min(top(y-d/2), top(y+d/2))-.05
        m.box(x, y, low, w, d, z-low, tint, bottom=False)
    for x, y, w in ((7.55, -10.7, 11.2), (7.5, 9.1, 11.2), (31.6, 9.5, 10.6)):
        unit(x, y, w, 4, 17.84)
    unit(92.6, 9.2, 10.6, 4.1, 17.84)
    unit(95.6, -10.7, 4.6, 4, 17.84)
    unit(-70.5, -11.5, 6.4, 3.2, top(-11.5)+2.1, "b4bcc0")
    unit(-9, 9.2, 5.8, 9.4, 17.82, "858b8f")
    unit(-22.4, 7.1, 1.9, 2.8, 17.84, "a9afb2")
    unit(-20.1, 15.2, 6.4, 2.8, 17.84, "8b9296")
    unit(-38.3, -17.4, 3.6, 1.7, 17.84, "8b9296")
    if m.detail:
        unit(-20.7, -10.8, 1.6, 2.6, 17.84, "c9cbc6")
        unit(-9.8, -12.8, 1.3, 1.9, 17.84, "c9cbc6")
        for i in range(6):
            unit(-61.5+i*2.3, -16.7, 1.7, 1.9, top(-16.7)+1.5, "8b9296")
        for x in (-64, -61.7):
            unit(x, 14.7, 1.9, 2.1, top(14.7)+1.4, "9aa1a4")


def terrace(m):
    """Low glazed river room with a roof terrace behind it."""
    a, b, back = S+.1, N-.4, -92.6
    m.quad((TIP, b, 0), (TIP, a, 0), (TIP, a, 5.9), (TIP, b, 5.9), BLUE)
    m.quad((TIP, a, 5.9), (back, a, 6.65), (back, b, 6.65), (TIP, b, 5.9), ROOF)
    for y, p, q in ((a, TIP, back), (b, back, TIP)):
        m.quad((p, y, 0), (q, y, 0), (q, y, 6.65 if q == back else 5.9),
               (p, y, 6.65 if p == back else 5.9), BLUE)
        r, t = (back, W) if y == a else (W, back)
        m.quad((r, y, 0), (t, y, 0), (t, y, TERRACE), (r, y, TERRACE), BLUE)
    m.quad((back, b, 6.65), (back, a, 6.65), (back, a, TERRACE), (back, b, TERRACE), PALE)
    m.quad((back, a, TERRACE), (W, a, TERRACE), (W, b, TERRACE), (back, b, TERRACE), "a99c91")
    m.box(-88, -13.7, TERRACE, 7.6, 10, .07, "4f7a4d", bottom=False)

    front = m.wall((TIP, b), (TIP, a))
    front.panel(front.length/2, 5.05, front.length, .7, PALE)
    sides = [(front, 7), (m.wall((TIP, a), (W, a)), 3), (m.wall((W, b), (TIP, b)), 3)]
    for wall, n in sides:
        step = wall.length/n
        for i in range(n):
            s = (i+.5)*step
            tint = room_window(PANE, *wall.pt(s, .7))
            wall.panel(s, .7, step-.55, 4.25, tint, .05)
            if m.detail:
                wall.panel(s, .05, step-.55, .65, PALE, .05)
                for z in (1.5, 2.35, 3.2, 4.05):
                    wall.panel(s, z, step-.55, .09, PALE, .08)
                for k in range(1, 5):
                    wall.panel(s-(step-.55)/2+(step-.55)*k/5, .7, .09, 4.25, PALE, .1)

    # Stair house, trellis and two glazed canopies against the gable.
    m.box(-88, 14.8, TERRACE, 5.8, 5, 3, BLUE, top=ROOF, bottom=False)
    for x, y, w, d, h in ((-88, 8.4, 5.4, 7.2, 2.7), (-79.9, 1.3, 3, 8.6, 3.1), (-79.9, -11.5, 3, 8.6, 3.1)):
        m.box(x, y, TERRACE+h-.18, w, d, .18, "b3bbbd")
        if m.detail:
            for px, py in rectangle(x, y, w-.2, d-.2):
                m.box(px, py, TERRACE, .16, .16, h-.18, PALE, bottom=False, top=False)
            for k in (-.25, .25):
                m.box(x, y+k*d, TERRACE+h, w, .12, .1, PALE, bottom=False)

    # Terrace windows across the river gable, then the high window group.
    face = m.wall((W, N), (W, S))
    n = 8
    step = (face.length-1.2)/n
    for i in range(n):
        s = .6+(i+.5)*step
        tint = room_window(PANE, *face.pt(s, 8.3))
        face.panel(s, 8.3, step-.5, 3.5, tint, .05)
        if m.detail:
            face.panel(s, 9.25, step-.5, .1, PALE, .08)
            for k in (-.25, 0, .25):
                face.panel(s+k*(step-.5), 8.3, .1, 3.5, PALE, .1)
    centre = N-RIDGE
    if m.detail:
        face.panel(centre, 14.05, 4.7, 4.7, PALE, .05)
    for k in (-1.12, 1.12):
        for z in (14.3, 16.5):
            face.panel(centre+k, z, 2, 2, glass("4d6d77"), .1)
    for (p, h), (q, k) in zip(SECTION, SECTION[1:]):
        m.beam((W-.05, p, h), (W-.05, q, k), .2, DEEP, 4 if m.detail else 3)

    if m.detail:
        for z in (.55, 1.05):
            m.rail([(W-3.2, a+.1, TERRACE+z), (back+.1, a+.1, TERRACE+z),
                    (back+.1, b-.1, TERRACE+z)], .04, PALE, 3)
        for i in range(19):
            m.box(back+.1, a+.1+(b-a-.2)*i/18, TERRACE, .07, .07, 1.05, PALE, top=False, bottom=False)
        for x, y in ((-90.6, 1), (-88.5, 1), (-86.5, 1), (-90.8, -1.5), (-88.7, -1.5), (-86.6, -1.7), (-89, 3.2), (-87, 3.2)):
            m.box(x, y, TERRACE+.72, 1.1, 1.1, .08, "f0eee8")
            m.box(x, y, TERRACE, .14, .14, .72, "8a8d8e", top=False, bottom=False)
        for x, y in ((-90.7, -15.5), (-86, -11)):
            m.box(x, y, TERRACE+.07, 1.8, .8, .5, "f0eee8", bottom=False)


def deck(m):
    """Only fittings on the pier. The surveyed deck itself stays in place."""
    with m.drape():
        for y, w in ((-21.6, 4.2), (19.8, 3.6)):
            m.quad(*[(*p, .14) for p in rectangle(-1, y, 185, w)], "728d6d")
    edge = [(91.6, -23.75), (-98.4, -23.85), (-101.5, -20.6), (-101.8, 18.6), (-98.8, 21.75), (91.8, 21.9)]
    for a, b in zip(edge, edge[1:]):
        length = hypot(b[0]-a[0], b[1]-a[1])
        n = max(1, round(length/(12.2 if m.detail else 24.4)))
        for i in range(n):
            x, y = (a[j]+(b[j]-a[j])*(i+.5)/n for j in (0, 1))
            # Fender piles stand just outside the deck edge.
            dx, dy = (b[1]-a[1])/length, -(b[0]-a[0])/length
            m.column(x+dx*.75, y+dy*.75, -2.4, .32, 3.5, "5b4038", 6 if m.detail else 4)
        if m.detail:
            for z in (.55, 1.1):
                m.beam((*a, z), (*b, z), .04, PALE, 3)
            n = max(1, round(length/4))
            for i in range(n):
                x, y = (a[j]+(b[j]-a[j])*i/n for j in (0, 1))
                m.box(x, y, 0, .08, .08, 1.1, PALE, top=False, bottom=False)
    if m.detail:
        for x in (-50, -39, -28, 13, 58):
            m.box(x, S-.95, 3, 4.2, 1.8, .22, RED)
        for x in range(-70, 95, 24):
            for y in (S-.45, N+.45):
                m.light(x, y, 5.6, 6, "ffcf9a", True)


def build(m):
    shed(m)
    long_wall(m, m.wall((W, S), (E, S)), True)
    long_wall(m, m.wall((E, N), (W, N)), False)
    monitor(m)
    truss(m, S+.55, 1)
    truss(m, N-.55, -1)
    for x in (-77, -16, 32, 68):
        stair(m, x, S, -1)
        stair(m, x, N, 1)
    plant(m)
    terrace(m)
    deck(m)
