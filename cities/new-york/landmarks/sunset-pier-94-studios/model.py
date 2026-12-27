"""Sunset Pier 94 Studios: a long pier shed behind a tall shoreline headhouse.

Local x runs along the pier toward Manhattan, y upriver along the shore.
Heights are above local ground. The survey outline sets the plan. Sign panels
and banner frames stay blank.
"""
from math import hypot
from art import glass, metal, pavers, room_window, standing_seam, washed, window

PLACE = dict(name="Sunset Pier 94 Studios", at=[-73.9965, 40.7698], angle=-29,
             group="attraction", view=[-70, -22, 6, 17.45, 61, 80], detail=150,
             anchor=[45, -20, 21],
             replace=[[(-214.6, -34.8), (14.2, -35.3), (14.2, -126.1), (68, -126.1),
                       (68, 52.2), (14.1, 52.2), (14.1, 3.8), (-214.6, 4.2)]],
             pierCut=[[(-224, -40.6), (13.2, -40.6), (13.2, 7.6), (-224, 7.6)]])

# Pier deck, raised studio floor, eaves and ridge.
D = 1.4
FLOOR = D+2.44
EAVE = D+8.6
RIDGE = D+14.1
HIGH = 18.3                  # surveyed roof height
LOW = HIGH-1.07              # lower roof is 3 ft 6 in down

W, E = -214.1, 14.5          # ends of the shed
S, N = -34.4, 3.5            # sides of the shed
MID = (S+N)/2
PORCH = W+9.4                # set-back glass wall
BAY = (E-PORCH)/36
WELL = (PORCH+15*BAY, PORCH+17*BAY)
NOTCH = 7.2                  # half width of the open roof well

ROOF = standing_seam("a6aeb2")
RIB = standing_seam("5d6469")
RIDGE_CAP = "b9c0c3"
STEEL = metal("d4d8d8")
TRUSS = washed("dfe2e0")
SOFFIT = "8b9296"
DARK = metal("41484d")
MULLION = metal("4a5257")
BAND = "e4e5e1"
BLUE = ("27418a", "2a4f97", "2b6099", "2f6f95", "3a7c94")
DECK = pavers("cfcac0")
FASCIA = "b3aea4"
PILE = "7d776d"
SHADE = "3f484c"
PRECAST = "f3f2ed"
FLUTE = "f8f7f3"
CREASE = "d2d2cd"
JOINT = "d6d6d1"
PLINTH = "8f9190"
MEMBRANE = "d9dad6"
PLANT = "b4babc"
PANE = "6d8b96"
BLANK = "c7ced1"
YARD = pavers("dedad2")
WOOD = "b08d63"


def roof(y):
    return RIDGE-(RIDGE-EAVE)*abs(y-MID)/(N-MID)


def panes(m, wall, s, z, w, h, n, paint):
    """One window group, with dark bars up close."""
    wall.panel(s, z, w, h, paint, .06)
    if m.detail:
        for i in range(1, n):
            wall.panel(s-w/2+w*i/n, z, .12, h, MULLION, .1)
        wall.panel(s, z+h*.62, w, .1, MULLION, .1)


def pier(m):
    edge = [(-216.9, -39.1), (E, -39.1), (E, 6.7), (-217.9, 6.7), (-220.6, 5), (-221.7, 2),
            (-221.6, -35), (-220.4, -37.6)]
    m.prism(edge, D-.75, D, FASCIA, cap=DECK)
    inner = [(-215.8, -37.6), (E, -37.6), (E, 5.2), (-217, 5.2), (-220, 1.6), (-220, -34.6)]
    m.sides(inner, -1.2, inner, D-.75, SHADE)
    if not m.detail:
        return
    for i in range(58):
        x = -214+i*3.95
        for y in (-38.5, 6.1):
            m.box(x, y, -1.2, 1.05, .9, D+.45, PILE, top=False, bottom=False)
    for i in range(12):
        m.box(-221, -33.6+i*3.2, -1.2, .9, 1.05, D+.45, PILE, top=False, bottom=False)
    # Park railing around the public walkway, with benches on the north side.
    path = [(E-1, 6.3), (-217.7, 6.3), (-220.2, 4.7), (-221.3, 1.9), (-221.2, -34.8),
            (-220.1, -37.3), (-216.7, -38.7), (E-1, -38.7)]
    for a, b in zip(path, path[1:]):
        length = hypot(b[0]-a[0], b[1]-a[1])
        n = max(1, round(length/4.3))
        for i in range(n):
            t = i/n
            m.box(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, D, .16, .16, 1.08, STEEL,
                  top=False, bottom=False)
        m.beam((*a, D+1.1), (*b, D+1.1), .07, STEEL, 3)
        for z in (.45, .78):
            m.wire((*a, D+z), (*b, D+z), .03, "aeb6b8")
    for i in range(19):
        x = PORCH+4+i*BAY
        m.box(x, 4.35, D+.4, 2.4, .55, .1, WOOD, bottom=False)
        m.box(x, 4.35, D, 1.9, .3, .4, DARK, top=False, bottom=False)
    for i in range(5):
        m.box(-217.4, -30+i*7.2, D+.36, .6, 2.6, .12, WOOD, bottom=False)


