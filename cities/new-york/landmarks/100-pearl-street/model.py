"""100 Pearl Street, the former 7 Hanover Square, after its 2021 enlargement.

+X runs northeast along Pearl Street, +Y faces Pearl, -Y faces Water Street.
"""
from art import brick, glass, leaf, metal, room_window, standing_seam, warm, window

PLACE = dict(name="100 Pearl Street", at=[-74.009612, 40.7040936], angle=40.45,
             group="building", view=[0, 0, 54, 17.8, 58, 140], detail=85,
             replace=[[-6, 0, 20, 14]])

X, Y = 31.85, 19.9                      # surveyed tower half-dimensions
PITCH = 3.76                            # 12 ft 4 in floors
FOUR = 9 + 2*PITCH                      # fourth floor, where the brick closes up
NOTCH = FOUR + PITCH                    # head of the glazed north corner
ROOF = 107.1                            # surveyed main roof
RED = brick("8d6158")
STONE = "b9b7b1"
BLUESTONE = "7d8793"
PANE = "465665"
DARK = glass("34444f")
FRAME = metal("30363b")
PLANT = leaf("5d7a48")
PEARL = [(-45.51, -21.52), (-31.85, -13.82), (-31.85, 18.59), (-43.74, 18.59), (-44.84, -6.18)]


def ring(inset=0):
    x, y = X-inset, Y-inset
    return [(-x, -y), (x, -y), (x, y), (-x, y)]


def windows(m, wall, bays, z, skip=()):
    step = wall.length/bays
    for j in range(bays):
        if j in skip:
            continue
        s = step*(j+.5)
        wall.panel(s, z+.95, 1.85, 1.95, room_window(PANE, *wall.pt(s, z+.95)), .05)
        if m.detail:
            wall.panel(s, z+2.9, 2.15, .24, STONE, .08)


def base(m):
    """Glazed ground floor, stone band and two recessed, planted floors."""
    for i, wall in enumerate(m.walls(ring(.9))[:3]):
        wall.panel(wall.length/2, 0, wall.length, 7.4, DARK, 0)
        bays = 14 if i != 1 else 9
        step = wall.length/bays
        # The lobby wraps the Hanover Square corner. The market hall is toward the southwest.
        glowing = {0: (1, 3, 6), 1: (4, 5, 6, 7), 2: (1, 2, 3, 9)}[i]
        for j in glowing:
            wall.panel((j+.5)*step, .3, step-.4, 6.4, warm("a98a64"), .04)
        if m.detail:
            for j in range(1, bays*2):
                wall.panel(j*step/2, 0, .1, 7.4, FRAME, .09)
            for z in (2.7, 5.1):
                wall.panel(wall.length/2, z, wall.length, .12, FRAME, .1)
    outer = m.walls(ring())
    for i, wall in enumerate(outer[:3]):
        n = 7 if i != 1 else 4
        for j in range(n+1):
            s = .65+(wall.length-1.3)*j/n
            if i == 1 and j in (0, n):
                continue
            wall.box(s, 0, 1.3, 1.3, 7.4, STONE, -.65, False)
    m.prism(ring(-.1), 7.4, 8.15, FRAME, cap=False, bottom=True)
    m.prism(ring(-.1), 8.15, 9, STONE)
    m.prism(ring(1.5), 9, FOUR, DARK, cap=False)
    for i, wall in enumerate(outer[:3]):
        # Brick balcony fronts stop short of the open north corner.
        a = 5.5 if i == 2 else 0
        b = wall.length-(5.5 if i == 1 else 0)
        wall.box((a+b)/2, 12.5, b-a, 1.6, 1.95, RED, -.8, STONE)
        if m.detail:
            wall.box((a+b)/2, 14.45, b-a-.8, .7, .45, PLANT, -.5)
            wall.box(wall.length/2, 9, wall.length-3, .6, .45, PLANT, -.5)
            wall.box((a+b)/2, 12.05, b-a, 1.6, .45, STONE, -.8)
            n = round(wall.length/1.525)
            for j in range(1, n):
                s = wall.length*j/n
                wall.panel(s, 9, .09, FOUR-9, STONE, -1.42)
            for z in (11, 12.76, 14.6):
                wall.panel(wall.length/2, z, wall.length-3, .13, STONE, -1.41)
    # Closed southwest side, mostly behind the lower wing.
    outer[3].panel(outer[3].length/2, 0, outer[3].length, FOUR, RED, .02)


