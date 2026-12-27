"""Pier 92 at West 52nd Street, the closed north berth of the cruise terminal.

Local X runs along the pier toward Manhattan, Y toward Pier 94. The survey pier
deck stays in the map. This is the terminal shed standing on it.
"""
from art import glass, metal, room_window

W, E, S, N = -150, 150, -17.75, 17.75   # joined city footprints
TERRACE = -139                          # the full-height roof stops here
BASE, FLOOR, SOFFIT = .4, 7.3, 12.9
DECK, TOP = 14.35, 15.3
BAYS, STEP = 48, (E-TERRACE)/48
RECESS = 2.6

PLACE = dict(name="Pier 92", at=[-73.997904, 40.768907], angle=-29.1,
             group="attraction", view=[-8, 0, 7, 17.35, 56, 28],
             anchor=[0, 0, 25], detail=110,
             area=[(W, S), (E, S), (E, N), (W, N)],
             replace=[[(W-1, S-.6), (E-.6, S-.6), (E-.6, N-.3), (W-1, N-.3)]])

WHITE = "eceeea"
SHADE = "d3d8d7"
TRIM = "f7f7f2"
PANE = "3d5361"
DOOR = metal("98a3a7")
STEEL = metal("a9b2b5")
DARK = metal("4c565c")
COAT = "ccd8dd"          # pale coating over most of the roof
ASPHALT = "a29f98"
SEAM = "7b8489"
LINE = "ebe8dc"
RUST = "b8694b"
BLUE = metal("49718f")
BRICK = "9a6a57"


def slab(m, a, b, c, d, z, top, color, cap=None):
    m.box((a+b)/2, (c+d)/2, z, b-a, d-c, top-z, color, top=cap)


def mark(m, a, b, c, d, color, lift=.05):
    z = DECK+lift
    m.quad((a, c, z), (b, c, z), (b, d, z), (a, d, z), color)


def side(m, a, b, sign):
    """One long elevation. Solid cargo level, open gallery, deep white fascia."""
    wall = m.wall(a, b)
    inner = m.wall((a[0], a[1]-sign*RECESS), (b[0], b[1]-sign*RECESS))
    for i in range(BAYS):
        s = (i+.5)*STEP
        x = wall.xy(s)[0]
        # Only the city end keeps a few occupied rooms.
        tint = room_window(PANE, *inner.pt(s, FLOOR)) if x > 70 else glass(PANE)
        inner.panel(s, FLOOR+.95, STEP-1, 4.1, tint, .06)
        if i % 4 == 1:
            wall.panel(s, BASE+.3, 3.1, 3.7, DOOR, .06)
        elif i % 4 == 3 or x > 60:
            wall.panel(s, BASE+4.2, STEP-1.3, 1.35, glass(PANE), .06)
        if m.detail:
            inner.panel(s, FLOOR+.95, .12, 4.1, TRIM, .1)
            inner.panel(s, FLOOR+3.6, STEP-1, .12, TRIM, .12)
    for i in range(BAYS+1):
        s = min(max(i*STEP, .3), wall.length-.3)
        wall.box(s, FLOOR, .55, .55, SOFFIT-FLOOR, TRIM, -.3)
        if m.detail and 0 < i < BAYS:
            wall.box(s, BASE, .4, .24, FLOOR-BASE, SHADE, .06)
    for h in (.55, 1.1) if m.detail else (1.1,):
        wall.box(wall.length/2, FLOOR+h, wall.length, .08, .08, STEEL, -.12)
    wall.box(wall.length/2, FLOOR-.32, wall.length, .34, .32, TRIM, .1)


def shed(m):
    slab(m, TERRACE, E, S, N, BASE, FLOOR, WHITE, SHADE)
    slab(m, TERRACE, E-.1, S+RECESS, N-RECESS, FLOOR, SOFFIT, SHADE)
    # The roof slab projects over both galleries and carries a parapet.
    m.box((TERRACE+E)/2, 0, SOFFIT, E-TERRACE, N-S, DECK-SOFFIT, WHITE, top=COAT)
    for y in (S+.2, N-.2):
        m.box((TERRACE+E)/2, y, DECK, E-TERRACE, .4, TOP-DECK, TRIM, bottom=False)
    m.box(TERRACE+.2, 0, DECK, .4, N-S-.8, TOP-DECK, TRIM, bottom=False)
    side(m, (TERRACE, S), (E, S), -1)
    side(m, (E, N), (TERRACE, N), 1)


def river_end(m):
    # Lower west block, its terrace and the stair tower at the north corner.
    slab(m, W, TERRACE, S, N, BASE, 8.1, WHITE, COAT)
    for a, b, c, d in ((W, TERRACE, S, S+.3), (W, TERRACE, N-.3, N), (W, W+.3, S+.3, N-.3)):
        slab(m, a, b, c, d, 8.1, 9.05, TRIM)
    slab(m, -146.5, TERRACE, 9.8, 16.8, 8.1, 16.7, WHITE, DARK)
    west = m.wall((W, N), (W, S))
    upper = m.wall((TERRACE, 9.8), (TERRACE, S))
    for i in range(5):
        upper.panel(2.6+i*4.9, 9.2, 3.9, 3.2, glass(PANE), .06)
    for i in range(7):
        west.panel(2.9+i*4.95, 1.2 if i in (1, 5) else 3.9, 3.7, 3.4 if i in (1, 5) else 1.6,
                   DOOR if i in (1, 5) else glass(PANE), .06)
    # Blank frame where the pier number was. No lettering.
    upper.box(23.6, 13, 5.4, .18, 1.9, STEEL, .1)
    upper.panel(23.6, 13.2, 5, 1.5, TRIM, .22)


