"""33 Maiden Lane, seven round brick turrets above a tall street arcade."""
from math import atan2, cos, hypot, pi, sin

from art import ashlar, brick, glass, lit, metal, room_window

PLACE = dict(name="33 Maiden Lane", at=[-74.0084863, 40.7091315], angle=0,
             group="tower", view=[-6, 2, 66, 18.15, 55, 140], detail=85,
             anchor=[-3, 1, 120], replace=[[0, 0, 8, 8]])

BUFF = brick("c6b59d")
RIB = brick("cebea6")
UMBER = brick("806658")
STONE = ashlar("d5cbb8")
ROOF = "aaa08f"
FRAME = metal("3a3835")
PANES = ("4d6476", "566f82", "42586a")

RADIUS = 3.15
SOFFIT, SILL, STOREY, FLOORS = 13.1, 14.1, 3.885, 24
TERRACE, SCREEN, DRUM, CROWN, HOUSE = 107.35, 111.2, 114.6, 115.8, 119.2

# Turret centres, clockwise from John Street, with the bearing each one faces.
TURRETS = [(22.77, 14.9), (5.1, 31.89), (-4.37, 18.71), (-14.19, 5.99),
           (-23.65, -7.24), (-15.11, -20.47), (-2.44, -29.88)]
CORNERS = (0, 1, 4)
# Facade segments between turrets. S is one window, P a mullioned pair.
BAYS = [((22.08, 18.01), (8.06, 31.11), "PSPPS"),
        ((2.71, 29.96), (-3.56, 21.77), "SPPS"),
        ((-7.13, 17.1), (-13.42, 8.89), "SPPS"),
        ((-17.75, 3.24), (-23.35, -4.08), "SPPS"),
        ((-22.13, -12.08), (-17.84, -18.83), "SPPS"),
        ((-13.59, -23.25), (-5.33, -28.57), "SPPS"),
        ((16.95, 2.7), (23.6, 11.39), "SPPS")]
REAR = [(-0.01, -31.9), (4.85, -25.62), (12.66, -15.5), (16.67, -10.3),
        (15.84, -9.17), (11.92, -3.86)]
# Inner edge of the open strip behind the parapet screen, one per bay.
INNER = [((19.6, 15.6), (6.9, 27.3)), ((4.2, 27.7), (-2, 19.6)),
         ((-5.3, 15.1), (-11.5, 6.8)), ((-15, 2.1), (-21.4, -6.3)),
         ((-21.2, -9.7), (-14.8, -18.3)), ((-11.9, -21.8), (-3.6, -28)),
         ((14.7, 3.6), (20.2, 10.9))]


def pane(p, z):
    x, y = p
    return room_window(PANES[int(abs(x*7+y*3+z)) % 3], x, y, z)


def outline(segments):
    """Thread street segments through the turret centres, then close the rear."""
    ring = [*segments[6][:2], TURRETS[0]]
    for (a, b, *_), hub in zip(segments[:6], TURRETS[1:]):
        ring += [a, b, hub]
    return ring + REAR


def inside(p, ring):
    x, y = p
    hit = False
    for (a, b), (c, d) in zip(ring, ring[1:]+ring[:1]):
        if (b > y) != (d > y) and x < (c-a)*(y-b)/(d-b)+a:
            hit = not hit
    return hit


def strips(length, plan):
    size = {"S": 1.32, "P": 2.12}
    glazed = sum(size[c] for c in plan)
    k = min(1, length*.7/glazed)
    gap = (length-glazed*k)/(len(plan)+.3)
    s = gap*.65
    for c in plan:
        w = size[c]*k
        yield s+w/2, w, c
        s += w+gap