def shaft(m):
    a, b, deep = X-5*3.06, X-8*3.033, 1.3
    lower = [(-X, -Y), (X, -Y), (X, Y-5*3.06), (X-deep, Y-5*3.06),
             (X-deep, Y-deep), (b, Y-deep), (b, Y), (-X, Y)]
    m.prism(lower, FOUR, NOTCH, RED, cap=False, bottom=True)
    upper = ring()
    m.prism(upper, NOTCH, ROOF-PITCH-.5, RED, cap=False, bottom=True)
    m.prism(upper, ROOF-PITCH-.5, ROOF, BLUESTONE, cap=False)
    # Glazing in the north corner drops through the recessed floors below.
    east = m.wall((X-deep, Y-15.3), (X-deep, Y-deep))
    north = m.wall((X-deep, Y-deep), (b, Y-deep))
    for wall in (east, north):
        wall.panel(wall.length/2, FOUR, wall.length, PITCH, DARK, .04)
        if m.detail:
            n = round(wall.length/1.53)
            for j in range(1, n):
                wall.panel(wall.length*j/n, FOUR, .1, PITCH, STONE, .1)
            for z in (FOUR, FOUR+1.8):
                wall.panel(wall.length/2, z, wall.length, .13, STONE, .11)
    m.box(X-.5, Y-.5, 9, 1, 1, NOTCH-9, STONE, top=False)
    m.box(X-2.4, Y-.45, 9, 2.8, .9, NOTCH-9, RED, top=False)
    m.wall((X, Y-15.3), (X, Y)).panel(7.65, NOTCH, 15.3, .55, STONE, .05)
    m.wall((X, Y), (b, Y)).panel((X-b)/2, NOTCH, X-b, .55, STONE, .05)

    for i, wall in enumerate(m.walls(upper)):
        bays = 13 if i % 2 else 21
        # Floors 4 to 12, the two rows of double-height 14, then 15 to 27.
        for row in range(24):
            z = FOUR+row*PITCH-(.0 if row < 9 else .1)
            skip = ()
            if row == 0:
                skip = {0: (), 1: range(8, 13), 2: range(8), 3: range(13)}[i]
            if i == 3 and row < 3:
                skip = range(12)
            windows(m, wall, bays, z, skip)
    if m.detail:
        for wall in m.walls(upper):
            wall.panel(wall.length/2, ROOF-PITCH-.5, wall.length, .14, STONE, .06)


def wing(m):
    """Lower southwest wing with an angled Water Street front."""
    m.prism(PEARL, 0, 26.7, STONE, cap="8b8d8b")
    fronts = m.walls(PEARL)
    for wall in (fronts[0], fronts[2]):
        mid, wide = wall.length/2, wall.length-1.4
        wall.panel(mid, .2, wide, 7.2, DARK, .05)
        for floor in range(4):
            z = 9.9+floor*4.15
            wall.panel(mid, z, wide, 2.2, DARK, .05)
            step = wide/5
            for j in range(5):
                s = .7+(j+.5)*step
                paint = room_window(PANE, *wall.pt(s, z))
                if paint.kind == window(PANE).kind:
                    wall.panel(s, z, step-.25, 2.2, paint, .08)
                if m.detail and j:
                    wall.panel(.7+j*step, z, .12, 2.2, FRAME, .1)
    if m.detail:
        m.box(-38.5, 6, 26.7, 5, 7, 1.7, metal("9aa0a2"))


