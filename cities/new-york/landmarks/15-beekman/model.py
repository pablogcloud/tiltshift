"""Pace University's tower: pale piers over a glazed podium with an open corner.

Local +X faces Beekman Street and +Y faces Nassau Street. They meet at a
column-free glass corner. -X and -Y are the lot-line sides.
"""
from art import glass, metal, room_window, warm

PLACE = dict(name="15 Beekman", at=[-74.0064958, 40.7109401], angle=41,
             group="tower", detail=84, replace=[[0, -.4, 8, 8]],
             anchor=[0, 0, 103], view=[0, 0, 62, 18.05, 50, 176])

# City footprint, turned by -41 degrees: east, north, west and south corners.
A, D, C, B = (14.20, -17.62), (15.57, 17.62), (-15.20, 17.57), (-14.34, -18.46)
LOBBY = [(12.75, -17.66), (14.05, 16.15), (-15.16, 16.1), (-14.34, -18.46)]
TOWER = [(10.9, -17.72), (12.2, 14.4), (-5.8, 14.4), (-5.8, -18.21)]
WING = [(-5.8, 14.4), (-15.12, 14.4), (-14.47, -13), (-5.8, -13)]

SOFFIT, DECK, PODIUM = 6.2, 27.1, 28
WINGTOP, ROOF, TOP = 91.9, 97.3, 103.02
STOREY = (PODIUM-SOFFIT-.6)/4
# sill, window height
LOWER = [(SOFFIT+.75+i*STOREY, STOREY-.95) for i in range(4)]
ACADEMIC = [(28.35+i*4.2, 3.3) for i in range(6)]
ROOMS = [(58.35+i*3.02, 1.95) for i in range(13)]
PLANT = (53.75, 3.7)

PIER = "cbc6bc"
BRONZE = metal("5a504b")
DARK = metal("3b3938")
LOUVRE = "2b2b2d"
PANEL = "aaa59d"
PANES = ("5f7f88", "53727d", "6b8991")


def split(a, b, n):
    return [a+(b-a)*i/n for i in range(n+1)]


def glaze(m, w, lines, rows, size, seed):
    """Panes between the pier lines. Far views join the unlit ones."""
    for r, (z, h) in enumerate(rows):
        if not m.detail:
            w.panel((lines[0]+lines[-1])/2, z, lines[-1]-lines[0], h, glass(PANES[0]), .05)
        for i, (a, b) in enumerate(zip(lines, lines[1:])):
            u, width = (a+b)/2, b-a-size
            paint = room_window(PANES[(i*5+r*3+seed) % 3], *w.pt(u, z))
            if m.detail or paint.kind == 67:
                w.panel(u, z, width, h, paint, .05 if m.detail else .1)
            if m.detail:
                w.panel(a+size/2+width*(.3 if (i+r) % 2 else .7), z, .09, h, DARK, .1)


def piers(m, w, lines, z, top, size, depth=.42):
    for u in lines:
        u = min(max(u, size/2), w.length-size/2)
        w.box(u, z, size, depth, top-z, PIER, depth/2)


def hollow(m, ring, inner, deck, top, rim, floor):
    """Parapet with an inside face and the roof deck below it."""
    m.cap(ring, top, rim, [inner[::-1]])
    m.sides(inner[::-1], deck, inner[::-1], top, rim)
    m.cap(inner, deck, floor)


def inset(ring, d):
    x = sum(p[0] for p in ring)/4
    y = sum(p[1] for p in ring)/4
    return [(a+(d if a < x else -d), b+(d if b < y else -d)) for a, b in ring]


