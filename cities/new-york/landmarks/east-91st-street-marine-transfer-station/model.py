"""East 91st Street Marine Transfer Station. A shed on a river platform with a
row of scalloped roof monitors, two container cranes and a looping truck ramp.

Local x runs from the shore out over the river, y along the shore upriver.
Surveyed elevations are lowered by DATUM so the platform meets the flat shore.
"""
from math import atan2, cos, hypot, pi, sin
from art import glass, lit, pavement, room_window, standing_seam

DATUM = 2.67
G = 3.17-DATUM          # platform
ROOF = standing_seam("8fa0ab")
SHELL = standing_seam("9babb5")
TRIM = "6d7b84"
SIDING = "c3c9cc"
RIB = "aab2b7"
BASE = "7b848a"
GABLE = "6d8a83"
PANEL = "7f898f"
JOINT = "687278"
DARK = "343d43"
PANE = "43545d"
CONCRETE = "b9b8b2"
SOFFIT = "8f908d"
ROAD = pavement("9da5ab")
SCREEN = "2f6a5b"
POST = "3f7768"
BLUE = "78bfe0"
BLUE2 = "5fa9cd"
WHITE = "e9ebe8"
YELLOW = "e0b03a"
NAVY = ("2c3d59", "34486a", "273650")

# Roof edges and the lidar section across the ridge: x, elevation.
WEST, EAST, SOUTH, NORTH = -32.3, 32.8, -33.2, 30.4
GRID = [-16.2, -15.5, -13.5, -11.5, -9.5, -7.5, -5.5, -3.5, -1.5, .5, 2.2, 3.1]
LOW = [26.75, 27.45, 28.5, 29.45, 30.05, 30.33, 30.36, 30.1, 29.55, 28.7, 27.45, 26.62]
TO_WEST = [31.5, 31.7, 32.2, 32.7, 32.9, 32.77, 32.47, 31.85, 30.9, 29.5, 27.6, 26.62]
TO_EAST = [26.75, 27.7, 29.15, 30.65, 31.7, 32.38, 32.75, 32.84, 32.72, 32.32, 31.7, 31.35]
STEPS = [-23.4, -16.8, -11.8, -6.1, -.5, 5.2, 10.6, 16.3, 22.2]


def main_roof(x):
    return 20.55+(x-WEST)*.374 if x < -10 else 26.6-(x-3.1)*.366


def section():
    """Outline of the gable, west eave to east eave."""
    return [(WEST, main_roof(WEST)), (GRID[0], main_roof(GRID[0]))] + \
        list(zip(GRID, LOW)) + [(EAST, main_roof(EAST))]


# Truck ramp. Paired edges with a surveyed elevation, west to the two portals.
NOSE = (-17.9, -62.4, 10.4)
STEM = [((-42, -63.2, 9.8), (-42, -72.9, 9.8)), ((-34.8, -62.8, 10), (-34, -72.6, 10)),
        ((-31.5, -61.3, 10.15), (-27.6, -72.2, 10.2))]
FAN = [(-29.3, -59.4, 10.3), (-31.5, -61.3, 10.15), (-27.6, -72.2, 10.2), (-21.9, -71, 10.3), (-16.8, -69, 10.25)]
UPPER = [((-29.3, -59.4, 10.3), NOSE), ((-27.5, -56, 10.6), (-17.5, -56.5, 10.6)),
         ((-26.9, -52.5, 10.8), (-17.1, -52.8, 10.8)), ((-27, -47, 11.1), (-17, -47, 11.1)),
         ((-27.3, -32.6, 12.05), (-16.2, -32.6, 12.05))]
