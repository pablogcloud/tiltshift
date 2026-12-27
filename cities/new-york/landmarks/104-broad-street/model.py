"""Bowling Green telephone exchange. Local +X follows Water Street, +Y faces Pearl."""
from math import cos, pi, sin
from art import (ashlar, brick, circle, edges, glass, masonry, metal,
                 room_window, standing_seam)

PLACE = dict(name="104 Broad Street", at=[-74.01193, 40.70316], angle=18.7,
             group="building", view=[4, -2, 46, 18.2, 50, -78], detail=50,
             replace=[[(-18.2, -17.5), (16.6, -17.5), (22.3, 14.8), (-18.6, 14.8)]])

buff = brick("c6beb2")
stone = ashlar("ddd4c0")
trim = "e2d9c6"
shadow = "8f8879"
cladding = metal("74777a")
louver = metal("3f4346")
copper = standing_seam("68aa9d")
screen = metal("a3abae")
frame = metal("555d61")
sash = "4d5963"

# Lot-line outline and light court from the city footprint, clockwise court.
OUTER = [(-18.77, -18.05), (17.08, -18.08), (23.08, 15.40), (-19.24, 15.44)]
COURT = [(3.0, -7.87), (-9.64, -7.87), (-9.64, -5.72), (-7.73, -5.72),
         (-7.73, 2.73), (-4.45, 2.73), (-4.45, 4.82), (3.06, 4.82)]
ATTIC = [(-17.4, -16.4), (16.0, -16.4), (21.3, 14.15), (-17.4, 14.15)]
LEDGE, EAVE, RIDGE, TOP = 78.6, 83.4, 86.0, 91.8
FIRST, PITCH = 17.1, 4.73

# Bay centres along each street wall, with the number of sashes in each room.
WATER = [(7, 3), (12.2, 3), (17.4, 3), (22.6, 3), (27.8, 3), (32.7, 1)]
BROAD = [(3.1, 1), (8, 2), (12.6, 2), (17.2, 2), (21.8, 2), (26.4, 2), (31, 1)]
PEARL = [(3.2, 1)] + [(8.4+i*5.1, 3) for i in range(6)] + [(39.1, 1)]


