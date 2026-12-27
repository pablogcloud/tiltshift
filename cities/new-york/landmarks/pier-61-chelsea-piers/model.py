"""Pier 61 at Chelsea Piers. Local X runs along the shed toward 11th Avenue.

The model stops at the west face of the shared headhouse (x = 101 m), where
the survey building carries on. Z = 0 is the pier deck.
"""
from math import radians
from art import glass, metal, room_window

W, E = -76.3, 101.           # shed proper
S, N = -12.6, 24.2           # long walls
BAY = 6.1
FRAMES = [95-BAY*k for k in range(29)]       # column lines, east to west
PLACE = dict(name="Pier 61 at Chelsea Piers", at=[-74.01022, 40.74764], angle=-7.93,
             group="attraction", view=[-12, 5, 8, 18.05, 58, 48], detail=64,
             anchor=[0, 6, 22],
             buildingCut=[[(-97, -13.4), (E, -13.4), (E, 25.4), (-97, 25.4)]],
             clear=[[2, 5.6, 197, 36.5]])

BLUE = metal("5587b4")
RIB = metal("4576a4")
PALE = metal("86abca")
ROOF = "5b6169"
ROOF2 = "676d75"
WHITE = metal("e9eceb")
DOOR = metal("bcc5c9")
VOID = glass("3a4a54")
RED = metal("cf4336")
STEEL = metal("6d91b2")
UNIT = metal("d3d2c8")
DARK = metal("4c545c")
WOOD = "76685a"
TEAL = "83b3b1"

# Cross-section of the roof: outer slopes, clerestory step and ridge.
LOW_S, LOW_N, STEP_S, STEP_N = 14.45, 14.45, 18.05, 17.95
TOP_S, TOP_N, RIDGE = 19.95, 20.25, 21.75


# Surveyed fan units on the roof: x, y, base, width, depth, height, map angle
UNITS = [(-19.2, -4.2, 18.3, 2.8, 2.4, 1.3, -10), (-12.2, -4.2, 18.3, 7.5, 2.3, 1.3, -8),
         (38.3, -4.1, 18.3, 7.3, 2.2, 1.3, -7), (96.6, -1.8, 18.3, 3.2, 2.1, 1.2, 82),
         (100.2, 16.3, 17.9, 3.2, 2.1, 1.2, -98), (-58.5, -3.7, 18.3, 2.3, 1.7, 1.1, -10),
         (23.1, 16.1, 17.9, 9.2, 2.8, 1.5, -8), (-45.4, 15.8, 17.9, 2.5, 1, .9, -98),
         (-47.7, 16, 17.9, 2.3, 1.6, 1.1, 79), (-51.3, 15.8, 17.9, 2.8, 2.4, 1.3, -10),
         (-57.1, 15.9, 17.9, 7.2, 2.5, 1.4, -8), (-62.7, 15.9, 17.9, 2.4, .9, .9, -97),
         (-58.3, 22, 17.9, 2.5, 1, .9, -98), (-62, 22.1, 17.9, 2.5, 1, .9, 82)]


