"""116 John Street. A white-brick insurance tower stepping up to a cruciform crown."""
from math import hypot, pi
from art import ashlar, brick, glass, metal, room_window, warm, window

PLACE = dict(name="116 John Street", at=[-74.0058921, 40.7074770], angle=0,
             group="tower", detail=84, replace=[[0, 0, 6, 6]],
             view=[0, 0, 92, 18.75, 50, -83], anchor=[-5, 3, 134])

WHITE = brick("d8d3c6")
PIER = brick("e5e0d3")
SPANDREL = brick("b9b4a8")
LIMESTONE = ashlar("c8bfae")
TERRA = "eee8d9"
GRANITE = "777571"
ROOF = "aaa396"
BLACK = metal("2c3135")
STEEL = metal("8d9290")
PANE = "46545d"

# Surveyed corners, counterclockwise. The first edge fronts Platt Street,
# then Pearl Street, John Street and the exposed west party wall.
W, S, E, N = (-23.02, -2.09), (-4.66, -19.97), (23.88, -5.40), (1.40, 23.92)
STREETS = [
    # line, window centres from its start, opening width, balcony bays
    (W, S, [(2.3, 2.5), (6.0, 1.3), (8.7, 1.3), (11.4, 1.3), (14.1, 1.3),
            (18.2, 2.5), (22.8, 2.5)], (0, 5), (2, 3, 4)),
    (S, E, [(2.4, 2.5), (6.5, 2.5), (10.8, 2.5), (14.27, 2.5), (17.73, 2.5),
            (21.2, 2.5), (25.5, 2.5), (29.6, 2.5)], (1, 6), (2, 3, 4)),
    (E, N, [(2.4, 2.5), (6.6, 2.5), (11.0, 2.5), (14.73, 2.5), (18.45, 2.5),
            (22.2, 2.5), (25.9, 2.5), (30.3, 2.5), (34.5, 2.5)], (1, 7), (3, 4, 5)),
    (N, W, [(1.9, 1.3), (4.9, 1.3), (7.9, 1.3), (10.9, 1.3),
            (28.1, 1.3), (30.8, 1.3), (33.5, 1.3)], (), ()),
]

TIERS = [
    # ring, bottom, top, storeys, first storey
    ([W, S, E, N], 13.7, 76.4, 19, 4),
    ([(-22.9, -3.0), (-19.0, -6.9), (-18.1, -6.0), (-4.7, -18.6), (18.9, -5.9),
      (19.4, -3.8), (.3, 21.7)], 76.4, 87.0, 3, 23),
    ([(-21.8, -1.9), (-18.3, -5.2), (-17.0, -3.8), (-4.3, -15.7), (16.3, -4.9),
      (17.1, -3.7), (-1.1, 20.1)], 87.0, 97.0, 3, 26),
    ([(-20.5, -.5), (-17.0, -3.8), (-15.9, -2.6), (-4.3, -13.5), (11.8, -5.3),
      (14.4, -3.8), (-2.6, 18.6)], 97.0, 107.1, 3, 29),
    ([(-18.8, 1.3), (-15.2, -2.1), (-14.4, -1.2), (-3.5, -11.5), (.7, -9.3), (1.5, -10.6),
      (11.8, -5.3), (11.0, -4.3), (12.1, -3.3), (10.1, -.8), (11.4, .2),
      (4.2, 9.6), (3.3, 8.9), (-3.5, 17.7)], 107.1, 114.1, 2, 32),
    ([(-18.3, 1.9), (-14.6, -1.5), (-13.6, -.3), (-3.4, -9.9), (10.2, -3.1),
      (-4.8, 16.2)], 114.1, 121.2, 2, 34),
]
# Two-storey shoulders over the centre bays of Pearl and John streets.
SHOULDERS = [[(2.3, -12.1), (12.4, -6.9), (11.6, -5.4), (1.5, -10.6)],
             [(13.1, 1.5), (5.9, 10.9), (4.2, 9.6), (11.4, .2)]]
