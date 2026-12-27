"""60 Broad Street, between Broad, Beaver and New streets.

Local origin is the survey's representative point. Rings run counterclockwise.
"""
from art import brick, glass, metal, room_window, warm, window

PLACE = dict(name="60 Broad Street", at=[-74.0119943, 40.7053433], angle=0,
             group="tower", detail=70, replace=[[0, 0, 7, 7]],
             anchor=[4, 12, 151.8], view=[2, -2, 58, 17.65, 49, -19])

# City footprint. The low New Street wing is split off along a survey roof edge.
MAIN = [(-28.4, -29.2), (29.9, -32.2), (35.9, 32.7), (3.1, 32.2),
        (-.7, 32.1), (-20.9, 34.9), (-26, 20.2)]
WING = [(-28.4, -29.2), (-26, 20.2), (-41.2, -21.2), (-41.5, -28.5)]
# Survey terraces: base, top, office floors, ring, blank party walls by edge.
TIERS = [
    (39, 54.6, 4, [(-28.2, -25.8), (6.8, -27.5), (7.3, -17.1), (10.9, -17.3),
                   (11.5, -4.1), (25.7, -4.8), (27.4, 32.5), (-.6, 32.1),
                   (-19.6, 34.7), (-20.1, 9.9), (-26.6, 10.2)], (6, 7)),
    (54.6, 69.2, 4, [(-28.1, -22.4), (3.8, -23.9), (4.1, -16.9), (10.9, -17.3),
                     (11.5, -4.1), (25.7, -4.8), (27.4, 32.5), (-.6, 32.1),
                     (-13, 33.9), (-14.3, 9.5), (-26.6, 10.2)], (6, 7)),
    (69.2, 98.1, 8, [(-15.6, -16), (10.9, -17.3), (11.5, -4.1), (18.6, -4.5),
                     (20.1, 27.8), (13, 28.4), (13.2, 32.4), (-.6, 32.1),
                     (-13, 33.9)], (5, 6, 7)),
]
TOWER = [(-12.1, -3), (18.6, -4.5), (20.1, 27.8), (-10, 30.4)]
INNER = [(-11.4, -2.4), (18, -3.8), (19.4, 27.2), (-9.4, 29.7)]
HOUSE = [(-7.9, 5.2), (5.3, 4.4), (5.8, 13.7), (-7.7, 14.5)]

STREET = 6.6
DARK = metal("2b2d33")
STEEL = metal("9da5ac")
SASH = metal("7d858c")
PANE = glass("6d8494")
ROOM = "8c999e"
GRAVEL = "b9a78a"
PALE = "c9c8c0"
TAR = "505256"
LOT = brick("77736d")


def turns_out(ring, i):
    a, b, c = ring[i-1], ring[i], ring[(i+1) % len(ring)]
    return (b[0]-a[0])*(c[1]-b[1]) > (b[1]-a[1])*(c[0]-b[0])


def pier(w, a, b, z, top, sides=(True, True), out=.34, paint=STEEL):
    """A flat aluminium cover, open at the back."""
    m = w.model
    w.panel((a+b)/2, z, b-a, top-z, paint, out)
    if m.detail:
        if sides[0]:
            m.quad(w.pt(a, z), w.pt(a, z, out), w.pt(a, top, out), w.pt(a, top), paint)
        if sides[1]:
            m.quad(w.pt(b, z, out), w.pt(b, z), w.pt(b, top), w.pt(b, top, out), paint)


def offices(w, z, top, floors, rise, first=0, corners=(True, True)):
    """Paired windows and dark spandrels between continuous metal piers."""
    n = max(1, round(w.length/3.22))
    pitch = w.length/n
    for j in range(floors):
        sill = z + j*rise + .92
        # One pane strip per floor. The piers in front divide it into bays.
        w.panel(w.length/2, sill, w.length, 2.02, PANE, .05)
        for i in range(n):
            s = (i+.5)*pitch
            room = room_window(ROOM, *w.pt(s, sill))
            if room.kind == window(ROOM).kind:
                w.panel(s, sill, pitch-.68, 2.02, room, .1)
        if w.model.detail:
            for h in (.64, 1.32):
                w.panel(w.length/2, sill+h, w.length, .075, SASH, .15)
    for i in range(n+1):
        s = i*pitch
        a, b, sides = s-.35, s+.35, [True, True]
        if i == 0:
            a, sides[0] = (-.36 if corners[0] else 0), False
        if i == n:
            b, sides[1] = (w.length + (.36 if corners[1] else 0)), False
        pier(w, a, b, first or z, top, sides)
        if w.model.detail and i < n:
            w.panel(s+pitch/2, first or z, .13, top-(first or z), SASH, .2)