def hvac(m, x, y, z=DECK):
    """A pair of grey rooftop units with two fans each."""
    for dy in (-2.2, 2.2):
        m.box(x+dy*.35, y+dy, z+.5, 6, 3.3, 2.3, STEEL)
        m.box(x+dy*.35, y+dy, z, 5, 2.4, .5, DARK, bottom=False)
        for dx in (-1.4, 1.4):
            m.column(x+dy*.35+dx, y+dy, z+2.8, 1, .16, DARK, 10 if m.detail else 5)


def roof(m):
    # Coated deck with its expansion joints, then bare asphalt at the city end.
    mark(m, 92.6, E-.3, S+1.8, N-2.6, ASPHALT, .04)
    for i in range(19):
        x = -127+i*12.2
        mark(m, x-.6, x+.6, S+1.6, N-3.4, SEAM, .07)
    if m.detail:
        # Angled stalls in two rows on the coating, straight rows on the asphalt.
        for i in range(75):
            x = -134+i*2.97
            if not 1.6 < (x+127) % 12.2 < 9.4:
                continue
            for y, lean in ((S+2.2, 1.8), (N-9, -1.8)):
                z = DECK+.06
                m.quad((x, y, z), (x+.16, y, z), (x+lean+.16, y+5, z), (x+lean, y+5, z), LINE)
        for y in (-13.4, -7.6, -1.8, 4):
            mark(m, 96, 116, y-.08, y+.08, LINE, .08)
            for i in range(7):
                mark(m, 96+i*2.95, 96.15+i*2.95, y+.08, y+2.4, LINE, .08)
        for i in range(30):
            m.box(-133+i*6.7, -5.5+(i*7 % 5)*2.7, DECK, .8, .8, .42, DARK, bottom=False)
    # Turning island and the pale walk in front of the lobby.
    slab(m, 113, 121, -4.6, .8, DECK, DECK+.22, "c9c5b9")
    m.column(121, -1.9, DECK, 2.7, .22, "c9c5b9", 14 if m.detail else 8)
    mark(m, 122, 147, 1.4, 3.6, COAT, .09)

    # Rooftop lobby, brick lift tower and the blue-clad plant room.
    slab(m, 127, 142, 9, 16.4, DECK, DECK+4.1, BRICK, DARK)
    slab(m, 134, 141.5, 3.6, 9, DECK, DECK+5.2, BLUE, BLUE)
    slab(m, 141.5, 148.6, 3.6, 16.4, DECK, DECK+5.9, BRICK, DARK)
    m.box(145, 7.2, DECK+5.9, 3.6, 3.2, 1.3, STEEL)
    front = m.wall((127, 9), (134, 9))
    front.panel(3.5, DECK+.2, 5.8, 2.7, room_window(PANE, 130, 9, DECK), .06)
    if m.detail:
        for x, y in ((143.6, 13.6), (146.6, 13.2), (139, 14)):
            m.box(x, y, DECK+(5.9 if x > 141.5 else 4.1), 1.5, 1.5, .9, STEEL)

    # Plant along the roof: chillers, small orange units and a screened frame.
    hvac(m, -64, 2.5)
    hvac(m, 44, 2.5)
    for x, y in ((-122, 9.5), (-121, -12), (-49, -8.5), (32, 13)):
        m.box(x, y, DECK, 5, 2.7, 1.9, RUST, top="d3cdc0", bottom=False)
    m.box(68, 1, DECK+.9, 11, 5, 2.1, STEEL)
    for dx in (-6, 6):
        for y in (-2.1, 4.1):
            m.box(68+dx, y, DECK, .25, .25, 3.5, DARK, bottom=False)
    for y in (-2.1, 4.1):
        m.box(68, y, DECK+3.3, 12.2, .25, .25, DARK)
    if m.detail:
        for i in range(8):
            m.box(63.7+i*1.23, 1, DECK+3, .7, 4.4, .16, "d9ddda", bottom=False)
    m.box(124, -13.2, DECK, 5.6, 5.2, 2.7, "ad9080", bottom=False)
    m.box(134, -13.2, DECK+.4, 7, 5, 2.8, STEEL)
    for dx in (-2.1, 0, 2.1):
        m.column(134+dx, -13.2, DECK+3.2, .85, .16, DARK, 10 if m.detail else 5)

    # Tall parking-deck lamps are the skyline of all three terminal piers.
    for i in range(10):
        x = -120+i*26.5
        for y, turn in ((S+1, 1),) if i % 2 else ((S+1, 1), (N-1.2, -1)):
            m.column(x, y, DECK, .14, 9, TRIM, 6 if m.detail else 3, cap=False)
            m.box(x, y+turn*.6, DECK+8.9, .45, 1.6, .22, TRIM)
            if x > 60:
                m.light(x, y+turn, DECK+8.7, 13, "ffd3a0", True)


def build(m):
    shed(m)
    river_end(m)
    roof(m)