CROWN = [(-15.5, 4.9), (-13.2, 2.8), (-14.0, 1.9), (-8.2, -3.5), (-7.5, -2.8),
         (-6.1, -3.9), (-.5, 2.1), (-1.3, 2.9), (.7, 5.0), (-5.3, 10.7),
         (-7.1, 8.7), (-9.6, 11.1)]
PENTHOUSE = [(-2.1, -4.0), (-.1, -5.9), (3.5, -2.1), (-.7, 1.9), (-2.5, 0), (-.3, -2.1)]


def street_of(wall):
    """Match a tier wall to its frontage. Carry the street window grid upward."""
    for n, (a, b, bays, balcony, centre) in enumerate(STREETS):
        length = hypot(b[0]-a[0], b[1]-a[1])
        u, v = (b[0]-a[0])/length, (b[1]-a[1])/length
        if wall.cs*u + wall.sn*v < .985:
            continue
        shift = (wall.a[0]-a[0])*u + (wall.a[1]-a[1])*v
        found = [(i, s-shift, w) for i, (s, w) in enumerate(bays)
                 if w/2+.25 < s-shift < wall.length-w/2-.25]
        if found and n < 3:  # corner bays between the grid and a chamfer or setback
            i, s, w = found[0]
            gap = s-w/2
            if gap > 2.6:
                width = 2.5 if gap > 4.1 else 1.3
                found.insert(0, (-1, gap/2, width))
            i, s, w = found[-1]
            gap = wall.length-s-w/2
            if gap > 2.6:
                width = 2.5 if gap > 4.1 else 1.3
                found.append((-2, wall.length-gap/2, width))
        return n, found
    return None, []


def balcony(m, wall, s, z, width):
    wall.box(s, z, width, 1.0, 1.15, TERRA, .5)
    if m.detail:
        for k in range(4):
            c = s+(k-1.5)*width/4
            m.tri(wall.pt(c-width/9, z+.95, 1.04), wall.pt(c, z+.25, 1.04),
                  wall.pt(c+width/9, z+.95, 1.04), SPANDREL)


def facade(m, wall, bottom, top, floors, first):
    n, bays = street_of(wall)
    if n is None or not bays:
        return
    pitch = (top-bottom)/floors
    height = pitch*.56
    sill = pitch*.27
    west = n == 3
    wide = [b for b in bays if b[2] > 2 or n == 0]
    for i, s, w in bays:
        sealed = west and i in (3, 4)
        paint = SPANDREL if m.detail else glass(PANE)
        # The close view has brick spandrels. The far view inverts this layer:
        # dark strips below, then one brick band across each floor.
        if not (west and m.detail):
            low = bottom+pitch*(8 if sealed and first == 4 else 0)
            wall.panel(s, low+.1, w, top-low-.6, paint, .05)
        for j in range(floors):
            floor = first+j
            if sealed and 5 <= floor <= 11:
                continue
            z = bottom+j*pitch+sill
            glazing = room_window(PANE, *wall.pt(s, z))
            if m.detail or glazing.kind == 67 or (sealed and floor == 4):
                wall.panel(s, z, w, height, glazing, .10)
            if not m.detail:
                continue
            wall.panel(s, z-.16, w+.1, .16, TERRA, .15)
            if not west:
                wall.panel(s, z+height*.5, w, .07, STEEL, .14)
                if floor == 22:  # clipped upper corners below the main cornice
                    for side in (-1, 1):
                        x = s+side*w/2
                        ring = [wall.pt(x, z+height-.6, .16), wall.pt(x, z+height, .16),
                                wall.pt(x-side*.55, z+height, .16)]
                        m.tri(*(ring if side > 0 else ring[::-1]), PIER)
        if m.detail and w > 2:
            wall.box(s, bottom+.1, .26, .30, top-bottom-.7, PIER, 0, False)
    if not m.detail:
        for j in range(floors+1):
            low = bottom if j == 0 else bottom+(j-1)*pitch+sill+height
            high = top if j == floors else bottom+j*pitch+sill
            wall.panel(wall.length/2, low, wall.length, high-low, WHITE, .10)
    # Piers sit between neighbouring openings, with pairs around balcony bays.
    if not west:
        paired = STREETS[n][3]
        marks = []
        for i, s, w in wide:
            if i in paired:
                marks += [(s-w/2-.42, .56, .30), (s+w/2+.42, .56, .30)]
        for (i, s, w), (j, t, q) in zip(wide, wide[1:]):
            if i not in paired and j not in paired:
                marks.append(((s+w/2+t-q/2)/2, .62, .16))
        for s, w, out in marks:
            if .3 < s < wall.length-.3:
                if m.detail:
                    wall.box(s, bottom, w, out*2, top-bottom+.95, PIER, 0, TERRA)
                else:
                    wall.box(s, top-.6, w, out*2, 1.55, PIER, 0, TERRA)
                    if out > .2:
                        wall.panel(s, bottom, w, top-bottom-.6, PIER, out)
        for i, s, w in bays:
            if first == 4 and i in paired:
                balcony(m, wall, s, bottom+17*pitch-.2, w+.3)
                wall.panel(s, top-1.0, w, .85, TERRA, .20)
            if first == 26 and i in STREETS[n][4]:
                balcony(m, wall, s, bottom+pitch-.2, w+.2)