def podium(m):
    site = [A, D, C, B]
    m.sides(LOBBY, -3, LOBBY, SOFFIT, DARK)
    m.cap([A, D, C, B][::-1], SOFFIT, "4b4643")
    for i, (a, b) in enumerate(((A, D), (D, C), (C, B), (B, A))):
        m.wall(a, b).panel(m.wall(a, b).length/2, SOFFIT, m.wall(a, b).length,
                           PODIUM-SOFFIT, BRONZE if i < 2 else PANEL, 0)
    hollow(m, site, inset(site, .4), DECK, PODIUM, DARK, "a39d92")

    east, north = m.wall(A, D), m.wall(D, C)
    corner = 5.8
    e = split(.4, east.length-corner, 9)
    n = split(corner, north.length-.4, 8)
    for w, lines, seed in ((east, e, 0), (north, n, 1)):
        glaze(m, w, lines, LOWER, 1.0, seed)
        piers(m, w, lines, SOFFIT, PODIUM-.35, 1.0)
    # Frameless-looking corner lounge. Each storey is a single dark tray.
    for r, (z, h) in enumerate(LOWER):
        for w, a, b in ((east, east.length-corner+.5, east.length), (north, 0, corner-.5)):
            for j in range(2):
                u = a+(b-a)*(j+.5)/2
                w.panel(u, z, (b-a)/2-.1, h,
                        warm("8d8772") if (r, j) in ((0, 1), (2, 0)) else glass(PANES[j]), .06)
            if m.detail:
                w.panel((a+b)/2, z-.62, b-a, .5, DARK, .2)

    # Shopfront behind dark columns, with a few lit bays into the lobby.
    for k, w in enumerate((m.wall(LOBBY[0], LOBBY[1]), m.wall(LOBBY[1], LOBBY[2]))):
        lines = split(.5, w.length-.3, 10 if k == 0 else 9)
        for i, (a, b) in enumerate(zip(lines, lines[1:])):
            w.panel((a+b)/2, .3, b-a-.18, 5.2,
                    warm("7d7666") if i in ((2, 3, 6, 8), (0, 1, 4))[k] else glass("41565e"), .05)
            if m.detail:
                w.panel((a+b)/2, 3.1, b-a, .12, DARK, .09)
    for w, spots in ((east, (.6, 7.4, 14.2, 21, 28.2)), (north, (7.2, 14.6, 22, 30))):
        for u in spots:
            m.box(*w.xy(u, -.65), -3, 1.15, 1.0, SOFFIT+3, DARK, w.angle, bottom=False)
    # Entrance canopy with a blank fascia, toward the southeast end.
    east.box(6.3, 5.55, 11.4, 1.9, .75, metal("7b756e"), .97)
    if m.detail:
        for i in range(6):
            east.box(1.8+i*1.8, 5.5, .2, .2, .04, warm("ffe0ae"), 1.2)

    # Planters behind the parapet.
    for w, spots in ((east, (5, 13, 21, 29)), (north, (6, 14, 22))):
        for u in spots:
            w.box(u, DECK, 4.6, .9, .8, "6c6761", -1.05)
            w.box(u, DECK+.8, 4.3, .7, .65, "657b49", -1.05)


def tower(m):
    m.sides(TOWER, DECK, TOWER, TOP, BRONZE)
    east, north, west, south = m.walls(TOWER)
    wing_n, wing_w, wing_s = [m.wall(a, b) for a, b in zip(WING, WING[1:])]
    wing_n.panel(wing_n.length/2, DECK, wing_n.length, WINGTOP-DECK, BRONZE, 0)
    for w in (wing_w, wing_s):
        w.panel(w.length/2, DECK, w.length, WINGTOP-DECK, PANEL, 0)
    west.panel(west.length/2, DECK, west.length, TOP-DECK, PANEL, .03)
    south.panel(south.length/2, DECK, south.length, TOP-DECK, PANEL, .03)

    fronts = ((east, 10, TOP, ROOMS, 2), (north, 5, TOP, ROOMS, 3),
              (wing_n, 3, WINGTOP, ROOMS[:11], 4))
    for w, count, top, rooms, seed in fronts:
        lines = split(.55 if w is not wing_n else 0, w.length-(.55 if w is not north else 0), count)
        glaze(m, w, lines, ACADEMIC, 1.15, seed)
        glaze(m, w, lines, rooms, 1.15, seed+1)
        bands = [PLANT]+([(97.7, 4.75)] if top == TOP else [])
        for z, h in bands:
            w.panel(w.length/2, z, w.length-.3, h, LOUVRE, .06)
        piers(m, w, lines[1:] if w is wing_n else lines, DECK, top-.45, 1.15)
        w.box(w.length/2, top-.45, w.length, .5, .45, PIER, .25)

    # Lot-line sides: flat panels with sparse window columns.
    for w, spots, rows in ((wing_w, (5, 11.5, 18, 24), ROOMS[:11]), (south, (4, 8.2), ROOMS)):
        for z, h in rows:
            for u in spots:
                paint = room_window(PANES[1], *w.pt(u, z))
                if m.detail or paint.kind == 67:
                    w.panel(u, z, 1.7, h, paint, .08)
        if not m.detail:
            for u in spots:
                w.panel(u, rows[0][0], 1.7, rows[-1][0]+1.95-rows[0][0], "6f7474", .05)