def build(m):
    fine = m.detail
    south, north = m.wall((W, S), (E, S)), m.wall((E, N), (W, N))

    def slope(y0, z0, y1, z1, tint, a=W, b=E):
        m.quad((a, y0, z0), (b, y0, z0), (b, y1, z1), (a, y1, z1), tint)

    def fin(wall, s, z, w, h, d, tint):
        """An upright standing off a wall, without hidden faces."""
        if not fine:
            return wall.panel(s, z, w, h, tint, d)
        a, b = s-w/2, s+w/2
        wall.panel(s, z, w, h, tint, d)
        m.quad(wall.pt(a, z), wall.pt(a, z, d), wall.pt(a, z+h, d), wall.pt(a, z+h), tint)
        m.quad(wall.pt(b, z, d), wall.pt(b, z), wall.pt(b, z+h), wall.pt(b, z+h, d), tint)

    # Long shed and roof
    south.panel(south.length/2, 0, south.length, LOW_S, BLUE, 0)
    north.panel(north.length/2, 0, north.length, LOW_N, BLUE, 0)
    slope(S-.35, LOW_S-.05, 1, STEP_S, ROOF)
    slope(11.1, STEP_N, N+.35, LOW_N-.05, ROOF)
    slope(.5, TOP_S-.12, 6, RIDGE, ROOF2)
    slope(6, RIDGE, 11.6, TOP_N-.12, ROOF2)
    for wall, z, top in ((m.wall((W, 1), (E, 1)), STEP_S, TOP_S),
                         (m.wall((E, 11.1), (W, 11.1)), STEP_N, TOP_N)):
        wall.panel(wall.length/2, z, wall.length, top-z, PALE, 0)
        wall.panel(wall.length/2, z+.42, wall.length-1, 1.05, glass("6f9da0"), .05)
        for i in range(29):
            s = (i+.5)*wall.length/29
            tint = room_window("a5c6c3", *wall.pt(s, z))
            if tint.kind == 67:
                wall.panel(s-1, z+.42, 1.85, 1.05, tint, .08)
        if fine:
            for i in range(88):
                wall.panel((i+.5)*wall.length/88, z+.38, .16, 1.15, PALE, .1)

    # The survey headhouse resumes here with stepped flat roofs. Close the
    # small height difference between its tiers and these sloping roofs.
    for y0, y1, h0, h1, top in ((S, 1, LOW_S, STEP_S, 18.4), (11.1, N, STEP_N, LOW_N, 18.0),
                                (1, 6, TOP_S, RIDGE, 22.3), (6, 11.1, RIDGE, TOP_N, 22.3)):
        m.quad((E, y1, h1), (E, y0, h0), (E, y0, top), (E, y1, top), PALE)

    # Twenty-nine riveted bays on each side: rolling doors below the rink floor.
    for wall, frames in ((south, [x-W for x in FRAMES]), (north, [E-x for x in FRAMES])):
        lines = sorted(frames)+[]
        for i, s in enumerate(lines):
            fin(wall, s, 0, .72, LOW_S, .3, RIB)
            c = s+BAY/2
            if c > wall.length-1:
                continue
            x, y = wall.xy(c)
            width = BAY-1.05
            wall.panel(c, 7.75, width, 3.55, room_window(TEAL, x, y, 7.75), .07)
            wall.panel(c, 6.95, width, .8, WHITE, .07)
            if x < W+4*BAY:
                wall.panel(c, .7, width, 4.4, room_window("7fa6a5", x, y, .7), .07)
            else:
                lift = (0, 0, 0, 2.4, 0, 0, 3.1, 0)[(i*5+(3 if wall is north else 0)) % 8]
                if lift:
                    wall.panel(c, 0, width, lift, VOID, .07)
                wall.panel(c, lift, width, 5.3-lift, DOOR, .07)
            if fine:
                for q in (-width/6, width/6):
                    wall.panel(c+q, 7.75, .11, 3.55, WHITE, .11)
                wall.panel(c, 9.85, width, .11, WHITE, .11)
                wall.panel(c, 5.35, width, .24, RED, .2)
                wall.panel(c, 11.4, width, .2, RED, .16)
                if x >= W+4*BAY:
                    for z in (3.6, 4.5):
                        wall.panel(c, z, width, .07, metal("98a4aa"), .1)
        wall.panel(wall.length/2, LOW_S-.5, wall.length, .5, PALE, .34)

    # Inclined steel frames above both eaves
    n = 4 if fine else 3
    for y, inward, zfoot in ((S-.05, -7.4, 15.85), (N-.3, 18.1, 16.1)):
        ends = (FRAMES[0], FRAMES[-3])
        for z, r in ((20.65, .17), (17.75, .1)):
            m.beam((ends[1], y, z), (ends[0], y, z), r, STEEL, n)
        for x in FRAMES[:-2]:
            m.beam((x, y, LOW_S-.1), (x, y, 20.65), .14, STEEL, n)
            m.beam((x, y, 20.5), (x, inward, zfoot), .1, STEEL, n)
        if fine:
            for x in FRAMES[:-3]:
                m.wire((x, y, 20.5), (x-BAY, inward, zfoot), .025, "9fb4c4")
                m.wire((x-BAY, y, 20.5), (x, inward, zfoot), .025, "9fb4c4")

    # Blank screen on the north frames
    m.box(60.8, 24.75, 15.6, 13.2, .7, 8.65, metal("39434c"))
    if fine:
        m.box(60.8, 25.13, 16.1, 12.3, .06, 7.7, glass("26323a"))

    # Rooftop plant from the lidar returns: x0, x1, y0, y1, height
    def roof(y):
        return LOW_S+(y-S)*(STEP_S-LOW_S)/(1-S) if y < 1 else LOW_N+(N-y)*(STEP_N-LOW_N)/(N-11.1)
    # The street layer adds the fan units of the survey building at these
    # places. Carry each one on dunnage and keep its bulk in the overview.
    for x, y, z, w, d, h, turn in UNITS:
        foot = roof(y)-.4
        m.box(x, y, foot, w-.2, d-.2, z+h-.15-foot, UNIT, radians(turn-PLACE["angle"]), bottom=False)
    for a, b, c, d, h, tint in ((-6.8, -.2, 14, 17, 2.6, UNIT), (1.2, 16.6, 14.3, 16.5, 1.5, DARK)):
        z = roof(d)
        m.box((a+b)/2, (c+d)/2, z, b-a, d-c, h, tint, bottom=False)
        if fine:
            for i in range(5):
                m.box(a+(i+.5)*(b-a)/5, (c+d)/2, z+h, .55, d-c-.5, .3, STEEL, bottom=False)
    for a, b in ((-6.8, -.2),):
        for x in (a, b):
            for y in (14, 17):
                m.beam((x, y, roof(y)), (x, y, 22.9), .11, STEEL, 3)
        m.box((a+b)/2, 15.5, 22.55, b-a+.3, 3.3, .3, STEEL)

    # West gable: striped center bay between short window rows
    face = m.wall((W, N), (W, S))
    pts = [(S, LOW_S), (1, STEP_S), (1, TOP_S), (6, RIDGE), (11.1, TOP_N), (11.1, STEP_N), (N, LOW_N)]
    for (a, za), (b, zb) in zip(pts, pts[1:]):
        if a != b:
            m.quad((W, b, 0), (W, a, 0), (W, a, za), (W, b, zb), PALE)
    def side(y): return N-y
    for i in range(10):
        face.panel(side(6), 12+i*.86, 7.6, .86, metal("d9606a") if i % 2 == 0 else WHITE, .22)
    m.tri((W-.22, 9.8, 20.6), (W-.22, 2.2, 20.6), (W-.22, 6, 21.75), RED)
    for y in (4.95, 7.05):
        for z in (14.6, 16.6):
            face.panel(side(y), z, 1.85, 1.8, room_window("7fb0a4", W, y, z), .28)
    for y in (-10.4, -7.6, -4.8, -2, 14, 16.8, 19.6, 22.3):
        face.panel(side(y), 12.35, 2.2, 1.45, room_window("84b2aa", W, y, 12.35), .07)

    # Two glazed tiers stepping down to the river
    low = [(-93.4, S), (W, S), (W, N), (-93, N), (-95.4, 21.8), (-95.4, -10.8)]
    upper = [(-90.3, S), (W, S), (W, N), (-90.3, N), (-90.3, 21.8), (-90.3, -10.8)]
    m.prism(low, 0, 6.05, WHITE, cap=False)
    m.prism(low, 6.05, 7.6, ROOF2, cap=False, roof=upper)
    m.quad((-90.3, S, 7.6), (W, S, 7.6), (W, N, 7.6), (-90.3, N, 7.6), "8d8f8e")
    m.box(-82.95, 3.7, 7.6, 13.3, 29.8, 3.95, WHITE, top=False, bottom=False)
    m.box(-83.1, 3.7, 11.55, 14, 30.6, .32, metal("7d868d"), top=ROOF)
    m.box(-85.1, 22.2, 7.6, 5.8, 3.8, 3.5, RED, top=ROOF, bottom=False)
    m.box(-78, 21.4, 7.6, 3.4, 5.4, 3.4, PALE, top=ROOF, bottom=False)

    def glazing(wall, z, h, count, rows, cols, margin=.4):
        step = (wall.length-2*margin)/count
        for i in range(count):
            c = margin+(i+.5)*step
            wall.panel(c, z, step-.45, h, room_window("88adaf", *wall.pt(c, z)), .05)
            if fine:
                for j in range(1, cols):
                    wall.panel(c+(j/cols-.5)*(step-.45), z, .09, h, WHITE, .09)
                for j in range(1, rows):
                    wall.panel(c, z+h*j/rows, step-.45, .09, WHITE, .09)
    glazing(m.wall((-95.4, 21.8), (-95.4, -10.8)), .75, 4.6, 7, 4, 4)
    glazing(m.wall((-93.4, S), (W, S)), .75, 4.6, 4, 3, 3)
    glazing(m.wall((W, N), (-93, N)), .75, 4.6, 4, 3, 3)
    glazing(m.wall((-89.6, 18.6), (-89.6, -11.2)), 8.1, 2.9, 9, 3, 3)
    glazing(m.wall((-89.6, -11.2), (W, -11.2)), 8.1, 2.9, 4, 3, 3)
    if fine:
        for z in (8.1, 8.6):
            m.wire((-90.2, -12.4, z), (-90.2, 24, z), .03, "f2f2ee")
            m.wire((-90.2, -12.4, z), (W, -12.4, z), .03, "f2f2ee")

    # Covered red stairs descend eastward from the rink level
    for sign, wall, outs, starts in ((-1, S, (.55, 3.6), (-62.5, -14.5, 35.5, 71.7)),
                                     (1, N, (.55, 2.6), (-62.5, -14.5, 35.5, 76))):
        y0, y1 = wall+sign*outs[0], wall+sign*outs[1]
        for x in starts:
            path = [(0, 10.45), (4.2, 10.45), (7.2, 8.05), (9.4, 7.8), (12.4, 5.5),
                    (14.6, 5.2), (19.8, 2.9)]
            for (a, za), (b, zb) in zip(path, path[1:]):
                edge = sorted((y0, y1))
                mid = (y0+y1)/2
                p = [(x+a, edge[0], za-.3), (x+b, edge[0], zb-.3), (x+b, mid, zb), (x+a, mid, za),
                     (x+b, edge[1], zb-.3), (x+a, edge[1], za-.3)]
                m.quad(p[0], p[1], p[2], p[3], RED)
                m.quad(p[3], p[2], p[4], p[5], RED)
                # stringer and floor of the flight
                for y in edge:
                    out = [(x+a, y, za-3.1), (x+b, y, zb-3.1 if zb > 3.1 else 0),
                           (x+b, y, zb-2.7 if zb > 3.1 else .35), (x+a, y, za-2.7)]
                    m.quad(*(out if y == edge[0] else out[::-1]), RED)
                    if fine:
                        m.wire((x+a, y, za-1.8), (x+b, y, max(zb-1.8, 1)), .035, "d04a3c")
                m.quad((x+a, edge[0], za-2.8), (x+b, edge[0], max(zb-2.8, .2)),
                       (x+b, edge[1], max(zb-2.8, .2)), (x+a, edge[1], za-2.8), metal("8c3a35"))
            for a, top in ((.3, 10.1), (4.2, 10.1), (9.4, 7.5), (14.6, 4.9)):
                m.box(x+a, y1-sign*.12, 0, .22, .22, top, RED, top=False, bottom=False)

    # Fender timbers, piles, bollards and rail along the surveyed deck edge.
    for a, b in (((-94, -18.95), (94.6, -18.95)), ((-100.1, 24.6), (-100.1, -14.2)),
                 ((94.6, 28.6), (-96, 28.6))):
        w = m.wall(a, b)
        w.panel(w.length/2, -.75, w.length, .8, WOOD, .02)
        k = round(w.length/(6.3 if fine else 12.6))
        for i in range(k+1):
            x, y = w.xy(i*w.length/k, .22)
            m.column(x, y, -2.6, .24, 3.6, "4f4843", 5 if fine else 3)
        if fine:
            for z in (.62, 1.1):
                m.wire(w.pt(0, z, -.5), w.pt(w.length, z, -.5), .035, "f4f4f0")
            for i in range(int(w.length/3)+1):
                m.wire(w.pt(i*3, .1, -.5), w.pt(i*3, 1.1, -.5), .03, "f4f4f0")
            for i in range(1, k, 4):
                x, y = w.xy((i+.5)*w.length/k, -1)
                m.column(x, y, .1, .28, .62, RED, 7, .36)
    if fine:
        for path in ([(-99.6, -14.2), (-98.3, -17), (-94, -18.45)], [(-99.6, 24.6), (-98.4, 27.1), (-96, 28.1)]):
            for a, b in zip(path, path[1:]):
                for z in (.62, 1.1):
                    m.wire((*a, z), (*b, z), .035, "f4f4f0")