def shed(m):
    a, b = WELL
    # Ribbed upper wall over a pale floor band and recessed blue panels.
    for wall in (m.wall((PORCH, S), (E, S)), m.wall((E, N), (PORCH, N))):
        north = wall.a[1] > MID
        wall.panel(wall.length/2, D, wall.length, FLOOR-D+.05, BAND, 0)
        wall.panel(wall.length/2, FLOOR+.05, wall.length, EAVE-FLOOR-.05, RIB, 0)
        for i in range(36):
            k = 35-i if north else i             # bays from the west end
            s = (i+.5)*BAY
            if not (28 <= k <= 29 and not north):
                shade = BLUE[0] if k < 1 or k > 27 else BLUE[1] if k > 22 else BLUE[2] if k > 15 else BLUE[3] if k > 7 else BLUE[4]
                wall.panel(s, D+.25, BAY-.95, 1.72, shade, .05)
            if 1 <= k < 27:
                x, y = wall.xy(s)
                if m.detail:
                    wall.panel(s, FLOOR+.5, BAY-.9, .15, STEEL, .1)
                panes(m, wall, s, FLOOR+.65, BAY-1.1, 2.1, 4, room_window(PANE, x, y, FLOOR))
        if m.detail:
            wall.panel(wall.length/2, FLOOR-.12, wall.length, .16, STEEL, .09)
            wall.panel(wall.length/2, EAVE-.3, wall.length, .3, DARK, .09)
    # Two roof slopes, cut back around the open equipment well.
    for sign in (-1, 1):
        def flip(*p):
            return p if sign < 0 else p[::-1]
        out = MID+sign*(N-MID+.35)
        low = roof(out)
        cut = MID+sign*NOTCH
        for x0, x1, y1 in ((W-.3, a, MID), (a, b, cut), (b, E, MID)):
            m.quad(*flip((x0, out, low), (x1, out, low), (x1, y1, roof(y1)), (x0, y1, roof(y1))), ROOF)
        # Side of the well and the thin eave edge.
        m.quad(*flip((a, cut, roof(cut)), (b, cut, roof(cut)), (b, cut, D+9.6), (a, cut, D+9.6)), DARK)
        m.quad(*flip((W-.3, out, low-.32), (E, out, low-.32), (E, out, low), (W-.3, out, low)), STEEL)
    m.box((a+b)/2, MID, D+9.5, b-a, 2*NOTCH, .1, "70777a", bottom=False)
    for x, turn in ((a, 1), (b, -1)):
        p = [(x, MID-NOTCH, D+9.6), (x, MID+NOTCH, D+9.6), (x, MID+NOTCH, roof(MID+NOTCH)),
             (x, MID, RIDGE), (x, MID-NOTCH, roof(MID-NOTCH))]
        if turn < 0:
            p = p[::-1]
        for i in range(1, 4):
            m.tri(p[0], p[i], p[i+1], DARK)
    for i in range(4):
        m.box(a+1.9+i*2.8, MID+(-1)**i*2.6, D+9.6, 2.1, 4.2, 1.9, PLANT, bottom=False)
    if m.detail:
        # Old roof frame carried across the opening.
        for x in (a+BAY*2/3, b-BAY*2/3):
            for sign in (-1, 1):
                m.beam((x, MID, RIDGE-.15), (x, MID+sign*NOTCH, roof(MID+NOTCH)-.15), .16, "6f5a50", 4)
        for y in (MID-3.6, MID, MID+3.6):
            m.beam((a, y, roof(y)-.15), (b, y, roof(y)-.15), .13, "6f5a50", 4)
        for x0, x1 in ((W-.3, a), (b, E)):
            m.box((x0+x1)/2, MID, RIDGE-.08, x1-x0, .7, .16, RIDGE_CAP, bottom=False)
    # Low plant platform on the south slope.
    x = PORCH+28.9*BAY
    m.box(x, S+3.7, EAVE-.2, 10.6, 7.2, 2.7, PLANT, top=ROOF, bottom=False)
    if m.detail:
        for i in range(5):
            m.box(x-4+i*2, S+.05, EAVE+.2, 1.4, .12, 1.7, DARK, bottom=False)