def coping(m, ring, top, height=.5):
    for wall in m.walls(ring):
        if m.detail or wall.length > 4:
            wall.box(wall.length/2, top-.45, wall.length, .5, .45+height, TERRA, -.08)


def storefront(m, wall, s, width):
    wall.panel(s, .55, width, 5.35, BLACK, .08)
    parts = max(2, round(width/1.7))
    each = width/parts
    for k in range(parts):
        x = s-width/2+(k+.5)*each
        shop = window("776b57") if (round(s)+k) % 3 == 0 else glass("52616a")
        wall.panel(x, 1.05, each-.16, 2.75, shop, .15)
        second = room_window(PANE, *wall.pt(x, 6.0))
        wall.panel(x, 5.95, each-.14, 2.55, second, .12)
        if m.detail:
            wall.panel(x, 3.05, each-.16, .09, BLACK, .19)
            for q in range(3):  # fluted spandrel with a chevron at each rib
                c = x+(q-1)*each/3
                wall.panel(c, 4.05, .10, 1.45, STEEL, .14)
                m.tri(wall.pt(c-.24, 5.8, .15), wall.pt(c, 5.4, .15),
                      wall.pt(c+.24, 5.8, .15), STEEL)
    if m.detail:
        for z in (.62, .76, .90):
            wall.panel(s, z, width-.2, .06, STEEL, .14)


def entrance(m, wall, s, width, top):
    """Stepped limestone surround, blank above the doors."""
    opening = width*.44
    for side in (-1, 1):
        for k in range(3):
            w = (width-opening)/6
            c = s+side*(opening/2+(k+.5)*w)
            wall.box(c, 0, w, 1.0-.24*k, top-.45*k, LIMESTONE, 0, TERRA)
            if m.detail:
                wall.panel(c, .8, .10, top-1.8-.45*k, SPANDREL, .54-.12*k)
                m.tri(wall.pt(c-w*.36, top-.6-.45*k, .54-.12*k),
                      wall.pt(c, top-1.2-.45*k, .54-.12*k),
                      wall.pt(c+w*.36, top-.6-.45*k, .54-.12*k), TERRA)
    wall.panel(s, 0, opening, 6.9, BLACK, .08)
    wall.box(s, 6.9, opening, .8, top-7.1, LIMESTONE, 0, TERRA)
    wall.panel(s, 3.55, opening-.3, 3.1, warm("c79a55"), .15)
    wall.panel(s, .1, opening-.5, 2.5, glass("4f5a5d"), .15)
    wall.panel(s, 2.75, opening, .65, STEEL, .16)
    if m.detail:
        for k in range(1, 5):
            c = s-opening/2+k*opening/5
            wall.panel(c, 3.55, .07, 3.1, BLACK, .20)
        wall.panel(s, .1, .12, 2.5, STEEL, .20)
        for k in range(5):
            wall.panel(s+(k-2)*opening/5, 7.3, .12, top-8.0, SPANDREL, .43)


