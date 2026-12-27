"""95 Wall Street. A bronze office slab of 1969, now apartments, under a hollow roof screen.

Local +X runs north-east along Water Street towards Wall Street.
"""
from art import edges, glass, window, metal, silvered

PLACE = dict(name="95 Wall Street", at=[-74.0075790, 40.7046934], angle=43.4,
             group="building", replace=[[0, 0, 12, 12]], detail=95,
             view=[0, 0, 55, 17.85, 43, 84])

# NYC footprint, reduced to its eight real corners.
W, E, S, N = -27.84, 37.21, -19.12, 16.07
PARTY, NOTCH, STEP, BACK = 17.78, 25.06, 4.52, -.49

ARCADE, PITCH, ROWS = 6.0, 3.88, 22
SCREEN = ARCADE + PITCH*ROWS       # 91.36, foot of the tall glass screen
FASCIA, TOP = 95.15, 96.9
LOW, MID = 87.5, 91.45             # apartment roofs and the plant floor

BRONZE = metal("6d5d52")
FIN = metal("85736a")
SPANDREL = "443d3b"
PANE = glass("62605d")
SHADE = glass("948672")
SKY = silvered("53687a")
FRAME = metal("bfc3c1")
GRAVEL = "c4b6a1"
PAVER = "a6a19b"
PLANT = metal("a7aaa8")
DARK = "3b3a3b"


def outline(d=0.):
    """The footprint moved inwards by d."""
    return [(W+d, S+d), (PARTY-d, S+d), (PARTY-d, STEP+d), (NOTCH+d, STEP+d),
            (NOTCH+d, BACK+d), (E-d, BACK+d), (E-d, N-d), (W+d, N-d)]


def rooms(side, row, bay):
    """Stable mix of lit, curtained and dark apartments. About one in seven is lit."""
    k = (side*7919 + row*104729 + bay*1299709) ^ 0x5bd1e
    k = ((k ^ (k >> 13))*0x5bd1e995) & 0xffffffff
    k = (k ^ (k >> 15)) % 100
    return "lit" if k < 14 else "shade" if k < 46 else None


def facade(m, side, wall, bays):
    length, step = wall.length, wall.length/bays
    mid = length/2
    wall.panel(mid, ARCADE, length, SCREEN-ARCADE, PANE, 0)
    wall.panel(mid, SCREEN, length, FASCIA-SCREEN, SKY, 0)
    for row in range(ROWS):
        z = ARCADE + row*PITCH
        wall.panel(mid, z, length, 1.28 if row else 1.6, SPANDREL, .07)
        # The uppermost row is a screen around the roof, so no one lives there.
        for bay in range(bays if row < ROWS-1 else 0):
            state = rooms(side, row, bay)
            if state == "lit":
                tone = ("9b7b58", "a68a66", "8b7059")[(row+bay) % 3]
                # A partly drawn blind leaves one of the three lights dark.
                w = step-.5 if (row*3+bay) % 4 else step*.5
                wall.panel((bay+.5)*step-(step-.5-w)/2, z+1.42, w, 2.3, window(tone), .09)
            elif state == "shade" and m.detail:
                wall.panel((bay+.5)*step, z+1.42, step-.5, 2.3, SHADE, .08)
    wall.panel(mid, SCREEN-.12, length, .34, BRONZE, .12)
    for j in range(1, bays):
        wall.box(j*step, ARCADE, .3, .38, FASCIA-ARCADE, FIN, .1, top=False)
    if m.detail:
        for bay in range(bays):
            for t in (.31, .69):
                wall.panel((bay+t)*step, ARCADE+1.3, .09, SCREEN-ARCADE-1.3, SPANDREL, .14)
        for row in range(ROWS-1):
            wall.panel(mid, ARCADE+row*PITCH+1.95, length, .09, SPANDREL, .13)


def street(m, side, a, b, bays, setback, near, far):
    """Bronze piers every second bay, with shops behind the arcade.

    The shop wall stops short of each outer corner by near and far metres.
    """
    wall = m.wall(a, b)
    step = wall.length/bays
    for j in range(2, bays, 2):
        wall.box(j*step, 0, .95, 1.5, ARCADE, BRONZE, -.75, top=False)
        if m.detail:
            for t in (-.24, .24):
                wall.panel(j*step+t, .25, .05, ARCADE-.4, SPANDREL, .03)
    for j in range(0, bays, 2):
        lo = max(j*step+.55, near+.3)
        hi = min((j+2)*step-.55, wall.length-far-.3)
        s, w, out = (lo+hi)/2, hi-lo, -setback
        if side == 1 and j == bays-2 or side == 2 and j in (4, 6):
            wall.panel(s, .1, w, 4.5, metal("4e4742"), .06+out)
            if m.detail:
                for k in range(1, 8):
                    wall.panel(s, .1+k*.56, w-.05, .06, "77695e", .1+out)
            continue
        shop = window("a39a89") if (j//2+side) % 3 else glass("65747a")
        wall.panel(s, .55, w, 3.9, shop, .06+out)
        if m.detail:
            wall.panel(s, .4, .1, 4.1, DARK, .11+out)
            wall.panel(s, 3.45, w, .1, DARK, .11+out)
            # Blank panel over each shop window.
            wall.panel(s, 4.62, w-.5, .8, "76706a", .09+out)


def deck(m, x0, y0, x1, y1, z, paint):
    m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), paint)