LOWER = [(NOSE, (-16.8, -69, 10.25)), ((-16, -61.5, 10.25), (-12.8, -66.4, 10.1)),
         ((-12.2, -57.9, 9.8), (-8.5, -62.6, 9.8)), ((-9.4, -54.2, 9.4), (-4.7, -58.1, 9.4)),
         ((-7.3, -50.2, 9.0), (-1.6, -52.8, 9.0)), ((-5.8, -45.1, 8.6), (.6, -46.5, 8.6)),
         ((-5.1, -40, 8.25), (1.7, -40.3, 8.25)), ((-5.2, -32.6, 8.05), (2, -32.6, 8.05))]
OUTER = [b for _, b in STEM]+FAN[3:]+[b for _, b in LOWER[1:]]
# Walk between the shed and the shore. The bank rises a little here.
WALK = [(-35.2, 32.5), (-35.2, -32.9), (-34.4, -53.8), (-28.3, -53.6), (-27.3, -33.2), (-31.8, -33.2), (-31.8, 32.5)]
# The mapped span over the parkway, where only the screen is added.
SPAN = [(-74, -73.45, 8), (-60, -73.45, 8.45), (-50, -73.4, 8.15), (-42, -73.1, 7.13)]
DECK = [(-31.8, 32.5), (-31.8, -33.4), (2, -33.4), (2, -40.3),
        (44.7, -40.4), (53.7, -41.1), (55.2, -40.8), (57.1, -39.5), (58.6, -37.7), (59.2, -29),
        (59.1, 28.5), (58.2, 30.8), (55.7, 32.6), (54.2, 33.1)]

PLACE = dict(name="East 91st Street Marine Transfer Station", at=[-73.9429332, 40.7795935],
             angle=19.4693, group="landmark", view=[8, -14, 8, 17.75, 56, -52], detail=95,
             anchor=[-6, 0, 33],
             area=[(-33, 32), (-33, -33), (-28, -73), (-12, -67), (2, -41), (59, -40), (59, 32)],
             replace=[[0, 0, 30, 30]],
             pierCut=[[21, -12, 112, 96]],
             overpassCut=[[-14, -53.3, 56, 47]],
             roadCut=[[-10.5, -53.3, 43, 47]])


def low(p):
    return p[0], p[1], p[2]-DATUM


def lift(p, h):
    return p[0], p[1], p[2]+h


def ribbon(m, path, bottom, top, tint):
    """Upright strip along a path, seen from either side."""
    for a, b in zip(path, path[1:]):
        m.quad(lift(a, bottom), lift(b, bottom), lift(b, top), lift(a, top), tint)
        m.quad(lift(b, bottom), lift(a, bottom), lift(a, top), lift(b, top), tint)


def kerb(m, path):
    """Concrete parapet and the edge of the slab below it."""
    ribbon(m, path, -1.15, .95, CONCRETE)


def ramp(m):
    stem = [(low(a), low(b)) for a, b in STEM]
    upper = [(low(a), low(b)) for a, b in UPPER]
    lower = [(low(a), low(b)) for a, b in LOWER]
    for pairs in (stem, upper, lower):
        for (a, b), (c, d) in zip(pairs, pairs[1:]):
            m.quad(b, d, c, a, ROAD)
            m.quad(*[lift(p, -1.15) for p in (a, c, d, b)], SOFFIT)
    fan = [low(p) for p in FAN]
    for a, b in zip(fan, fan[1:]):
        m.tri(low(NOSE), a, b, ROAD)
        m.tri(*[lift(p, -1.15) for p in (low(NOSE), b, a)], SOFFIT)
    outer = [low(p) for p in OUTER]
    kerb(m, outer)
    kerb(m, [a for a, _ in stem]+[a for a, _ in upper])
    kerb(m, [b for _, b in upper])
    kerb(m, [a for a, _ in lower])
    # Green screen on the river side. It carries on across the parkway.
    ribbon(m, outer, .95, 3.7, SCREEN)
    ribbon(m, SPAN, -.7, 3.7, SCREEN)
    m.rail([lift(p, 3.75) for p in SPAN+outer], .13, POST, 4)
    if m.detail:
        for a, b in zip(SPAN+outer, SPAN[1:]+outer):
            n = max(1, round(hypot(b[0]-a[0], b[1]-a[1])/2.6))
            for i in range(n):
                p = [q+(r-q)*i/n for q, r in zip(a, b)]
                m.box(*p, .26, .26, 3.75, POST, atan2(b[1]-a[1], b[0]-a[0]), bottom=False)
    # Hammerhead bents in the river.
    for x, y, top, turn, span in ((-30, -66.9, 10, 1.45, 9), (-18.6, -65.8, 10.2, 1.2, 6.5),
                                  (-9.3, -58.8, 9.6, .72, 6), (-3.2, -48.7, 8.8, .25, 6),
                                  (-22, -49.5, 10.8, 0, 8.4), (-21.9, -38.5, 11.5, 0, 9)):
        z = top-DATUM-1.2
        m.box(x, y, z-1.3, span, 1.9, 1.25, CONCRETE, turn)
        m.column(x, y, -1.4, 1.15, z+.2, CONCRETE, 12 if m.detail else 6, 1.35, cap=False)