def street(w, lobby=()):
    """Tall glazed ground storey with a pier under every other office pier."""
    n = max(1, round(w.length/6.45))
    pitch = w.length/n
    for i in range(n):
        s = (i+.5)*pitch
        entry = i in lobby
        w.panel(s, .35, pitch-.9, 5.35, warm("c9b48f") if entry else PANE, .05)
        if entry:
            w.panel(s, 2.75, pitch-.9, .42, STEEL, .16)
        if w.model.detail:
            for k in (-1, 1):
                w.panel(s+k*pitch/6, .35, .14, 5.35, STEEL, .2)
            if not entry:
                w.panel(s, 3.9, pitch-.9, .16, SASH, .14)
            elif i == lobby[len(lobby)//2]:
                w.box(s, .1, 2.1, .7, 2.6, DARK, .42)
                for k in (-.5, .5):
                    w.panel(s+k, .35, .82, 2.2, warm("a98e68"), .79)
    for i in range(n+1):
        s = i*pitch
        pier(w, max(-.36, s-.35), min(w.length+.36, s+.35), 0, STREET)


def coping(m, ring, z, skip=(), above=()):
    """Trim roof edges, except where a wall carries on into the next tier."""
    if not m.detail:
        return
    for i, w in enumerate(m.walls(ring)):
        if i in skip:
            continue
        spans = [(-.15, w.length+.15)]
        for ends in zip(above, above[1:]+above[:1]):
            along = [(x-w.a[0])*w.cs + (y-w.a[1])*w.sn for x, y in ends]
            away = [(x-w.a[0])*w.sn - (y-w.a[1])*w.cs for x, y in ends]
            if max(map(abs, away)) < .3 and along[0] < along[1]:
                spans = [(max(lo, c), min(hi, d)) for lo, hi in spans
                         for c, d in ((lo, along[0]), (along[1], hi))]
        for lo, hi in spans:
            if hi-lo > .6:
                w.box((lo+hi)/2, z-.1, hi-lo, .42, .38, STEEL, .16)


def fans(m, x, y, z, w, d, h, count):
    m.box(x, y, z, w, d, h, metal("aeb3b3"), -.049, bottom=False)
    if m.detail:
        for i in range(count):
            u = x+(i-(count-1)/2)*w/count
            m.column(u, y, z+h, min(w/count, d)*.42, .3, metal("6b7073"), 12, cap=DARK)


def tank(m, x, y, z, r, h):
    m.column(x, y, z, r, h, metal("77746d"), 12, cap=False)
    m.column(x, y, z+h, r+.15, r*.4, metal("a3a5a3"), 12, upper=0)


def build(m):
    # Full-height street walls and the separate low wing on New Street.
    m.prism(MAIN, 0, 39, DARK, GRAVEL)
    m.prism(WING, 0, 20.2, DARK, GRAVEL)
    main, wing = m.walls(MAIN), m.walls(WING)
    for i, corners in ((0, (False, True)), (1, (True, True)), (5, (True, False))):
        offices(main[i], STREET, 39, 9, 3.6, corners=corners)
        street(main[i], (4, 5, 6) if i == 1 else ())
    offices(main[6], 21, 39, 5, 3.6, first=20.2, corners=(False, True))
    for i, corners in ((1, (False, True)), (2, (True, True)), (3, (True, False))):
        offices(wing[i], STREET, 20.2, 3, 3.6, corners=corners)
        street(wing[i])
    coping(m, MAIN, 39, (2, 3, 4))
    coping(m, WING, 20.2, (0,))

    roofs = (PALE, TAR, PALE)
    uppers = [t[3] for t in TIERS[1:]] + [TOWER]
    for (z, top, floors, ring, party), roof, above in zip(TIERS, roofs, uppers):
        m.prism(ring, z, top, DARK, roof)
        for i, w in enumerate(m.walls(ring)):
            if i in party:
                if top > 80:  # rises above the Broad Exchange Building
                    w.panel(w.length/2, z, w.length, top-z, LOT, .04)
                continue
            ends = turns_out(ring, i), turns_out(ring, (i+1) % len(ring))
            offices(w, z, top, floors, (top-z-.3)/floors, corners=ends)
        coping(m, ring, top, party, above)
    # The Broad Street terrace has a pale membrane, unlike the darker west roof.
    m.cap([(11.5, -4.1), (25.7, -4.8), (27.4, 32.5), (13.2, 32.4)], 69.26, PALE)

    # Twelve office floors, a dark louvred crown and an open equipment deck.
    m.prism(TOWER, 98.1, 144.4, DARK, cap=False)
    for w in m.walls(TOWER):
        offices(w, 98.1, 144.4, 12, 3.5)
        if m.detail:
            for z in (141, 141.8, 142.6, 143.4):
                w.panel(w.length/2, z, w.length, .1, metal("4b4745"), .08)
    m.cap(TOWER, 144.4, STEEL, holes=[INNER])
    m.prism(INNER[::-1], 141.4, 144.4, metal("5e5a56"), cap=False)
    m.cap(INNER, 141.4, "8f8371")
    m.prism(HOUSE, 141.4, 151.8, metal("6f6e6b"), "85837d")
    fans(m, -3.2, 23.8, 141.4, 7, 5.6, 5.2, 2)
    fans(m, 9, 23.2, 141.4, 7, 5.6, 5.2, 2)
    fans(m, 16.6, 22.8, 141.4, 4, 5.6, 4.6, 1)
    fans(m, 14, .8, 141.4, 7, 6, 4.6, 2)
    tank(m, 1.6, .9, 141.4, 2.7, 5.4)
    tank(m, -18.6, -4.4, 69.2, 2.2, 4)
    m.box(-9.6, -9.4, 98.1, 6, 7, 2.2, metal("a8aaa6"), -.049, bottom=False)
    m.box(-33.2, -18.6, 20.2, 3, 5.4, 3, brick("a79b8a"), -.049, bottom=False)
    if m.detail:
        for x in (-2.8, .6, 4):
            for y in (-13, -9.6):
                m.box(x, y, 98.1, 2.2, 1.7, 1.3, metal("b9bab5"), -.049, bottom=False)
        # Steel dunnage across the open deck.
        for a, b in (((8, 5), (18, 4.6)), ((8.4, 13), (18.4, 12.6)),
                     ((8, 5), (8.8, 19.6)), ((13, 4.8), (13.8, 19.4))):
            m.beam((*a, 143.4), (*b, 143.4), .16, SASH, 4)
        m.box(13.4, 8.8, 141.4, 4.6, 3.6, 2.4, metal("a6a39b"), -.049, bottom=False)