def build(m):
    def facade(w, bays, side):
        L = w.length
        w.box(L/2, -1, L, .24, 7.2, cladding, .04)
        for s in (1.15, L-1.15):
            w.box(s, FIRST, 2.3, .3, LEDGE-FIRST-.4, stone)
        for f in range(15):
            low = f < 2
            z = (7.35, 12.75)[f] if low else FIRST+(f-2)*PITCH+1.15
            h = (3.55, 3.35)[f] if low else 2.65
            for i, (s, n) in enumerate(bays):
                if low and n == 1:
                    n = 2-f
                paint = room_window(sash, *w.pt(s, z))
                # Plant floors and the narrow end bays carry fixed louvres.
                if (side == 0 and f == 10 and i in (1, 2)) or \
                   (side == 1 and i in (0, 1) and f in (3, 4, 5, 8, 9)) or \
                   (side == 0 and i == 5 and f in (4, 5, 6)):
                    paint = louver
                wide = 1.5 if n == 1 else 1.12
                for j in range(n):
                    x = s+(j-(n-1)/2)*1.4
                    w.panel(x, z, wide, h, paint, .06)
                    if m.detail:
                        w.panel(x, z+h*.49, wide, .1, "34393c", .1)
                if m.detail:
                    span = (n-1)*1.4+wide+.35
                    w.box(s, z-.24, span, .4, .22, trim)
                    if f in (13, 14):
                        w.panel(s, z+h+.14, span, .34, shadow, .07)
        # Stone courses separate the base, shaft and three-storey crown.
        for z, d, h in ((6.2, .5, .3), (12, .45, .32), (16.45, 1.1, .65),
                        (21.85, .4, .28), (64.4, .55, .4), (73.85, .7, .42),
                        (77.75, 1.15, .85)):
            w.box(L/2, z, L+d*.8, d, h, trim)
        if m.detail:
            for z, out in ((16.05, .09), (77.38, .18)):
                n = round(L/.72)
                for i in range(n):
                    w.panel((i+.5)*L/n, z, .32, .36, shadow, out)

    # Ground, limestone base and gray-buff shaft share the footprint walls.
    m.prism(OUTER, -1, FIRST, stone, cap=False)
    m.prism(OUTER, FIRST, LEDGE, buff, cap=False)
    m.cap(OUTER, LEDGE, masonry("aaa495"), holes=[ATTIC])
    south, east, north, west = m.walls(OUTER)
    for side, (w, bays) in enumerate(((south, WATER), (east, BROAD), (north, PEARL))):
        facade(w, bays, side)
    # Upper party wall, visible above 32 Pearl Street.
    for f in range(4, 15):
        for s in (4.5, 9.5):
            z = FIRST+(f-2)*PITCH+1.15
            west.panel(s, z, 1.5, 2.4, room_window(sash, *west.pt(s, z)), .06)

    # Service openings in the reclad street level. All panels are blank.
    for w, items in ((south, ((5, 2.6), (11, 2.6), (24, 1.5), (27, 1.5), (32, 4.2))),
                     (east, ((5, 3), (12, 3), (24, 3.4), (29.5, 3))),
                     (north, ((6, 4), (13, 4), (24, 2.8), (31, 2.8), (37, 2.8)))):
        for s, width in items:
            w.panel(s, .7, width, 2.5, louver, .2)
            if m.detail:
                for j in range(4):
                    w.panel(s, 1.1+j*.5, width, .1, "858b8e", .23)
    east.panel(18, 0, 3.6, 4.1, glass("394952"), .2)
    east.box(18, 4.2, 4.6, 1.3, .3, frame, .5)

    # Light court. The low skylit floor is an estimate.
    for a, b in edges(COURT):
        w = m.wall(a, b)
        m.quad(w.pt(0, 11.8), w.pt(w.length, 11.8),
               w.pt(w.length, 84.9), w.pt(0, 84.9), buff)
        if m.detail and w.length > 7:
            for f in range(9, 15):
                for i in range(3):
                    z = FIRST+(f-2)*PITCH+1.15
                    s = w.length*(i+.5)/3
                    w.panel(s, z, 1.6, 2.3, room_window(sash, *w.pt(s, z)), .06)
    m.cap(COURT[::-1], 11.8, masonry("77766f"))

    # Set-back attic storey below the green metal hips.
    for k, w in enumerate(m.walls(ATTIC)):
        L = w.length
        m.quad(w.pt(0, LEDGE), w.pt(L, LEDGE), w.pt(L, EAVE), w.pt(0, EAVE), buff)
        w.box(L/2, EAVE-.42, L+.4, .55, .42, trim)
        for i in range(round(L/3.6)):
            s = (i+.5)*L/round(L/3.6)
            w.panel(s, 80, 2, 1.55, glass("43505a"), .06)
        if m.detail:
            n = round(L/.72)
            for i in range(n):
                w.panel((i+.5)*L/n, EAVE-.72, .32, .28, shadow, .08)

    def slope(points):
        flat = [(x, y) for x, y, _ in points]
        before = len(m.faces)
        m.cap(flat, 0, copper)
        heights = {(round(x, 5), round(y, 5)): z for x, y, z in points}
        for i in range(before, len(m.faces)):
            *tri, tint = m.faces[i]
            m.faces[i] = (*[(x, y, heights[round(x, 5), round(y, 5)])
                            for x, y, _ in tri], tint)

    # One continuous hipped roof turns around three sides of the court.
    hx, sy, ny = -12.9, -12.1, 9.5
    def down(d): return RIDGE-.35*d
    slope([(-17.4, 14.15, EAVE), (-17.4, -16.4, EAVE), (hx, sy, RIDGE), (hx, ny, RIDGE)])
    slope([(-17.4, -16.4, EAVE), (1.8, -16.4, EAVE), (1.8, sy, RIDGE), (hx, sy, RIDGE)])
    slope([(1.4, 14.15, EAVE), (-17.4, 14.15, EAVE), (hx, ny, RIDGE), (1.4, ny, RIDGE)])
    slope([(hx, sy, RIDGE), (1.8, sy, RIDGE), (1.8, -7.87, down(4.23)), (-8.67, -7.87, down(4.23))])
    slope([(hx, ny, RIDGE), (hx, sy, RIDGE), (-8.67, -7.87, down(4.23)),
           (-9.64, -7.87, down(3.26)), (-9.64, -5.72, down(3.26)),
           (-7.73, -5.72, down(5.17)), (-7.73, 4.33, down(5.17))])
    slope([(hx, ny, RIDGE), (-7.73, 4.33, down(5.17)), (-7.73, 4.82, down(4.68)),
           (1.4, 4.82, down(4.68)), (1.4, ny, RIDGE)])
    # Lower lean-to along Broad Street, with closed gable ends.
    slope([(12.5, -16.4, 85), (16, -16.4, EAVE), (21.3, 14.15, EAVE),
           (15.4, 14.15, 85), (15.4, 6.15, 85), (12.5, -7.9, 85)])
    m.tri((12.5, -16.4, EAVE), (16, -16.4, EAVE), (12.5, -16.4, 85), copper)
    m.tri((21.3, 14.15, EAVE), (15.4, 14.15, EAVE), (15.4, 14.15, 85), copper)

    # Raised hip between the two cooling enclosures.
    mid = [(3.03, -7.9), (12.5, -7.9), (15.4, 6.15), (3.03, 6.15)]
    m.prism(mid, 84.9, 89.4, buff, cap=False)
    m.cap([(1.4, 4.82), (3.06, 4.82), (3.06, 6.2), (1.4, 6.2)], 84.9, copper)
    a, b, c, d = [(*p, 89.4) for p in mid]
    e, f = (7.9, -3.2, 91.5), (8.9, 1.5, 91.5)
    m.tri(a, b, e, copper)
    m.quad(b, c, f, e, copper)
    m.tri(c, d, f, copper)
    m.quad(d, a, e, f, copper)

    def cooler(ring, fan, paint):
        base = LEDGE if ring[0][1] < 0 else 82
        m.prism(ring, base, TOP, paint, cap=False)
        inside = [(x+(.3 if i in (0, 3) else -.3), y+(.3 if i < 2 else -.3))
                  for i, (x, y) in enumerate(ring)]
        m.cap(ring, TOP, frame, holes=[inside])
        for p, q in edges(inside[::-1]):
            m.quad((*p, 88), (*q, 88), (*q, TOP), (*p, TOP), frame)
        m.cap(inside, 88, masonry("4e5557"))
        x, y = fan
        m.box(x, y, 88, 6.4, 5, 2.4, metal("c3c8c7"), bottom=False)
        m.column(x, y, 90.4, 2.05, .65, frame, 16, cap=metal("2f3639"))
        for i in range(4):
            t = pi*i/2+.4
            u, v = cos(t), sin(t)
            m.quad((x-.24*v, y+.24*u, 91.11), (x+.24*v, y-.24*u, 91.11),
                   (x+1.85*u+.34*v, y+1.85*v-.34*u, 91.11),
                   (x+1.85*u-.34*v, y+1.85*v+.34*u, 91.11), metal("b9c0bf"))
        if m.detail:
            for w in m.walls(ring):
                n = round(w.length/.62)
                for i in range(n):
                    w.panel((i+.5)*w.length/n, base+.05, .16, TOP-base-.1, "7f898d", .05)
            for q in inside:
                m.beam((*q, 91.5), (x, y, 91.5), .09, frame, 4)

    cooler([(1.8, -16.55), (12.5, -16.55), (12.5, -7.92), (1.8, -7.92)], (7.2, -12.2), screen)
    cooler([(1.4, 6.17), (15.4, 6.17), (15.4, 14.0), (1.4, 14.0)], (11, 10.1), frame)
    m.box(4.2, 10.1, 88, 3.4, 4.8, 1.6, metal("7f8788"), bottom=False)

    # Court-side stair bulkhead, ducts and a small roof mast.
    m.box(-6.2, 4.2, 82, 3.5, 3, 5.7, masonry("a7a69d"), bottom=False)
    m.box(-8.4, -1.3, 83.6, 1.2, 7, 1.5, metal("b9bdb9"), bottom=False)
    m.beam((16.9, 9.5, 84), (16.9, 9.5, 87.2), .08, frame, 4)
    m.beam((15.9, 9.5, 87), (17.9, 9.5, 87), .05, frame, 4)
