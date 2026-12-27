"""110 William Street, a silver curtain-wall block with two flights of setbacks."""
from math import cos, hypot, sin, tau

from art import brick, glass, metal, room_window, window

# Outline and roof tiers are rounded from the NYC survey, in metres from `at`.
WEST, CROOK, NORTH, EAST = (-37.2, -7.1), (-20.85, 14.65), (-2.45, 38.4), (37.55, 11.15)
SOUTH, NOTCH = (2, -39.4), (23.85, -15.4)

PLACE = dict(name="110 William Street", at=[-74.0067419, 40.7087863], angle=0,
             group="tower", view=[-2, 4, 74, 17.95, 47, 122], detail=85,
             anchor=[14, 5, 130],
             replace=[[(-35, -7), (2, -37), (21, -16), (17, -10), (35, 11), (-2, 36)]])

silver = "9fa6a8"
fin = metal("bcc1c0")
groove = metal("858d91")
coping = metal("b4babb")
granite = "24272a"
beige = brick("b9a88b")
trim = "a59679"
concrete = "aaa598"
gravel = "8b8271"
dark = "5b5a57"
deck = "77756f"
pane = glass("33424d")
louver = metal("50575b")

BASE, FLOOR = 7.4, 3.66            # First office floor and estimated storey
SILL, GLASS = .95, 1.92

# William Street flight: north end, corner-roof end and height of each tread.
A = [NORTH, (-1.4, 37.7), (1.1, 36.1), (3.5, 34.4), (6.3, 32.5), (8, 31.3),
     (10.1, 29.9), (12.7, 28.1), (21.9, 21.8)]
B = [CROOK, (-19.2, 13.5), (-16.7, 11.8), (-14.6, 10.4), (-12.2, 8.9), (-10.2, 7.5),
     (-8, 6.1), (-5.1, 4.1), (5.2, -2.7)]
WILLIAM = [40.4, 52.9, 62, 73.1, 84.2, 95.4, 105.2, 116.1]
# John Street flight, counted from the pavement upward.
P = [(-9, -30.4), (-7.6, -28.8), (-5.6, -26.4), (-4, -24.4), (-2.2, -22.2),
     (-.8, -20.5), (1.6, -17.6), (2.3, -16.8), (10.7, -6.5)]
Q = [SOUTH, (3.4, -37.9), (5.5, -35.5), (7.3, -33.6), (9.2, -31.5),
     (10.7, -29.9), (13.1, -27.2), (13.7, -26.5), (21.3, -18.2)]
JOHN = [41.4, 52.3, 63.1, 74.6, 85.9, 95.3, 109.4, 112.7]
CORNER = 78.2


def upright(m, wall, s, z, top, w, depth, tint):
    """Projecting fin without a hidden back. A flat strip is enough far away."""
    wall.panel(s, z, w, top-z, tint, depth)
    if m.detail:
        for a, b in (((s-w/2, 0), (s-w/2, depth)), ((s+w/2, depth), (s+w/2, 0))):
            m.quad(wall.pt(a[0], z, a[1]), wall.pt(b[0], z, b[1]),
                   wall.pt(b[0], top, b[1]), wall.pt(a[0], top, a[1]), tint)


def facade(m, a, b, z, top, left=0, right=0, skip=None):
    """Ribbed spandrels, glass ribbons and closely spaced vertical fins."""
    wall = m.wall(a, b)
    m.quad(wall.pt(0, z), wall.pt(wall.length, z), wall.pt(wall.length, top),
           wall.pt(0, top), silver)
    span = wall.length-left-right
    n = max(1, round(span/1.53))
    step = span/n
    skip = skip or (0, 0, 0)       # start, end, height of the entrance portal
    for i in range(33):
        sill = BASE+i*FLOOR+SILL
        if sill < z+.35 or sill+GLASS > top-.45:
            continue
        runs = [(0, n)]
        if sill < skip[2]:
            runs = [(0, skip[0]), (skip[1], n)]
        for u, v in runs:
            wall.panel(left+(u+v)*step/2, sill, (v-u)*step, GLASS, pane, .11)
            if m.detail:
                wall.panel(left+(u+v)*step/2, sill+1.12, (v-u)*step, .09, groove, .17)
            for j in range(u, v, 2):
                w = min(2, v-j)
                s = left+(j+w/2)*step
                paint = room_window("6b7478", *wall.pt(s, sill))
                if paint == window("6b7478"):
                    wall.panel(s, sill, w*step, GLASS, paint, .17)
    for j in range(n+1):
        s = left+j*step
        low = skip[2] if skip[0] < j < skip[1] else z
        upright(m, wall, min(max(s, .1), wall.length-.1), low, top, .2, .36, fin)
        if m.detail and j < n:
            for k in (1/3, 2/3):
                q = left+(j+k)*step
                low = skip[2] if skip[0] <= j < skip[1] else z
                wall.panel(q, low, .1, top-low, groove, .05)
    if m.detail:
        for start, width in ((0, left), (wall.length-right, right)):
            for k in range(1, round(width/.5)):
                wall.panel(start+k*.5, z, .1, top-z, groove, .05)
        wall.box(wall.length/2, top-.35, wall.length, .5, .55, coping, .1)