def shed(m):
    west, east, south, north = WEST+.6, EAST-.6, SOUTH+.6, NORTH-.6
    outline = [(max(west, min(east, x)), z-DATUM-.25) for x, z in section()]
    waist = 4.8
    m.box((west+east)/2, (south+north)/2, G, east-west, north-south, waist-G, BASE, top=False, bottom=False)
    for y, sign in ((south, 1), (north, -1)):
        for (a, za), (b, zb) in zip(outline, outline[1:]):
            face = [(a, y, waist), (b, y, waist), (b, y, zb), (a, y, za)]
            m.quad(*(face if sign > 0 else face[::-1]), SIDING)
    m.quad((west, north, waist), (west, south, waist), (west, south, outline[0][1]), (west, north, outline[0][1]), SIDING)
    m.quad((east, south, waist), (east, north, waist), (east, north, outline[-1][1]), (east, south, outline[-1][1]), PANEL)

    faces = m.wall((west, south), (east, south)), m.wall((east, north), (west, north))
    if m.detail:
        # Broad ribs in the metal siding, stopped under the slope of the roof.
        for k in range(12):
            z = 6.4+k*1.6
            a = max(west, WEST+(z+DATUM+.7-20.55)/.374)
            b = min(east, 3.1+(26.6-z-DATUM-.7)/.366)
            for w in faces:
                lo, hi = (a, b) if w is faces[0] else (-b, -a)
                off = west if w is faces[0] else -east
                w.panel((lo+hi)/2-off, z, hi-lo, .16, RIB, .04)
        side = m.wall((west, north), (west, south))
        for k in range(7):
            side.panel(side.length/2, 6.4+k*1.6, side.length, .16, RIB, .04)
        for i in range(1, 8):
            side.panel(side.length*i/8, 4.8, .3, 12.9, RIB, .06)
    # Dark green gable with a blank round sign on the river approach.
    for w in faces:
        def at(x, z, w=w):
            return w.pt(x-west if w is faces[0] else east-x, z, .08)
        inside = [(x, z-DATUM-.55) for x, z in zip(GRID, LOW) if -14 <= x <= .6]
        for (a, za), (b, zb) in zip(inside, inside[1:]):
            face = [at(a, 17.6), at(b, 17.6), at(b, zb), at(a, za)]
            m.quad(*(face if w is faces[0] else face[::-1]), GABLE)
    s = faces[0]
    spot = [s.pt(-7-west+2.25*cos(2*pi*i/20), 22.6+2.25*sin(2*pi*i/20), .16) for i in range(20)]
    for i in range(1, 19):
        m.tri(spot[0], spot[i], spot[i+1], WHITE)

    # Hooded truck portals at the end of each ramp.
    for a, b, floor, h in ((-27.3, -16.2, 9.38, 4.7), (-5.2, 2, 5.38, 4.9)):
        x = (a+b)/2-west
        s.panel(x, floor, b-a-.6, h, DARK, .1)
        s.panel(x, floor+h-.5, b-a-1.4, .22, lit("ffd9a0"), .16)
        hood = [s.pt(p-west, z, o) for p, z, o in ((a-.3, floor+h+1.1, .1), (b+.3, floor+h+1.1, .1),
                                                (b+.3, floor+h, 2), (a-.3, floor+h, 2))]
        m.quad(hood[3], hood[2], hood[1], hood[0], TRIM)
        m.quad(*hood, SOFFIT)
        for p, q in ((hood[0], hood[3]), (hood[1], hood[2])):
            t = p[0], p[1], q[2]
            m.tri(p, q, t, TRIM)
            m.tri(p, t, q, TRIM)
    # Canopy on the upriver side.
    m.box(-4.6, north+1, 12.75, 29, 2, .35, TRIM)

    # High ribbon windows turning the corner toward the cranes.
    e = m.wall((east, south), (east, north))
    bays = 16
    e.panel(e.length/2, 10, e.length-.6, 1.75, PANE, .05)
    s.panel(27-west, 9.7, 9, 1.75, PANE, .05)
    for i in range(bays):
        c = e.length*(i+.5)/bays
        tint = room_window("9fbdb6", *e.pt(c, 10))
        if m.detail or tint[1] != 66:
            e.panel(c, 10.12, e.length/bays-.5, 1.5, tint, .1)
    for i in range(4):
        tint = room_window("9fbdb6", *s.pt(23.6+i*2.25-west, 9.7))
        if m.detail or tint[1] != 66:
            s.panel(23.6+i*2.25-west, 9.82, 1.95, 1.5, tint, .1)
    for i in range(6):          # container doors onto the platform
        e.panel(6+i*10.1, G, 5.4, 6.2, "59636a", .06)
        if m.detail:
            for k in range(4):
                e.panel(6+i*10.1, G+1.2+k*1.3, 5.4, .1, JOINT, .09)
    if m.detail:
        for i in range(1, bays):
            e.panel(e.length*i/bays, 7, .22, 3, JOINT, .06)
    for i in range(4):
        x, y = e.xy(e.length*(i+.5)/4, 1.2)
        m.box(x-.5, y, 9.2, 1, .3, .2, lit("ffe2b0"))
        m.light(x+1, y, 9, 13, "ffd49a")


