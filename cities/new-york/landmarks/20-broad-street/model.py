"""20 Broad Street, the former Stock Exchange annex between Broad and New streets.

Local +Y runs up Broad Street. Survey terraces wrap two wings that step back
separately from New Street, Exchange Place and Broad Street.
"""
from art import brick, glass, metal, pavers, room_window, turf, window

PLACE = dict(name="20 Broad Street", at=[-74.01146129, 40.70662673], angle=-26.1,
             group="building", detail=90, replace=[[0, 0, 6, 6]],
             anchor=[5, -1, 119], view=[1, 0, 76, 18.0, 47, -118])

PANEL = metal("c3c9cb")
PIER = brick("6e6c6d")
PARTY = brick("6b6b6e")
FIN = metal("dadddd")
COPING = metal("a6aaab")
PANE = glass("41525d")
INK = metal("35383c")
FASCIA = "dcdad4"
ROOF = "85878a"
DECK = pavers("cbbfa9")

BASE = 7.7
SITE = [(-21.7, -17.9), (23.2, -20.6), (23.2, 15.5), (.5, 17), (.7, 21.9), (-22.5, 21.4)]
NORTH = [(.5, 17), (.7, 21.9)]
# Top, storeys, outline. Each outline starts at the southwest corner.
TIERS = [
    (45.3, 11, SITE),
    (56.4, 3, [(-19.8, -15.7), (-6.7, -16.6), (-6.9, -18.8), (23.2, -20.6),
               (23.2, 15.5), *NORTH, (-20.7, 21.44)]),
    (62.9, 2, [(-18.2, -14), (-6.6, -14.9), (-6.9, -18.8), (23.2, -20.6),
               (23.2, 15.5), *NORTH, (-18.8, 21.48)]),
    (69.6, 2, [(-16.3, -12.5), (-6.5, -13.2), (-6.8, -17.6), (22, -19.7),
               (22.2, 15.57), *NORTH, (-17.2, 21.51)]),
    (76.7, 2, [(-14.7, -10.9), (-6.4, -11.5), (-6.7, -15.9), (20.4, -17.8),
               (20.4, 14.7), (15, 15.1), (15, 16.04), *NORTH, (-15.5, 21.55)]),
    (83.7, 2, [(-13.1, -8.9), (-6.2, -9.3), (-6.5, -14.3), (18.7, -16),
               (18.6, 2.2), (20.4, 2.1), (20.4, 14.7), (15, 15.1), (15, 16.04),
               *NORTH, (-13.8, 21.59)]),
    (90.7, 2, [(-11.6, -7.4), (-6.1, -7.8), (-6.4, -12.4), (16.9, -14.2),
               (17, 7), (14.8, 7.1), (15, 16.04), *NORTH, (-12, 21.63)]),
    (97.4, 2, [(-9.7, -5.8), (-6, -6.1), (-6.3, -10.7), (15.2, -12.2),
               (15, 16.04), *NORTH, (-10.3, 21.66)]),
    (106.9, 3, [(-7.4, -3.6), (-3.7, -3.9), (-4, -8.7), (10.6, -9.7),
                (12, 7.1), (14.8, 7.1), (15, 16.04), *NORTH, (-7.7, 21.72)]),
]


def bays(w):
    """Clip one fixed column grid to a wall, so piers line up between terraces."""
    south = abs(w.cs) > abs(w.sn)
    start, sign = (w.a[0], w.cs) if south else (w.a[1], w.sn)
    first, pitch = (-21.7, 6.41) if south else (-20.6, 6.02)
    lines = sorted((first + pitch*i - start) / sign for i in range(-1, 9))
    for a, b in zip(lines, lines[1:]):
        a, b = max(a + .52, .55), min(b - .52, w.length - .55)
        if b - a > .9:
            yield a, b


def street_wall(w, z, top, floors):
    m = w.model
    rise = (top - z) / floors
    openings = list(bays(w))
    # One glass band per storey runs behind the proud piers.
    for j in range(floors):
        sill = z + rise*j + 1.12
        w.panel(w.length/2, sill, w.length-.3, 1.84, PANE, .05)
        if m.detail:
            w.panel(w.length/2, sill+.5, w.length-.3, .08, INK, .12)
    edge = 0
    for a, b in openings + [(w.length, w.length)]:
        if m.detail:
            if a - edge > .1:
                w.box((a+edge)/2, z, a-edge, .3, top-z, PIER, .05)
        else:
            w.panel((a+edge)/2, z, a-edge, top-z, PIER, .1)
        edge = b
    for a, b in openings:
        n = max(1, round((b-a) / 1.22))
        step = (b-a) / n
        for j in range(floors):
            sill = z + rise*j + 1.12
            for i in range(n):
                s = a + (i+.5)*step
                paint = room_window("5b6b74", *w.pt(s, sill))
                if paint.kind == 67:
                    w.panel(s, sill, step-.1, 1.84, paint, .09)
        if m.detail:
            for i in range(1, n):
                s = a + i*step
                w.panel(s, z, .12, top-z, FIN, .15)


def party_wall(w, z, top, floors):
    """Plain brick towards the Exchange, with one bathroom-sized pane by each end."""
    w.panel(w.length/2, z, w.length, top-z, PARTY, .04)
    if top < 50 or w.length < 8:
        return
    rise = (top - z) / floors
    for j in range(floors):
        for s in (2.1, w.length-2.1):
            h = z + rise*j + 1.05
            w.panel(s, h, 1.25, 1.75, room_window("6c7f8b", *w.pt(s, h)), .09)