def plain(m, a, b, z, top, tint):
    m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def north(m):
    """Beige brick lot-line elevation, cut into the same stair profile."""
    whole = m.wall(EAST, NORTH)
    marks = [whole.length-hypot(x-NORTH[0], y-NORTH[1]) for x, y in A]
    roofs = [*WILLIAM, 125.5]

    def height(s):
        for i in range(len(A)-1):
            if s > marks[i+1]:
                return roofs[i]
        return 125.5
    for i, h in enumerate(roofs):
        plain(m, A[i+1] if i < 8 else EAST, A[i], -2, h, beige)
    # A four-window bay at the east end, then regular bays of three.
    bays, s = [(1.0, 4)], 8.6
    while s < whole.length-5:
        bays.append((s, 3))
        s += 5.72
    for start, count in bays:
        end = start+count*1.62
        for i in range(32):
            z = BASE+i*FLOOR+SILL
            if z+2.6 > min(height(start), height(end)):
                break
            if not m.detail:
                whole.panel((start+end)/2, z, end-start-.4, 1.8, pane, .07)
            for j in range(count):
                c = start+(j+.5)*1.62
                paint = room_window("6b7478", *whole.pt(c, z))
                if m.detail or paint == window("6b7478"):
                    whole.panel(c, z, 1.2, 1.8, pane if paint.kind == 66 else paint, .13)
    if m.detail:
        for i, h in enumerate(roofs):
            wall = m.wall(A[i+1] if i < 8 else EAST, A[i])
            wall.box(wall.length/2, h-.3, wall.length, .4, .5, trim)


def street(m, a, b, shops, gap=(), garage=False):
    """Polished black base, shop glass and the ventilation band above it."""
    wall = m.wall(a, b)
    plain(m, a, b, -2, BASE-1.5, granite)
    plain(m, a, b, BASE-1.5, BASE, silver)
    step = (wall.length-3)/shops
    for j in range(shops):
        if j in gap:
            continue
        s = 1.5+(j+.5)*step
        last = garage and j == shops-1
        wall.panel(s, .25, step-.9, 4.1, louver if last else glass("3f5159"), .08)
        if m.detail:
            for k in range(1, 9 if last else 3):
                if last:
                    wall.panel(s, .25+k*.45, step-.9, .07, granite, .13)
                else:
                    wall.panel(s-(step-.9)/2+k*(step-.9)/3, .25, .1, 4.1, coping, .13)
            wall.box(s, 4.6, step-.7, .5, .65, granite, .12)   # Blank fascia
        wall.panel(s, BASE-1.35, step-.25, 1.15, louver, .08)
        if m.detail:
            for k in range(3):
                wall.panel(s, BASE-1.1+k*.32, step-.25, .08, silver, .13)
    if m.detail:
        wall.box(wall.length/2, BASE-.1, wall.length, .5, .2, coping, .1)


def fan(m, x, y, z, r, h):
    n = 16 if m.detail else 8
    m.column(x, y, z, r, h, metal("8d9190"), n, cap=dark)
    if m.detail:
        for k in range(12):
            t, e = tau*k/12, tau*k/12+.2
            m.tri((x, y, z+h+.1), (x+r*.9*cos(t), y+r*.9*sin(t), z+h+.1),
                  (x+r*.9*cos(e), y+r*.9*sin(e), z+h+.1), "8f9494")
        m.column(x, y, z+h, r*.16, .28, dark, 8)