def roof(m):
    def plane(points, a, b, tint):
        """Sheet following the section, from y=a to y=b."""
        for (p, zp), (q, zq) in zip(points, points[1:]):
            m.quad((p, a, zp-DATUM), (q, a, zq-DATUM), (q, b, zq-DATUM), (p, b, zp-DATUM), tint)
    whole = section()
    plane(whole[:2], SOUTH, NORTH, ROOF)
    plane(whole[-2:], SOUTH, NORTH, ROOF)
    # Fascia follows the whole gable and both eaves.
    for y, sign in ((SOUTH, 1), (NORTH, -1)):
        for (a, za), (b, zb) in zip(whole, whole[1:]):
            face = [(a, y, za-DATUM-.75), (b, y, zb-DATUM-.75), (b, y, zb-DATUM), (a, y, za-DATUM)]
            m.quad(*(face if sign > 0 else face[::-1]), TRIM)
            m.quad((a, y, za-DATUM-.75), (a, y+sign*.65, za-DATUM-.75),
                   (b, y+sign*.65, zb-DATUM-.75), (b, y, zb-DATUM-.75), TRIM)
    for x, sign in ((WEST, -1), (EAST, 1)):
        z = main_roof(x)-DATUM
        m.box(x-sign*.33, (SOUTH+NORTH)/2, z-.75, .68, NORTH-SOUTH-.02, .72, TRIM)

    # Monitors turn alternately to the shore and to the river.
    edge = [SOUTH]+STEPS+[NORTH]
    shapes = [LOW]+[TO_WEST, TO_EAST]*4+[LOW]
    for i, shape in enumerate(shapes):
        a, b = edge[i], edge[i+1]
        plane(list(zip(GRID, shape)), a, b, SHELL)
        for k, toward in ((0, -1), (-1, 1)):
            x, foot, top = GRID[k], main_roof(GRID[k])-DATUM, shape[k]-DATUM
            if top-foot < .1:
                continue
            ends = [(x, b), (x, a)] if toward < 0 else [(x, a), (x, b)]
            w = m.wall(*ends)
            w.panel(w.length/2, foot, w.length, top-foot, TRIM, 0)
            if top-foot > 2:
                w.panel(w.length/2, foot+.6, w.length-1, top-foot-1.2, PANE, .06)
                if m.detail:
                    for t in (1/3, 2/3):
                        w.panel(.5+(w.length-1)*t, foot+.6, .14, top-foot-1.2, TRIM, .1)
    for i, y in enumerate(STEPS):       # cheeks between neighbours
        p, q = shapes[i], shapes[i+1]
        for k in range(len(GRID)-1):
            x, x2 = GRID[k], GRID[k+1]
            if max(abs(p[k]-q[k]), abs(p[k+1]-q[k+1])) < .02:
                continue
            face = [(x, y, p[k]-DATUM), (x2, y, p[k+1]-DATUM), (x2, y, q[k+1]-DATUM), (x, y, q[k]-DATUM)]
            m.quad(*(face if p[k]+p[k+1] < q[k]+q[k+1] else face[::-1]), TRIM)

    # Exhaust stacks in the hollows, three at the downriver end.
    for i, span in enumerate(((-15.9, -12.9), (-4.9, -1.7), (6.3, 9.5), (17.7, 20.9))):
        spots = [(-13.2, y) for y in span]+([(-9.8, -14.4)] if not i else [])
        for x, y in spots:
            m.column(x, y, 26, 1.05, 4.5, "b4bcc0", 14 if m.detail else 6, cap=False)
            m.column(x, y, 30.5, 1.25, .75, "cbd1d3", 14 if m.detail else 6, cap=DARK)
    for x, y, w, d in ((-7.5, -26.5, 1.8, 1.3), (-4.4, -28.6, 1.3, 1.3), (-9.5, -29.6, 1.3, 1.3)):
        m.box(x, y, 26.6, w, d, 1.8, WHITE, bottom=False)
    m.box(-21.6, 25.6, main_roof(-21.6)-DATUM-.5, 1.5, 3.2, 1.3, "aeb8bd", bottom=False)
    if m.detail:
        z = main_roof(-30)-DATUM+.3
        m.beam((-30, SOUTH+.5, z), (-30, NORTH-.5, z), .1, TRIM, 4)     # snow rail
        for i in range(12):
            z = main_roof(31.8)-DATUM
            m.box(31.8, -30+i*5.3, z, .16, .16, 1.2, "cfd4d6", bottom=False)
        m.beam((31.8, -30, z+1.2), (31.8, 28.3, z+1.2), .07, "cfd4d6", 4)