def porch(m):
    """Open west end: balcony, glass wall and the old arched truss."""
    x = W+.35
    m.box((W+PORCH)/2+2.3, MID, D, PORCH-W-4.6, N-S, FLOOR-D, BAND, top="80868a", bottom=False)
    front = W+4.6
    wall = m.wall((front, N), (front, S))
    for i in range(6):
        wall.panel((i+.5)*wall.length/6, D+.25, wall.length/6-.8, 1.72, BLUE[0], .06)
    # Glazing under the roof, in bays. The gable above follows the roof.
    back = m.wall((PORCH, N), (PORCH, S))
    top = D+8.2
    back.panel(back.length/2, FLOOR, back.length, top-FLOOR, DARK, 0)
    m.tri((PORCH, N, top), (PORCH, S, top), (PORCH, MID, RIDGE-.3), DARK)
    n = 9
    for i in range(n):
        s = (i+.5)*back.length/n
        px, py = back.xy(s)
        for r, (z, h) in enumerate(((FLOOR+.15, 2.65), (FLOOR+2.95, 2.7))):
            # Five of the eighteen lounge panes are lit.
            lit = (i, r) in ((1, 0), (2, 0), (5, 0), (7, 0), (4, 1))
            back.panel(s, z, back.length/n-.28, h, window("74919a") if lit else glass("668590"), .06)
        if m.detail:
            back.panel(s, FLOOR+.15, .1, 5.5, MULLION, .1)
    # Underside of the overhang.
    for sign in (-1, 1):
        q = [(W-.3, MID, RIDGE-.12), (PORCH, MID, RIDGE-.12),
             (PORCH, MID+sign*18.9, EAVE-.12), (W-.3, MID+sign*18.9, EAVE-.12)]
        m.quad(*(q if sign < 0 else q[::-1]), SOFFIT)
    # Corner columns, roof edge and truss.
    for y in (S+.35, N-.35):
        m.box(x, y, D, .55, .55, EAVE-D-.1, STEEL, top=False, bottom=False)
        m.beam((x, y, D+6.6), (PORCH, y, D+6.6), .17, STEEL, 4)
    for sign in (-1, 1):
        e = MID+sign*(N-MID+.35)
        q = [(W-.34, MID, RIDGE), (W-.34, e, EAVE), (W-.34, e, EAVE-.6), (W-.34, MID, RIDGE-.6)]
        m.quad(*(q if sign > 0 else q[::-1]), TRUSS)
    count = 14 if m.detail else 8
    half = N-.35-MID

    def chord(t):
        y = MID+t*half
        rise = 1-min(1, max(0, (abs(t)-.42)/.58))
        return (x, y, D+6.5+2.75*rise)

    def upper(t):
        return (x, MID+t*half, roof(MID+t*half)-.5)
    ts = [2*i/count-1 for i in range(count+1)]
    size = 4 if m.detail else 3
    for t, u in zip(ts, ts[1:]):
        m.beam(chord(t), chord(u), .17, TRUSS, size)
        m.beam(chord(t), upper(t), .1, TRUSS, 3)
        m.beam(upper(t), chord(u), .1, TRUSS, 3) if t < 0 else m.beam(chord(t), upper(u), .1, TRUSS, 3)
    if m.detail:
        # Balcony guard.
        m.beam((front+.2, S, FLOOR+1.1), (front+.2, N, FLOOR+1.1), .05, STEEL, 3)
        for i in range(13):
            m.box(front+.2, S+.2+i*(N-S-.4)/12, FLOOR, .07, .07, 1.1, STEEL, top=False, bottom=False)