def block(m, x0, y0, x1, y1, z, top, paint, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, paint, top=cap, bottom=False)


def crown(m):
    """The parapet is a thin screen, stiffened inside by a white steel gantry."""
    ring, inner = outline(), outline(.75)
    m.prism(ring, FASCIA, TOP, metal("5f534c"), cap=False)
    m.cap(ring, TOP, metal("8a807a"), [inner])
    for a, b in edges(inner):
        m.quad((*b, LOW), (*a, LOW), (*a, TOP), (*b, TOP), "77726d")

    d, z, t = 2.75, 96.0, .22
    x0, x1, y0, y1 = W+d, E-d, S+d, N-d
    rails = [((x0, y0), (PARTY-.75, y0)), ((x0, y1), (x1, y1)),
             ((x0, y0), (x0, y1)), ((x1, BACK+.75), (x1, y1))]
    for (a, b), (c, e) in rails:
        m.box((a+c)/2, (b+e)/2, z, abs(c-a)+t, abs(e-b)+t, t, FRAME)
        if m.detail:
            m.box((a+c)/2, (b+e)/2, z-2.2, abs(c-a)+.12, abs(e-b)+.12, .13, FRAME)
    every = 1 if m.detail else 3
    span = d-.75
    for (a, b), (c, e) in rails:
        along_x = b == e
        n = round((abs(c-a)+abs(e-b))/3)
        for k in range(0, n+1, every):
            x, y = a+(c-a)*k/n, b+(e-b)*k/n
            if along_x:
                m.box(x, y+(-span/2 if y < 0 else span/2), z, .17, span, .17, FRAME, bottom=False)
            else:
                m.box(x+(-span/2 if x < 0 else span/2), y, z, span, .17, .17, FRAME, bottom=False)
            if m.detail and k % 2 == 0:
                foot = MID if -4.6 < x < 18.9 else LOW
                m.box(x, y, foot, .16, .16, z-foot, FRAME, top=False, bottom=False)
    if m.detail:
        for x, y, u, v in [(x0, y0, W+.75, S+.75), (x0, y1, W+.75, N-.75), (x1, y1, E-.75, N-.75)]:
            m.beam((x, y, z+.1), (u, v, z+.1), .09, FRAME, 4)
            m.beam((x, v, z+.1), (u, y, z+.1), .09, FRAME, 4)