def crane(m, y):
    """Container crane. Twin girders over the platform on four legs."""
    deck, z = G+.1, 16.6
    for side in (-1, 1):
        v = y+side*4.6
        m.box(45.5, v, z, 29, 1.25, 2.9, BLUE)
        m.box(66.5, v, z+1.1, 13, 1.1, 1.8, BLUE)
        for x in (38, 55.5):
            m.box(x, v, deck+1, 1.9, 1.5, z-deck-1, BLUE)
            m.box(x, v, deck, 2.7, 2.6, 1, BLUE2)
        m.beam((38, v, z+2.9), (38.8, y+side*2.2, 24.7), .28, BLUE, 6 if m.detail else 4)
        m.beam((38.8, y+side*2.2, 24.6), (55.5, v, z+2.9), .15, BLUE, 5 if m.detail else 3)
        m.beam((38.8, y+side*2.2, 24.6), (31.8, v, z+2.9), .15, BLUE, 5 if m.detail else 3)
        if m.detail:
            for a, b, h in ((31.5, 59.5, z+2.9), (60, 72.5, z+2.9)):
                m.beam((a, v, h+1.05), (b, v, h+1.05), .06, BLUE2, 4)
                for i in range(6):
                    m.box(a+(b-a)*i/5, v, h, .1, .1, 1.05, BLUE2, bottom=False)
    for x, w in ((31.6, 1.3), (72.6, 1.2)):
        m.box(x, y, z+1.1, w, 9.2, 1.7, BLUE)
    for x in (38, 55.5):
        m.box(x, y, z-1.3, 1.2, 9.2, 1.3, BLUE2)
    m.beam((38.8, y-2.3, 24.7), (38.8, y+2.3, 24.7), .26, BLUE, 6 if m.detail else 4)
    m.box(35.2, y, z+2.95, 5.6, 7.4, 2.7, WHITE)            # machinery house
    m.box(47.5, y, z+2.95, 3.2, 10, .7, BLUE2)              # trolley
    m.box(47.5, y, 10.2, 2.4, 6.1, .7, YELLOW)              # spreader
    side = -1 if y < 0 else 1
    m.box(50, y+side*5.8, z+.4, 5.6, 1, 2.2, WHITE)         # blank panel
    m.box(43.5, y+side*3, z-2.9, 1.8, 1.8, 2.2, glass("4d6470"))
    if m.detail:
        for i in (-1, 1):
            for j in (-1, 1):
                m.wire((47.5+i*.8, y+j*2.4, 10.9), (47.5+i*.8, y+j*2.4, z+3), .03, DARK)
        for k in range(8):      # stair tower on the inner leg
            m.box(36.2, y+side*4.6+(k % 2-.5)*1.2, 2+k*1.8, 1.2, 1.5, .12, BLUE2)
    m.light(47.5, y, z-1, 12, "ffe1b4")