def block(m, x0, y0, x1, y1, z, top, paint=PRECAST, lip=.55):
    """A flat roof behind a parapet."""
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    inner = [(x0+.4, y0+.4), (x1-.4, y0+.4), (x1-.4, y1-.4), (x0+.4, y1-.4)]
    m.sides(ring, z, ring, top, paint)
    m.cap(ring, top, FLUTE, [inner[::-1]])
    m.sides(inner[::-1], top-lip, inner[::-1], top, JOINT)
    m.cap(inner, top-lip, MEMBRANE)


def joints(m, wall, z0, z1, pitch, levels=()):
    if not m.detail:
        return
    n = round(wall.length/pitch)
    for i in range(1, n):
        wall.panel(wall.length*i/n, z0, .11, z1-z0, JOINT, .04)
    for z in levels:
        wall.panel(wall.length/2, z, wall.length, .13, CREASE, .05)


def flutes(m, wall, z0, z1, pitch):
    """Shallow pleats that catch the light like ribbed precast."""
    if not m.detail:
        pitch *= 3
    n = round(wall.length/pitch)
    w = wall.length/n
    for i in range(n):
        s = i*w
        p, q, r = (s+.04, .02), (s+w*.55, .26), (s+w*.8, .02)
        m.quad(wall.pt(p[0], z0, p[1]), wall.pt(q[0], z0, q[1]), wall.pt(q[0], z1, q[1]), wall.pt(p[0], z1, p[1]), FLUTE)
        m.quad(wall.pt(q[0], z0, q[1]), wall.pt(r[0], z0, r[1]), wall.pt(r[0], z1, r[1]), wall.pt(q[0], z1, q[1]), CREASE)