def crown(m):
    deck = ROOF-.75
    inner = ring(.55)
    m.cap(inner, deck, "9b9a94")
    m.sides(inner[::-1], deck, inner[::-1], ROOF, BLUESTONE)
    m.cap(ring(), ROOF, STONE, [inner])

    # Surviving 1983 brick frame, open around the southwest half of the roof.
    top, deep, stop = 113.8, 2, -4.2
    for y in (-Y+.8, Y-.8):
        m.box((stop-X)/2, y, top-deep, X+stop, 1.6, deep, RED, top=STONE)
        for x in (-X+.8, -22.5, -13.4, stop-.8):
            m.box(x, y, deck, 1.25, 1.25, top-deep-deck, STONE, top=False, bottom=False)
    m.box(-X+.8, 0, top-deep, 1.6, 2*Y-3.2, deep, RED, top=STONE)
    for y in (-6.5, 6.5):
        m.box(-X+.8, y, deck, 1.25, 1.25, top-deep-deck, STONE, top=False, bottom=False)

    # Two glass floors. The upper one leaves a pergola terrace at its northeast end.
    low, high = 111.82, 116.4
    m.box(5.85, -1, deck, 40.3, 17, low-.35-deck, DARK, top=False, bottom=False)
    m.box(5.85, -1, low-.35, 40.9, 17.6, .35, FRAME, top="8f8c84")
    m.box(3.6, -1.68, low, 28.4, 13.06, high-.4-low, DARK, top=False, bottom=False)
    m.box(3.6, -1.68, high-.4, 29, 13.6, .4, FRAME, top="c9c4b6")
    for box, z, tall in (((-14.3, 26, -9.5, 7.5), deck, low-deck-.8),
                         ((-10.6, 17.8, -8.21, 4.85), low, high-low-.8)):
        x0, x1, y0, y1 = box
        for wall in m.walls([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])[:3]:
            n = max(2, round(wall.length/3))
            step = wall.length/n
            for j in range(n):
                s = (j+.5)*step
                paint = room_window(PANE, *wall.pt(s, z))
                if paint.kind == window(PANE).kind:
                    wall.panel(s, z+.35, step-.3, tall, paint, .06)
                if m.detail:
                    wall.panel(j*step+.12, z, .22, tall+.4, FRAME, .1)
            if m.detail:
                wall.panel(wall.length/2, z+2.1, wall.length, .1, FRAME, .11)
    # Pergola: posts, edge beams and close-up slats.
    for y in (-8.2, 6.2):
        m.box(22, y, high-.4, 8.2, .35, .4, FRAME)
        m.box(25.8, y, low, .35, .35, high-.4-low, FRAME, top=False, bottom=False)
    m.box(25.8, -1, high-.4, .35, 14, .4, FRAME)
    slats = 14 if m.detail else 3
    for j in range(slats):
        m.box(18.4+7.1*(j+.5)/slats, -1, high-.25, .16, 14, .12, FRAME, bottom=False)

    # Surveyed 1983 plant block and core, with the newer lift overrun on top.
    m.box(-19.35, -1.68, deck, 10.1, 13.08, 112.2-deck, RED, top="a5a5a0", bottom=False)
    m.box(-12.4, -1.68, deck, 3.7, 13.08, 115-deck, metal("858b8d"), bottom=False)
    m.box(-4, 2.2, high, 5.9, 5.7, 120-high, metal("a9adac"), top="cfd0cb", bottom=False)
    for y in (-4.6, .8):
        m.column(-20.7, y, 112.2, 2.45, 1.9, metal("8d9597"), 16 if m.detail else 6, cap=False)
        m.column(-20.7, y, 114.1, 2.55, 1.1, standing_seam("bcc3c5"), 16 if m.detail else 6, upper=0)
    # City cooling-tower outlines. Heights and fans are schematic.
    for x, y, w, d in ((-22.35, -13.8, 12, 4.3), (-12, -13.35, 5.1, 5.2)):
        m.box(x, y, deck, w, d, 4.3, metal("a4abad"), top="8c9394", bottom=False)
        for j in range(3 if w > 6 else 1):
            m.column(x+(j-1)*3.9 if w > 6 else x, y, deck+4.3, 1.5, .45, FRAME,
                     12 if m.detail else 4, cap="59636a")
    # Terrace hedges and the planted seating bays along Pearl Street.
    beds = [(30.3, 0, .9, 33), (15, Y-1.5, 31, .9), (13, -Y+1.5, 34, .9)]
    if m.detail:
        beds += [(7, 13, 6, 3), (17, 13, 6, 3), (12.5, -14.2, 7, 5)]
        m.box(20, -14.6, deck, 7, 2.6, 1.9, metal("90989a"), bottom=False)
        m.box(2, -14.6, deck, 5, 3.6, 2.4, metal("7f878a"), bottom=False)
    for x, y, w, d in beds:
        m.box(x, y, deck, w, d, 1.05, PLANT, bottom=False)


def build(m):
    base(m)
    shaft(m)
    wing(m)
    crown(m)