def facade(m, a, b, plan, inner):
    wall = m.wall(a, b)
    bays = list(strips(wall.length, plan))
    low, high = SILL+STOREY+.5, SILL+STOREY*FLOORS-.75
    for s, w, c in bays:
        # Dark panes merge with their spandrels in the overview. Lit rooms stay.
        wall.panel(s, low, w+.1, high-low, UMBER if m.detail else "6b6462", .04)
        z = SILL+1.45
        wall.panel(s, z, 1.2, 1.35, pane(wall.xy(s), z), .07)
        if m.detail:
            wall.panel(s, z+1.35, 1.4, .24, STONE, .08)
        for k in range(1, FLOORS):
            z = SILL+k*STOREY+.95
            paint = pane(wall.xy(s), z)
            if m.detail or paint.kind == 67:
                wall.panel(s, z, w, 2.05, paint, .07)
            if m.detail and c == "P":
                wall.panel(s, z, .2, 2.05, FRAME, .1)
    # The parapet is a real open screen in front of the roof terrace.
    edges = [0]+[v for s, w, _ in bays for v in (s-.62, s+.62)]+[wall.length]
    for left, right in zip(edges[::2], edges[1::2]):
        wall.box((left+right)/2, TERRACE, right-left, .5, 3, RIB, -.25, False)
    wall.box(wall.length/2, TERRACE+3, wall.length, .5, SCREEN-TERRACE-3, RIB, -.25, STONE)
    wall.box(wall.length/2, TERRACE, wall.length, .5, .85, RIB, -.25)
    if m.detail:
        centres = [0]+[(p[0]+p[1]/2+q[0]-q[1]/2)/2 for p, q in zip(bays, bays[1:])]+[wall.length]
        for i, s in enumerate(centres[1:-1]):
            w = bays[i+1][0]-bays[i+1][1]/2-bays[i][0]-bays[i][1]/2
            wall.box(s, low, w*.86, .22, high-low, RIB, .1)
        wall.panel(wall.length/2, SILL+STOREY+.2, wall.length, .09, "a08f79", .05)
        wall.panel(wall.length/2, TERRACE-.45, wall.length, .3, STONE, .06)
    # Narrow ties cross the gap between screen and roof.
    p, q = inner
    span = m.wall(p, q)
    for (s, w, _), (t, v, _) in zip(bays, bays[1:]):
        mid = (s+w/2+t-v/2)/2
        x, y = wall.xy(mid, -.5)
        r = min(max((x-p[0])*span.cs+(y-p[1])*span.sn, .2), span.length-.2)
        m.beam((x, y, SCREEN-.35), (*span.xy(r), SCREEN-.35), .24, RIB, 4)