def roof(m):
    hollow(m, TOWER, inset(TOWER, .45), ROOF, TOP, "bdb8ae", "77736d")
    hollow(m, WING, inset(WING, .4), 90.6, WINGTOP, "bdb8ae", "b3aea3")
    grey, white = metal("a9b0b1"), "d9d5ca"
    # Three cooling tower cells along Nassau Street and two water tanks.
    for i in range(3):
        x = -2.6+i*3.6
        m.box(x, 11.3, ROOF+.5, 3.3, 3.4, 3.6, grey, bottom=False)
        m.column(x, 11.3, ROOF+4.1, 1.35, .55, "4b5355", 12 if m.detail else 8)
        if m.detail:
            m.box(x, 11.3, ROOF+4.66, 2.5, .16, .05, grey)
            m.box(x, 11.3, ROOF+4.72, .16, 2.5, .05, grey)
    for x, y in ((8.6, 6.4), (8.4, 1.7)):
        n = 14 if m.detail else 8
        m.column(x, y, ROOF+.8, 2.05, 3.5, "9a7a58", n, cap=False)
        m.column(x, y, ROOF+4.3, 2.2, 1.0, "b89672", n, upper=0)
    # Partition, plant boxes and the L-shaped stair and lift bulkhead.
    m.box(2.6, -1.6, ROOF, 16.4, .4, 4.9, white, bottom=False)
    m.box(8.2, -6.6, ROOF, 3.6, 7.6, 3.8, "cbbf9f", bottom=False)
    m.box(-2.4, -14.4, ROOF, 5.6, 6.4, 5.3, white, bottom=False)
    m.box(3.2, -15.5, ROOF, 5.6, 4.2, 5.3, white, bottom=False)
    for x, y, w, d, h in ((1.2, -4.6, 5, 2.3, 2.4), (2.6, -8.8, 4.6, 2.5, 2.4),
                          (8.6, -14.2, 2, 4, 2.2), (.8, 4.6, 2.2, 3.2, 1.8)):
        m.box(x, y, ROOF, w, d, h, grey, bottom=False)
        if m.detail:
            for s in (-1, 1):
                m.column(x+s*w*.24, y, ROOF+h, .6, .12, "4b5355", 10)
    # Ribbed enclosure and equipment on the lower southwest roof.
    m.box(-10.4, 9.6, 90.6, 7.2, 7.4, 2.4, "aaa79f", top="e3dfd4", bottom=False)
    for x, y, w, d in ((-11.6, 2.6, 3.4, 2.2), (-8.4, .6, 2, 3), (-11, -8.4, 3.4, 2.4)):
        m.box(x, y, 90.6, w, d, 1.5, grey, bottom=False)
    if m.detail:
        for w in m.walls([(-14, 5.9), (-6.8, 5.9), (-6.8, 13.3), (-14, 13.3)]):
            for i in range(1, 7):
                w.panel(w.length*i/7, 90.7, .12, 2.25, "85837d", .04)


def build(m):
    podium(m)
    tower(m)
    roof(m)