def continues(w, others):
    """Whether the storey above carries on in the same wall plane."""
    x, y = w.xy(w.length/2)
    for o in others:
        s = (x-o.a[0])*o.cs + (y-o.a[1])*o.sn
        out = (x-o.a[0])*o.sn - (y-o.a[1])*o.cs
        if -.1 < s < o.length+.1 and abs(out) < .3 and w.cs*o.cs + w.sn*o.sn > .9:
            return True
    return False


def ground_floor(m):
    m.prism(SITE, -1.2, BASE, FASCIA, cap=False)
    for side, w in enumerate(m.walls(SITE)):
        if side in (2, 3, 4):
            w.panel(w.length/2, 0, w.length, BASE, PARTY, .04)
            continue
        for k, (a, b) in enumerate(bays(w)):
            entry = side == 1 and k == 3
            s, width = (a+b)/2, b-a
            w.panel(s, .25, width, 5.05, INK, .06)
            n = 3 if width > 3 else 1
            for i in range(n):
                shop = entry or (side*5 + k*7 + i*3) % 11 < 4
                w.panel(a+(i+.5)*width/n, .4, width/n-.18, 4.7,
                        window("7c7466") if shop else PANE, .1)
            if m.detail:
                w.box(b+.5, 0, .85, .24, 5.4, PIER, .08)
                w.panel(s, 3.7, width, .12, INK, .15)
        if m.detail:
            w.box(w.length/2, 5.45, w.length, .5, .28, INK, .1)
            w.box(w.length/2, BASE-.25, w.length, .4, .25, FIN, .1)
        if side == 1:
            w.box(21.1, 4.3, 6.2, 2.4, .42, metal("55504a"), 1.2)


def parapet(m, ring, z, h, paint, skip=()):
    for i, w in enumerate(m.walls(ring)):
        if i not in skip and w.length > .6:
            w.box(w.length/2, z, w.length, .3, h, paint, -.16)


def rooftop(m):
    z = 106.9
    # Glazed upper lounge below the terrace added in the residential conversion.
    lounge = [(1, -8.5), (9.4, -9.1), (10.1, 6.6), (1.7, 7.1)]
    m.prism(lounge, z, 115.6, metal("565c62"), cap=DECK)
    for side, w in enumerate(m.walls(lounge)):
        n = 3 if side in (0, 2) else 5
        pitch = w.length/n
        for j in range(2):
            for i in range(n):
                s, h = (i+.5)*pitch, z + 1.2 + j*3.9
                w.panel(s, h, pitch-.45, 2.5, room_window("5f7482", *w.pt(s, h)), .06)
    parapet(m, lounge, 115.6, 1.1, metal("6d7175"))
    m.box(3.2, 4.4, 115.6, 2.8, 4, 2.8, metal("a2a5a4"), bottom=False)
    m.box(6.5, 5, 115.6, 3.2, 2.5, 1.7, metal("858b8e"), bottom=False)

    # Elevator and plant block beside the Stock Exchange.
    plant = [(.7, 10.3), (10.8, 9.6), (11, 16.1), (.6, 16.8)]
    m.prism(plant, z, 112.8, PARTY, cap=ROOF)
    parapet(m, plant, 112.8, .7, metal("77797b"))
    m.box(7.7, 12.9, 112.8, 4.9, 4.2, 3.1, metal("b2b6b6"), bottom=False)
    m.box(2.6, 13.6, 112.8, 2.2, 3.7, 1.8, metal("8e9293"), bottom=False)

    # Small lawn at the northeast corner.
    lawn = [(11.4, 7.5), (14.5, 7.4), (14.7, 15.6), (11.5, 15.8)]
    m.prism(lawn, z, 107.6, "8d8b84", cap=turf("56793f"))
    m.box(14.8, 11.5, z, .3, 8.8, 1.9, PARTY, bottom=False)

    # Paired cooling cells on the northwest wing.
    m.box(-3.6, 15.6, z+.7, 4.7, 8.6, 3.2, metal("b7bcbd"))
    for y in (13.5, 17.7):
        m.column(-3.6, y, z+3.9, 1.72, .65, metal("cdd1d1"), 14, cap=INK)
    if m.detail:
        for y in (13.5, 17.7):
            for a in (0, 1.05, 2.1):
                m.box(-3.6, y, z+4.58, 3, .26, .05, metal("8d9394"), a, bottom=False)
        for x in (-5.5, -1.7):
            for y in (11.8, 19.4):
                m.box(x, y, z, .3, .3, .7, INK, top=False, bottom=False)
        for i in range(4):
            m.box(5.7, 11.4+i, 115.9, .5, .45, .12, INK, bottom=False)
            m.box(7.9-i*.05, -6.8+i*1.35, 115.6, 1.7, .62, .35, "777b7e", bottom=False)
        for x, y in ((3, -5.8), (3.2, -2.7), (5.2, .4)):
            m.box(x, y, 115.6, 1.6, .6, .55, "6d6250", bottom=False)
            m.box(x, y, 116.15, 1.4, .42, .3, "617a4d", bottom=False)


def build(m):
    ground_floor(m)
    z = BASE
    for level, (top, floors, ring) in enumerate(TIERS):
        above = TIERS[level+1][2] if level+1 < len(TIERS) else None
        m.prism(ring, z, top, PANEL, cap=ROOF)
        for w in m.walls(ring):
            if w.cs < -.7:
                party_wall(w, z, top, floors)
            elif w.length > 2.6 and not (w.sn > .7 and w.a[0] < 1 and w.a[1] > 16):
                street_wall(w, z, top, floors)
            else:
                w.panel(w.length/2, z, w.length, top-z, PIER, .04)
            if m.detail and w.length > 1.5 and not (above and continues(w, m.walls(above))):
                w.box(w.length/2, top, w.length, .3, .5, COPING, -.17)
        z = top
    rooftop(m)