def turret(m, i, hub, ring):
    x, y = hub
    # Windows straddle a corner turret's axis and centre on the others.
    if i in CORNERS:
        before, after = BAYS[(i-1) % 7], BAYS[i]
        bx, by = before[0][0]-x, before[0][1]-y
        ax, ay = after[1][0]-x, after[1][1]-y
        bl, al = hypot(bx, by), hypot(ax, ay)
        face = atan2(-(by/bl+ay/al), -(bx/bl+ax/al))+pi/8
    else:
        after = BAYS[i] if i < 6 else BAYS[5]
        (ax, ay), (bx, by) = after[:2]
        face = atan2(-(bx-ax), by-ay)
    half = .215
    steps = (-half, 0, half) if m.detail else (-half, half)
    turns = [face+k*pi/4+t for k in range(8) for t in steps]

    def hoop(r):
        return [(x+r*cos(t), y+r*sin(t)) for t in turns]

    shaft = hoop(RADIUS)
    m.prism(hoop(RADIUS+.14), -1.5, 1.7, STONE)
    if m.detail:
        m.prism(shaft, 1.7, DRUM-.7, BUFF, cap=False)
        m.prism(shaft, DRUM-.7, DRUM-.25, STONE, cap=False, roof=hoop(RADIUS+.22))
        outer, lining = hoop(RADIUS+.22), hoop(RADIUS-.22)
        base = DRUM+.45
        m.prism(outer, DRUM-.25, base, RIB, cap=False)
        m.sides(lining[::-1], DRUM, lining[::-1], base, RIB)
        m.cap(lining, DRUM, "d2cbbd")
        for a, b, c, d in zip(outer, outer[1:]+outer[:1], lining[1:]+lining[:1], lining):
            m.quad((*a, base), (*b, base), (*c, base), (*d, base), STONE)
        for k in range(12):
            t = face+(k+.5)*pi/6
            m.box(x+RADIUS*cos(t), y+RADIUS*sin(t), base, .44, .98, CROWN-base,
                  RIB, t, STONE, False)
    else:
        m.prism(shaft, 1.7, CROWN, BUFF, cap="d2cbbd")
    m.beam((x, y, DRUM), (x, y, DRUM+3.1), .07, metal("b8b8b2"), 3)

    for k in range(8):
        t = face+k*pi/4
        if inside((x+(RADIUS+.75)*cos(t), y+(RADIUS+.75)*sin(t)), ring):
            continue
        spans = [(t-half, t), (t, t+half)] if m.detail else [(t-half, t+half)]
        r = RADIUS+.045
        for row in range(FLOORS+1):
            z = SILL+row*STOREY+.95
            paint = pane((x+r*cos(t), y+r*sin(t)), z)
            for u, v in spans:
                a = (x+r*cos(u), y+r*sin(u))
                b = (x+r*cos(v), y+r*sin(v))
                m.quad((*a, z), (*b, z), (*b, z+2), (*a, z+2), paint)
            if m.detail:
                a = (x+(r+.04)*cos(t-half), y+(r+.04)*sin(t-half))
                o = (x+(r+.04)*cos(t), y+(r+.04)*sin(t))
                b = (x+(r+.04)*cos(t+half), y+(r+.04)*sin(t+half))
                for p, q in ((a, o), (o, b)):
                    m.quad((*p, z+2), (*q, z+2), (*q, z+2.22), (*p, z+2.22), STONE)


def meet(p, q):
    """Intersect two lines given as point pairs."""
    (a, b), (c, d) = p
    (e, f), (g, h) = q
    k = ((e-a)*(h-f)-(f-b)*(g-e))/((c-a)*(h-f)-(d-b)*(g-e))
    return a+k*(c-a), b+k*(d-b)


def arcade(m):
    def back(i, depth=4.6):
        w = m.wall(*BAYS[i][:2])
        return w.xy(0, -depth), w.xy(w.length, -depth)

    lines = [((16.95, 2.7), (23.6, 11.39)), back(0), back(1), back(4), back(5),
             (REAR[0], REAR[1])]
    corners = [meet(p, q) for p, q in zip(lines, lines[1:])]
    m.prism([(16.95, 2.7), *corners, *REAR[1:]], -1.5, SOFFIT, BUFF, cap=False)
    # Paved platform under the overhang.
    for i, (a, b, _) in enumerate(BAYS[:6]):
        wall = m.wall(a, b)
        half = wall.length/2
        wall.box(half, SOFFIT, wall.length, .7, 1, STONE, -.28)
        x, y = wall.xy(half, -.75)
        m.column(x, y, -1.5, .92, SOFFIT-.1, STONE, 12 if m.detail else 8, cap=False)
        m.column(x, y, SOFFIT-1.5, 1.08, 1.5, STONE, 12 if m.detail else 8, cap=False)
        wall.box(half, -1.5, wall.length, 4.6, 2, STONE, -2.7, "bcb3a3")
        if i in (0, 3):
            # Two-storey shopfronts with plain dark panels between the piers.
            wall.box(half, .5, wall.length-1, .3, 8.6, glass("36434c"), -2.2, FRAME)
            wall.panel(half, 5, wall.length-1, .55, FRAME, -2)
            if m.detail:
                n = 6
                for j in range(n+1):
                    wall.panel(.6+j*(wall.length-1.2)/n, .5, .16, 8.6, FRAME, -1.98)
        else:
            wall.arch(half, .5, 6.2, 11.3, STONE, -4.54, 10 if m.detail else 6)
            wall.arch(half, .5, 5, 10.7, glass("453a31"), -4.48, 10 if m.detail else 6)
            if m.detail:
                for s in (half-1.9, half+1.9):
                    wall.panel(s, 4.6, .5, .6, lit("ffc982"), -4.4)
        wall.model.light(*wall.xy(half, -2.4), 6, 7, "ffc58a")