def roof(m):
    a = outline(.75)
    x0, x1, y0, y1 = a[0][0], a[5][0], a[0][1], a[6][1]
    south, notch = a[1][0], a[3][0]
    step0, step1 = -4.5, 19.3
    deck(m, x0, y0, step0, y1, LOW, PAVER)
    # The raised plant floor turns the notch beside the neighbour.
    m.prism([(step0, y0), (south, y0), (south, a[2][1]), (step1, a[2][1]),
             (step1, y1), (step0, y1)], LOW, MID, "8d8279", cap=GRAVEL)
    m.cap([(step1, a[2][1]), a[3], a[4], a[5], a[6], (step1, y1)], LOW, PAVER)
    m.box(step0+.15, -4.5, MID, .3, 20, 1.15, "9a9087", bottom=False)

    # Cooling tower, its service frame, and two broad fans.
    if m.detail:
        for x in (-22.6, -6.4):
            for y in (-13.6, 8.6):
                m.box(x, y, LOW, .16, .16, 2.4, PLANT, bottom=False)
        for y in (-13.6, 8.6):
            m.box(-14.5, y, 89.75, 16.4, .16, .16, PLANT)
        for x in (-22.6, -6.4):
            m.box(x, -2.5, 89.75, .16, 22.2, .16, PLANT)
    block(m, -17.7, -9.3, -7.4, 5.6, LOW, 94.1, metal("9b9d9a"), "b4b1a8")
    if m.detail:
        for z in (88.6, 90.2, 91.8, 93.4):
            m.box(-12.55, -1.85, z, 10.5, 15.1, .3, metal("6f7371"), bottom=False)
    for y in (2.6, -6.05):
        n = 20 if m.detail else 10
        m.column(-12.6, y, 94.1, 2.75, 1.85, PLANT, n, cap=DARK)
        if m.detail:
            for k in range(4):
                m.box(-12.6, y, 95.96, 5.1, .32, .06, "858986", angle=k*.7854, bottom=False)
            m.column(-12.6, y, 95.96, .5, .16, FRAME, 8)

    # Small painted court beside the south-west screen, with plain markings only.
    deck(m, -23.2, -7, -19.3, 3, LOW+.09, "49689a")
    deck(m, -23.2, -11.6, -19.3, -7, LOW+.09, "a8523f")
    deck(m, -23.2, 3, -19.3, 7.6, LOW+.09, "a8523f")
    if m.detail:
        for y in (-11.6, -7, -2, 3, 7.6):
            m.box(-21.25, y, LOW+.1, 3.9, .1, .05, "d8d8d2", bottom=False)

    # Lift penthouse with its two upper housings.
    block(m, -.7, -8.0, 9.9, 4.3, MID, 95.45, "a4998d", GRAVEL)
    block(m, 5.7, -7.2, 8.6, .5, 95.45, 98.3, "b7b0a5", "d2cec5")
    block(m, .7, -3.9, 3.7, -.2, 95.45, 98.3, "9b948a", "c7c1b6")
    block(m, 13.0, -1.4, 16.6, 4.0, MID, 96.75, "a4998d", "bbb4a9")
    # Timber water tank.
    n = 18 if m.detail else 10
    m.column(13.95, -4.85, MID+1.1, 2.45, 4.35, "8f6f52", n, cap=False)
    m.column(13.95, -4.85, 96.9, 2.6, .75, "b18b65", n, upper=.12)
    for x in (-1.5, 1.5):
        m.box(13.95+x, -4.85, MID, .3, 3.6, 1.1, DARK, top=False, bottom=False)
    for x, y, w, d in [(-2.0, 9.6, 3.6, 2.1), (16.0, 9.6, 3.6, 2.1), (14.2, -13.2, 3.3, 2.1)]:
        m.box(x, y, MID, w, d, 1.5, PLANT, bottom=False)
        if m.detail:
            for t in (-.9, .9):
                m.column(x+t, y, MID+1.5, .62, .16, DARK, 10)

    # Residents' terrace at Wall Street.
    if m.detail:
        for x, y, w, d in [(21.0, 10.5, 1.0, 4.2), (24.6, 6.4, 4.2, 1.0), (32.0, 11.4, 4.0, 1.0)]:
            m.box(x, y, LOW, w, d, .6, "77695c", bottom=False)
            m.box(x, y, LOW+.6, w-.15, d-.15, .8, "647b4f", bottom=False)
        for x in (24.5, 28.5):
            m.box(x, 10, LOW, 1.9, .8, .45, "b9a88f", bottom=False)
        m.rail([(26.2, .6, 91.4), (32.2, 3.2, 91.4), (33.8, 8, 91.4)], .13, FRAME, 4)


def build(m):
    ring = outline()
    walls = m.walls(ring)
    # Front Street, party walls, Wall Street, Water Street, Gouverneur Lane.
    facade(m, 0, walls[0], 16)
    facade(m, 3, walls[5], 6)
    facade(m, 2, walls[6], 22)
    facade(m, 1, walls[7], 12)
    for i in (1, 2, 3, 4):
        w = walls[i]
        w.panel(w.length/2, 0, w.length, FASCIA, "554c47", 0)
        if m.detail:
            for k in range(1, round(w.length/3)):
                w.panel(k*w.length/round(w.length/3), 0, .08, FASCIA, DARK, .05)

    # Recessed ground floor. The upper building overhangs three sides.
    inset = {"front": 1.8, "water": 3.6, "lane": 1.8, "wall": 3.0}
    x0, x1 = W+inset["lane"], E-inset["wall"]
    y0, y1 = S+inset["front"], N-inset["water"]
    m.prism([(x0, y0), (PARTY, y0), (PARTY, STEP), (NOTCH, STEP), (NOTCH, BACK),
             (x1, BACK), (x1, y1), (x0, y1)], 0, ARCADE, "5a514b", cap=False)
    m.cap(ring[::-1], ARCADE, "5b524b")
    street(m, 0, ring[0], ring[1], 16, inset["front"], inset["lane"], 0)
    street(m, 3, ring[5], ring[6], 6, inset["wall"], 0, inset["water"])
    street(m, 2, ring[6], ring[7], 22, inset["water"], inset["wall"], inset["lane"])
    street(m, 1, ring[7], ring[0], 12, inset["lane"], inset["water"], inset["front"])
    for x, y in [(W, S), (W, N), (E, N)]:
        sx, sy = (1 if x < 0 else -1), (1 if y < 0 else -1)
        m.box(x+sx*.5, y+sy*.5, 0, 1.3, 1.3, FASCIA, BRONZE, top=False, bottom=False)

    # The blank pale panel over the Wall Street end of the arcade.
    m.box(E-7.5, N+.2, ARCADE-.15, 13, .5, 3.4, "b5a78f")
    m.box(E+.2, N-5, ARCADE-.15, .5, 8.6, 3.4, "b5a78f")
    # Blank blade sign near Gouverneur Lane.
    m.box(W+2.2, N+.75, 5.2, .35, 1.2, 5.6, "57504b")
    if m.detail:
        for x in (-20, -8, 4, 16, 28):
            m.light(x, N-1.7, 5.4, 6, "ffd7a4", False)
        for y in (-12, 0):
            m.light(W+.9, y, 5.4, 5, "ffd7a4", False)

    crown(m)
    roof(m)