def platform(m):
    m.prism(DECK, -.95, G, "8f8d87", cap="b7b1a6")
    m.prism(WALK, -.95, 1.3, "8f8d87", cap="c4c0b8")
    # A dark timber fender hangs below the edge facing the channel.
    path = DECK[3:]
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w.panel(w.length/2, -.9, w.length, .75, "5c564e", .08)
        if m.detail:
            for i in range(int(w.length/3.4)):
                w.box(1.7+i*3.4, -.95, .4, .4, 1.6, "4c4740", .3)
    for x in (38, 55.5):
        m.box(x, -3.5, G, .5, 66, .1, "6a6f72", bottom=False)
    # Switchgear beside the lower portal.
    m.box(11.7, -36.7, G, 12.2, 5.5, 5.6, "bdb7ad", bottom=False)
    if m.detail:
        w = m.wall((5.6, -39.45), (17.8, -39.45))
        w.row(5, 1.6, 2.4, 1.6, "8f918e", .4)
        for y in range(-36, 32, 6):
            m.column(58.2, y, G, .22, .8, YELLOW, 7)
        for x in range(22, 53, 6):
            m.column(x, -39.6, G, .22, .8, YELLOW, 7)
    # Sealed waste containers waiting under the cranes.
    for i, (y, high) in enumerate(((-13, 1), (-10.2, 2), (-7.4, 2), (1.6, 2), (4.4, 2), (7.2, 1), (10, 1))):
        for j, x in enumerate((43.6, 49.9)):
            m.box(x, y, G, 6, 2.5, 2.7*high-.05, NAVY[(i+j) % 3], bottom=False)


def build(m):
    platform(m)
    shed(m)
    roof(m)
    ramp(m)
    crane(m, 23.5)
    crane(m, -25.5)