def rooftop(m):
    core = [(11.3, -17.2), *REAR[2:], (16.3, 1.85), (12, 5.7), (.5, -9.3)]
    m.prism(core, SCREEN, HOUSE, BUFF, cap="77766f")
    # Local axes run along the west face of the elevator house.
    a = atan2(15, 11.5)
    c, s = cos(a), sin(a)

    def at(u, v):
        return .5+u*c-v*s, -9.3+u*s+v*c

    steel = metal("a9acaa")
    pale = metal("c9cac5")

    def unit(u, v, z, w, d, h, tint, top=None):
        m.box(*at(u, v), z, w, d, h, tint, a, top, False)

    # A low louvred enclosure groups the plant and leaves a perimeter terrace.
    unit(7.5, 9.9, SCREEN, 22, .3, 2.6, steel)
    unit(-3.5, 5, SCREEN, .3, 9.6, 2.6, steel)
    unit(18.4, 5, SCREEN, .3, 9.6, 2.6, steel)
    unit(13.8, 3.1, SCREEN+1, 7.6, 3.5, 3.5, steel, "6d716f")
    if m.detail:
        for j in range(3):
            x, y = at(11.4+j*2.4, 3.1)
            m.column(x, y, SCREEN+4.5, 1, .45, metal("858987"), 12, cap="3d4141")
    for v in (2.4, 6.7):
        x, y = at(6.8, v)
        m.column(x, y, SCREEN+1.3, 1.95, 3.9, "9a7a5a", 14 if m.detail else 8, cap=False)
        m.column(x, y, SCREEN+5.2, 2.08, 1.35, "b8946e", 14 if m.detail else 8, upper=.1)
        if m.detail:
            for u, w in ((-1.2, -1.2), (1.2, -1.2), (1.2, 1.2), (-1.2, 1.2)):
                m.box(x+u, y+w, SCREEN, .22, .22, 1.3, FRAME, top=False, bottom=False)
            for z in (2.1, 3.2, 4.3):
                m.column(x, y, SCREEN+z, 1.99, .1, FRAME, 14, cap=False)
        else:
            m.box(x, y, SCREEN, 2.4, 2.4, 1.3, FRAME, top=False, bottom=False)
    for v in (1.9, 5, 8.1):
        unit(.9, v, SCREEN+.5, 6.6, 2.4, 2.1, pale)
        if m.detail:
            for j in range(6):
                for w in (-.6, .6):
                    x, y = at(-1.6+j, v+w)
                    m.column(x, y, SCREEN+2.6, .4, .1, "4c5152", 6)
    for x, y, w, d, h in ((9, 17.2, 3, 2.2, 1.6), (11.3, 13.7, 2, 3, 2), (13.9, 12.8, 1.8, 1.8, 1.2)):
        m.box(x, y, SCREEN, w, d, h, pale, a, bottom=False)


def build(m):
    street = outline(BAYS)
    m.prism(street, SILL, TERRACE, BUFF, cap="8d8579")
    m.cap(street[::-1], SOFFIT+.02, "ded8ca")
    m.prism(outline([(p, q) for p, q in INNER]), TERRACE, SCREEN, BUFF, cap=ROOF)
    for (a, b, plan), inner in zip(BAYS, INNER):
        facade(m, a, b, plan, inner)
    for i, hub in enumerate(TURRETS):
        turret(m, i, hub, street)
    arcade(m)
    rooftop(m)
    rear = m.walls(REAR)
    for wall in (m.wall(REAR[0], REAR[1]), *rear[1:5]):
        # Joint lines only. Openings here have no clear published view.
        if m.detail:
            for k in range(0, FLOORS, 2):
                wall.panel(wall.length/2, SILL+k*STOREY, wall.length, .1, "a08f79", .04)