def build(m):
    # Street walls. The corner block and both flights share these planes.
    street(m, NORTH, CROOK, 5, (4,))
    street(m, CROOK, WEST, 4)
    street(m, WEST, P[0], 6)
    street(m, P[0], SOUTH, 2, garage=True)
    facade(m, NORTH, CROOK, BASE, WILLIAM[0], skip=(14, 20, BASE+FLOOR*1.75))
    facade(m, CROOK, WEST, BASE, CORNER, right=2.1)
    facade(m, WEST, P[0], BASE, CORNER, left=2.1)
    facade(m, P[0], SOUTH, BASE, JOHN[0])

    # Three-storey granite portal with pale glass over the recessed doors.
    front = m.wall(NORTH, CROOK)
    x, w, top = 17/20*front.length, 6/20*front.length, BASE+FLOOR*1.75
    front.box(x, -2, w, .9, top+2, granite, -.02)
    front.box(x, top, w, 1.06, .3, granite, -.02)
    front.panel(x, 0, w-2.2, 4.3, glass("1d2529"), .49)
    front.panel(x, 5.2, w-2.2, top-6.5, window("a9b8a7"), .49)
    front.panel(x, 4.3, w-2.2, .9, coping, .52)
    if m.detail:
        for k in (-1, 0, 1):
            front.panel(x+k*(w-2.2)/3, .1, .1, 4.2, coping, .54)
        for k in (-1, 1):
            front.panel(x+k*(w-2.2)/6, 5.2, .12, top-6.5, louver, .54)
        front.panel(x, 5.2+(top-6.5)/2, w-2.2, .12, louver, .54)

    # Corner roof, raised slab and the low works beside the taller wing.
    m.cap([WEST, P[0], P[8], CROOK], CORNER, gravel)
    m.prism([(-35.7, -6.7), (-28.2, -12.7), (-12.8, 7.8), (-20.8, 13.2)],
            CORNER, 82.8, silver, cap=dark)
    m.prism([(-16.5, .5), (-9.8, -5), (-6, -3.8), (-2.8, -.5), (-5.5, 3.4), (-11.2, 7.2)],
            CORNER, CORNER+2.8, "c6c4bc")
    for x, y in ((-22, -13.3), (-11.8, -22)):
        m.box(x, y, CORNER, 2.7, 3.2, 2, "d5d3cb", -.67, bottom=False)
        if m.detail:
            for k in (-.7, .7):
                m.column(x+k*.62, y+k*.78, CORNER+2, .5, .12, dark, 8)

    # William Street flight. Only surfaces exposed above a neighbour are built.
    for i, h in enumerate(WILLIAM):
        m.cap([A[i], B[i], B[i+1], A[i+1]], h, deck)
        if i:
            facade(m, A[i], B[i], WILLIAM[i-1], h)
        if h > CORNER:
            facade(m, B[i], B[i+1], CORNER, h)
    north(m)

    # John Street flight and its return above the corner roof.
    for i, h in enumerate(JOHN):
        m.cap([P[i], Q[i], Q[i+1], P[i+1]] if i < 7 else
              [P[7], Q[7], Q[8], (17, -13.65), (14.3, -10.8), (15.3, -9.6), P[8]], h, deck)
        if i:
            facade(m, P[i], Q[i], JOHN[i-1], h)
        if h > CORNER:
            facade(m, P[i+1], P[i], CORNER, h)
        plain(m, Q[i], Q[i+1], -2, min(h, 63.1), beige)
        if h > 63.1:
            facade(m, Q[i], Q[i+1], 63.1, h)

    # Service corner around the rear notch, then the east-facing office wall.
    lift = [Q[8], NOTCH, (19.2, -11.2), (17, -13.65)]
    m.prism(lift, -2, 115.9, concrete, cap=deck)
    rear = (18.2, -10.2)
    m.prism([(17, -13.65), (19.2, -11.2), rear, (16.4, -8.4), (15.3, -9.6), (14.3, -10.8)],
            -2, 108.9, concrete, cap=deck)
    shoulder = (25.7, -1.9)
    plain(m, rear, EAST, -2, 40.4, beige)
    facade(m, rear, shoulder, 40.4, 120.6)
    facade(m, shoulder, EAST, 40.4, 125.5)
    for a, b, z in ((B[8], P[8], CORNER), (P[8], (15.3, -9.6), 112.7),
                    ((15.3, -9.6), (16.4, -8.4), 108.9), ((16.4, -8.4), rear, 108.9)):
        plain(m, a, b, z, 120.6, concrete)
    plain(m, A[8], B[8], 116.1, 120.6, beige)
    plain(m, A[8], (12.1, 7.5), 120.6, 125.5, beige)
    plain(m, (12.1, 7.5), shoulder, 120.6, 125.5, beige)
    m.cap([B[8], (15.3, -9.6), (16.4, -8.4), rear, shoulder, (12.1, 7.5)], 120.6, deck)
    m.cap([(12.1, 7.5), shoulder, EAST, A[8]], 125.5, gravel)

    # Surveyed bulkheads. They finish at the building's 129.3 m summit.
    m.prism([(5.6, -2.7), (14.6, -8.9), (16.8, -5.7), (7.5, .7)], 120.6, 124.9, concrete, cap=deck)
    m.prism([(7.5, .7), (16.8, -5.7), (21.4, 1.1), (12.2, 7.4)], 120.6, 129.3, concrete, cap=gravel)
    m.prism([(16.2, -6.7), (18.2, -8.2), (24.2, -1.1), (21.4, 1.1)], 120.6, 123.4, concrete, cap=deck)
    m.prism([(27.7, 9.2), (32, 6.3), (35.8, 11.9), (31.5, 14.8)], 125.5, 128.3, louver, cap=dark)
    m.prism([(20.3, 12.8), (22.4, 15.8), (26.6, 13), (28, 15.1), (21.7, 19.3), (18, 14.2)],
            125.5, 128.3, metal("7f8d79"))
    fan(m, 23.6, 8.2, 125.5, 2.9, 2.5)

    # Four cooling cells on the long upper terrace. Diameter and height estimated.
    low, high = (1.6, 1.1), (15, 19.2)
    centre = [(p+q)/2 for p, q in zip(low, high)]
    m.box(centre[0]+.6, centre[1]+2.2, 116.1, 25.5, 6.8, 1.5, "938a78",
          .934, bottom=False)
    for k in (-1.5, -.5, .5, 1.5):
        fan(m, centre[0]+.6+k*6.1*cos(.934), centre[1]+2.2+k*6.1*sin(.934), 117.6, 2.35, 1.5)