def headhouse(m):
    base = 1.45
    level = D+8.85
    west, east = E, 67.7
    # Parking level behind a dark base, then the pale walls.
    for x0, y0, x1, y1 in ((west, -126.4, 55.6, -70), (west, -70, east-.5, 3), (26, 3, 61.6, 43)):
        m.box((x0+x1)/2, (y0+y1)/2, 0, x1-x0-.5, y1-y0-.1, base, PLINTH, top=False, bottom=False)
    block(m, west, -126.5, 26, 3.5, base, LOW)            # river side support wing
    block(m, 26, -126.5, 55.8, -70, base, LOW)            # south stage and workshop
    block(m, 26, -70, east, -34, base, LOW)
    block(m, 26, -34, east, -6.5, base, HIGH)
    block(m, 26, -6.5, 58.5, 3.5, base, LOW)
    block(m, 26, 3.5, 61.6, 43.2, base, HIGH, FLUTE)      # north stage
    river = m.wall((west, 3.5), (west, -126.5))
    joints(m, river, base, LOW, 4.6, [level])
    south = m.wall((west, -126.5), (55.8, -126.5))
    joints(m, south, base, LOW, 4.6, [level])
    road = m.wall((east, -70), (east, -34))
    joints(m, road, base, LOW, 4.6, [level])
    dock = m.wall((55.8, -126.5), (55.8, -70))
    joints(m, dock, base, LOW, 4.6, [level])
    joints(m, m.wall((55.8, -70), (east, -70)), base, LOW, 4.6, [level])
    joints(m, m.wall((26, 3.5), (west, 3.5)), base, LOW, 3.8, [level])
    media = m.wall((east, -34), (east, -6.5))
    joints(m, media, base, HIGH, 4.6)
    for wall in (m.wall((61.6, 3.5), (61.6, 43.2)), m.wall((61.6, 43.2), (26, 43.2)), m.wall((26, 43.2), (26, 3.5))):
        flutes(m, wall, base, HIGH-.25, 1.32)
        if m.detail:
            wall.panel(wall.length/2, level, wall.length, .12, CREASE, .28)
    # Loading dock south of the tall stages.
    m.box(62, -98.2, 0, 12.4, 56.4, .75, YARD, bottom=False)
    m.box(65.3, 27.4, 0, 7.6, 48, 1.45, YARD, bottom=False)
    m.box(68.3, -33.4, 0, 1.6, 73.2, 1.1, YARD, bottom=False)
    m.box(57, -84, 5.6, 2.6, 24, .35, DARK)
    for i in range(4):
        dock.panel(28.8+i*6, 1.5, 4.2, 3.9, "9aa1a3", .06)
        if m.detail:
            for k in range(3):
                dock.panel(28.8+i*6, 2.4+k*.95, 4.2, .07, CREASE, .1)
    # Doors and low windows on the river side.
    for i in range(9):
        s = 43+i*6.4
        x, y = river.xy(s)
        panes(m, river, s, 3.1, 4, 1.7, 3, room_window(PANE, x, y, 3))
    river.panel(70, .25, 118, .95, SHADE, -.2)
    # Four blank banner frames on the avenue front.
    f0, f1, z0, z1 = 1.2, 26.4, 7.4, HIGH+.25
    step = (f1-f0)/4
    for i in range(4):
        media.panel(f0+(i+.5)*step, z0+.75, step-1.5, z1-z0-1.9, BLANK, .5)
    for i in range(5):
        media.box(f0+i*step, z0, .42, .85, z1-z0, DARK, .42)
    for z in (z0, z1-.36):
        media.box((f0+f1)/2, z, f1-f0+.4, 1.15, .36, DARK, .56)
    # Glazed entrance tower with a blank panel over the curtain wall.
    x0, x1, y0, y1 = 58.5, 68.3, -6.5, 3.4
    top = HIGH+.35
    m.box((x0+x1)/2, (y0+y1)/2, 0, x1-x0, y1-y0, top, MULLION, bottom=False, top=MEMBRANE)
    for wall, cols, blank in ((m.wall((x1, y0), (x1, y1)), 6, BLANK), (m.wall((x1, y1), (x0, y1)), 4, "7e878c")):
        wall.panel(wall.length/2, 14.2, wall.length-.9, 3.6, blank, .06)
        w = (wall.length-.9)/cols
        for c in range(cols):
            for r in range(6):
                s, z = .45+(c+.5)*w, .8+r*2.18
                px, py = wall.xy(s)
                on = (c*3+r*5) % 7 == 1 or (r == 0 and c in (1, 2))
                wall.panel(s, z, w-.14, 2.04, window("7f9fa6") if on else glass("6f929c"), .06)
        for s in (.2, wall.length-.2):
            wall.box(s, 0, .4, .4, top, DARK, .1)
        wall.box(wall.length/2, 13.85, wall.length, .35, .3, DARK, .1)
    m.box(63.6, 4.6, 3.6, 7.2, 2.4, .5, BAND)
    # Low community room, river terrace and its open pergola.
    m.box(45, 47.6, 0, 30, 7.6, 4.7, metal("9ba2a4"), top=MEMBRANE, bottom=False)
    room = m.wall((60, 51.4), (30, 51.4))
    for i in range(5):
        px, py = room.xy(12+i*3.5)
        room.panel(12+i*3.5, .5, 3.2, 3.3, room_window("7e9394", px, py, 1), .06)
    if m.detail:
        for i in range(5):
            room.panel(5.2, .6+i*.8, 9, .08, MULLION, .06)
    m.box(21, 11, 0, 9.4, 13, 7.4, PRECAST, top=MEMBRANE, bottom=False)
    m.box(21.4, 34, 0, 8.4, 32, 1.15, WOOD, bottom=False)
    for y in (19.6, 29.3, 39, 48.7):
        for x in (17.6, 25.3):
            m.box(x, y, .35, .28, .28, 4.4, DARK, top=False, bottom=False)
        m.box(21.4, y, 4.75, 8.2, .26, .32, DARK)
    for i in range(8 if m.detail else 4):
        m.box(17.6+i*7.7/(7 if m.detail else 3), 34.2, 5.07, .16, 29.6, .16, DARK, bottom=False)
    # Rooftop plant seen above the parapets.
    units = [(20, -112, LOW), (20, -92, LOW), (20, -72, LOW), (20, -52, LOW), (20, -24, LOW),
             (36, -112, LOW), (47, -96, LOW), (36, -82, LOW), (40, -58, LOW), (55, -48, LOW),
             (38, -21, HIGH), (54, -21, HIGH), (37, 17, HIGH), (50, 30, HIGH)]
    for x, y, z in units:
        m.box(x, y, z-.55, 3.4, 5.6, 1.5, PLANT, bottom=False)
        if m.detail:
            m.box(x, y-1.2, z+.95, 1.9, 1.9, .14, DARK, bottom=False)
    m.box(60, -30.5, HIGH-.55, 4.6, 4.2, 1.1, PRECAST, bottom=False)


def build(m):
    pier(m)
    shed(m)
    porch(m)
    headhouse(m)
    # Lamps under the porch and along the public walkway.
    for y in (-28, -15.5, -3):
        m.light(W+5, y, D+5.6, 7, "ffd9a0")
    for i in range(8):
        m.light(PORCH+8+i*27, 5, D+1, 3.2, "ffcf94")