def base(m):
    ring = [W, S, E, N]
    m.prism(ring, -.6, 13.7, LIMESTONE, cap=False)
    walls = m.walls(ring)
    shops = [[(2.3, 2.7), (12.75, 4.4), (18.2, 3.2), (22.8, 2.8)],
             [(2.4, 2.8), (6.5, 2.9), (12.5, 5.6), (19.5, 5.6), (25.5, 2.9), (29.6, 2.8)],
             [(2.4, 2.8), (6.6, 2.9), (12.4, 5.2), (18.2, 5.2), (30.3, 2.9), (34.5, 2.8)]]
    for n, wall in enumerate(walls[:3]):
        wall.panel(wall.length/2, -.6, wall.length, 1.15, GRANITE, .05)
        for s, w in shops[n]:
            storefront(m, wall, s, w)
        for s, w in STREETS[n][2]:
            z = 10.35
            wall.panel(s, z, w, 1.95, room_window(PANE, *wall.pt(s, z)), .08)
            if m.detail:
                wall.panel(s, z-.16, w+.2, .16, TERRA, .12)
                wall.panel(s, z+.95, w, .07, STEEL, .12)
                if w > 2:
                    wall.panel(s, z, .2, 1.95, LIMESTONE, .14)
        wall.box(wall.length/2, 13.15, wall.length+.3, .7, .6, LIMESTONE, 0)
    entrance(m, walls[0], 7.35, 5.0, 9.3)
    entrance(m, walls[2], 24.05, 6.0, 9.9)


def crown(m):
    m.prism(CROWN, 121.2, 129.4, WHITE, cap=ROOF)
    coping(m, CROWN, 129.5, .8)
    for n, wall in enumerate(m.walls(CROWN)):
        if wall.length < 7:
            continue
        s = wall.length/2
        wall.panel(s, 122.8, 3.7, 5.2, BLACK, .08)
        for k in (-1, 0, 1):
            west = n == 11
            wall.panel(s+k*1.2, 125.45, 1.06, 2.4, glass(PANE), .15)
            wall.panel(s+k*1.2, 122.95, 1.06, 2.35,
                       glass(PANE) if west else STEEL, .15)
            if m.detail:
                for z in (123.5, 124.1, 124.7, 126.2, 127.0):
                    wall.panel(s+k*1.2, z, 1.06, .08, BLACK, .20)
        wall.box(s, 128.0, 4.0, .5, .65, TERRA, 0)
        for side in (-1, 1):
            wall.box(s+side*2.6, 121.2, 1.15, 1.0, 9.9, PIER, 0, TERRA)
            if m.detail:
                wall.box(s+side*2.6, 129.7, 1.35, 1.2, .55, TERRA, 0)
                wall.panel(s+side*2.6, 122.5, .16, 6.6, SPANDREL, .55)
    # Survey cooling-tower outlines and the present-day tank behind the parapet.
    for x, y in ((-6.45, .26), (-3.85, 3.06)):
        m.box(x, y, 129.4, 2.55, 2.55, 2.1, STEEL, pi/4, bottom=False)
        m.column(x, y, 131.5, .95, .25, BLACK, 12 if m.detail else 6)
    sides = 16 if m.detail else 8
    m.column(-10.0, 4.5, 129.4, 2.15, 2.9, "b9ad98", sides, cap=False)
    m.column(-10.0, 4.5, 132.3, 2.3, .8, "d5d1c6", sides, upper=0)
    m.beam((-8.3, 8.2, 129.4), (-8.3, 8.2, 134.6), .07, STEEL, 3)


def build(m):
    base(m)
    for ring, bottom, top, floors, first in TIERS:
        m.prism(ring, bottom, top, WHITE, cap=ROOF)
        for wall in m.walls(ring):
            facade(m, wall, bottom, top, floors, first)
        coping(m, ring, top)
    for ring in SHOULDERS:
        m.prism(ring, 97.0, 103.9, WHITE, cap=ROOF)
        for wall in m.walls(ring)[:1]:
            facade(m, wall, 97.0, 103.9, 2, 29)
        coping(m, ring, 103.9)
    m.prism(PENTHOUSE, 121.2, 123.9, SPANDREL, cap="5f6264")
    crown(m)
