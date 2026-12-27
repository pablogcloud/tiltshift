"""90 Broad Street, the former Stone & Webster Building, on a full block front."""
from math import cos, pi, sin

from art import ashlar, brass, glass, metal, room_window, standing_seam, window

PLACE = dict(name="90 Broad Street", at=[-74.01196, 40.70381], angle=0,
             group="tower", detail=85, replace=[[-.4, 1, 8, 8]],
             anchor=[0, 0, 99], view=[2, -2, 58, 18.6, 52, -33])

STONE = ashlar("e6dcc8")
FIELD = ashlar("d0c4ae")
TRIM = ashlar("eee6d6")
GRANITE = ashlar("a29e97")
ROOF = "b7a993"
PANE = "4b5a62"
SASH = metal("38332f")
BRONZE = brass("9a7440")

# Counterclockwise from the southwest. Walls: Bridge, Broad, Stone, west.
SITE = [(-20.1, -18.6), (18.7, -19.6), (20.65, 18.1), (-19.9, 20.1)]
MID = [(-20.1, -15.1), (15, -15.35), (16.65, 15.5), (-20, 15.95)]
TOP = [(-20.1, -12.8), (13.45, -13.85), (13.95, 13), (-20, 13.55)]
FIRST, SECOND, ROOFLINE = 62.1, 80.8, 91.1

PAIRS = [(-12.7, -6.95, -1.2, 4.55, 10.3), (-11.2, -.55, 10), (-12.2, -6.35, -.5, 5.4, 11.3), ()]
SINGLES = [(-17.6, 15.9), (-16.3, -5.75, 4.65, 15.2), (-17.4, 17), (-16.5, -12.6, -8.9, -5.3)]
MID_SINGLES = [(-17.6,), (-5.75, 4.65), (-17.4,), (-12.6, -8.9, -5.3)]
TOP_PAIRS = [PAIRS[0][:4], (-.55,), PAIRS[2][:4], ()]
TOP_SINGLES = [(-17.6, 10.1), (-10.7, -5.75, 4.65, 9.7), (-17.4, 10.6), (-8.9, -5.3)]


def at(w, side, c):
    """Distance along a wall from its east or north coordinate."""
    return ((c-w.a[0])/w.cs, (c-w.a[1])/w.sn)[side % 2]


def columns(pairs, singles):
    return sorted([c+d for c in pairs for d in (-1.32, 1.32)] + list(singles))


def opening(w, s, z, width=1.46, h=2.08):
    if w.model.detail:
        w.panel(s, z-.14, width+.24, h+.24, SASH, .08)
    w.panel(s, z, width, h, room_window(PANE, *w.pt(s, z)), .13)
    if w.model.detail:
        w.panel(s, z+h*.5, width, .09, SASH, .17)


def windows(w, side, cols, z, rows, pitch, covered=None):
    for j in range(rows):
        for c in cols:
            if not covered or not covered(c, j):
                opening(w, at(w, side, c), z+j*pitch)


def field(w, side, pairs, z, top):
    """Recessed looking spandrels hold each pair of rooms together."""
    for c in pairs:
        s = at(w, side, c)
        w.panel(s, z, 4.5, top-z, FIELD, .04)
        if w.model.detail:
            for d in (-2.25, 0, 2.25):
                w.panel(s+d, z, .3, top-z, TRIM, .11)


def cornice(w, z, h, depth, brackets=0):
    w.box(w.length/2, z+h*.45, w.length+depth*2, depth*2, h*.55, TRIM)
    w.box(w.length/2, z, w.length+depth, depth, h*.45, STONE)
    if brackets and w.model.detail:
        n = round(w.length/brackets)
        for i in range(n):
            w.box((i+.5)*w.length/n, z+.08, .42, depth*1.6, h*.42, TRIM, depth*.05)


def shell(m, x, y, z, r, sx, sy):
    """Corner palmette as two plain fans, one parallel to each street."""
    n = 6 if m.detail else 3
    for dx, dy, nx, ny in ((-sx, 0, 0, sy), (0, -sy, sx, 0)):
        def p(i):
            a = pi/2*i/n
            return (x+dx*r*cos(a), y+dy*r*cos(a), z+r*1.15*sin(a))
        o = (x, y, z)
        for i in range(n):
            m.tri(o, p(i), p(i+1), TRIM)
            m.tri(o, p(i+1), p(i), TRIM)


def portal(w, s, entrance):
    m = w.model
    # A stone frame projects around a three storey opening.
    for d in (-2.35, 2.35):
        w.box(s+d, 0, .55, .5, 9.6, TRIM)
    w.box(s, 9.3, 5.6, .6, .62, TRIM)
    w.panel(s, .15, 4.15, 9.15, SASH, .07)
    w.panel(s, .35, 3.8, 3.6, window("8f7650") if entrance else glass(PANE), .13)
    w.panel(s, 6.5, 3.8, 2.6, glass(PANE), .13)
    if entrance:
        w.box(s, 4.05, 6.6, 3.2, .75, BRONZE, 1.8)
        if m.detail:
            w.arch(s, 4.8, 3.5, 3.9, BRONZE, .19)
            for d in (-2.9, 2.9):
                m.beam(w.pt(s+d, 4.8, 3.2), w.pt(s+d*.85, 8.2, .3), .05, SASH, 4)
    if m.detail:
        for d in (-.95, .95):
            w.panel(s+d, .35, .1, 3.6, SASH, .2)
            w.panel(s+d, 6.5, .1, 2.6, SASH, .2)
        w.panel(s, 7.8, 3.8, .1, SASH, .2)


def street_base(w, side):
    w.box(w.length/2, 0, w.length+.3, .3, 1.05, GRANITE)
    pairs = PAIRS[side]
    portals = pairs if side == 1 else pairs[::2]
    for k, c in enumerate(portals):
        portal(w, at(w, side, c), side == 1 and k == 1)
    for c in tuple(SINGLES[side]) + (() if side == 1 else pairs[1::2]):
        s = at(w, side, c)
        w.panel(s, 1.2, 1.7, 3.6, SASH, .16)
        w.panel(s, 1.35, 1.46, 3.3, glass(PANE), .21)
        opening(w, s, 6.55)
    windows(w, side, columns(pairs, SINGLES[side]), 10.55, 1, 1)
    w.box(w.length/2, 13.12, w.length-7.5, .22, .3, TRIM)


def terrace_bays(m):
    """Low dormer blocks on the first setback. Data gives each roof height."""
    spans = {0: ((-9.85, -4.1, 69.3), (-4.1, 1.7, 72.8), (1.7, 7.28, 69.3)),
             1: ((-8.1, -3.4, 69.3), (-3.4, 2.3, 72.7), (2.3, 7, 69.2)),
             2: ((-9.2, -3.45, 70), (-3.45, 2.5, 73.2), (2.5, 8.35, 70.2))}
    for side, blocks in spans.items():
        for k, (lo, hi, top) in enumerate(blocks):
            def edge(c):
                w = m.wall(SITE[side], SITE[(side+1) % 4])
                return w.xy(at(w, side, c), -.3)
            def back(c):
                w = m.wall(MID[side], MID[(side+1) % 4])
                return w.xy(at(w, side, c), -.1)
            if side == 2:
                lo, hi = hi, lo
            ring = [edge(lo), edge(hi), back(hi), back(lo)]
            m.prism(ring, FIRST, top+.75, STONE, cap=ROOF)
            front = m.wall(ring[0], ring[1])
            c = (lo+hi)/2
            cols = (c,) if side == 1 and k != 1 else (c-1.32, c+1.32)
            windows(front, side, cols, 63.2, 3 if k == 1 else 2, 3.7)
            front.box(front.length/2, top+.4, front.length+.2, .4, .5, TRIM)
            if k == 1:
                front.box(front.length/2, top+.9, 3.4, .45, .65, TRIM, -.2)


def covered_mid(side):
    limit = ((-9.85, 7.28), (-8.1, 7), (-9.2, 8.35), (0, 0))[side]
    centre = ((-4.1, 1.7), (-3.4, 2.3), (-3.45, 2.5), (0, 0))[side]
    return lambda c, j: limit[0] < c < limit[1] and j < (3 if centre[0] < c < centre[1] else 2)


def upper(m):
    m.prism(MID, FIRST, SECOND, STONE, cap=ROOF)
    for side, w in enumerate(m.walls(MID)):
        if side < 3:
            field(w, side, PAIRS[side], 63, 80)
            cornice(w, 80.1, 1.1, .3)
        windows(w, side, columns(PAIRS[side], MID_SINGLES[side]), 63.2, 5, 3.7, covered_mid(side))
    m.prism(TOP, SECOND, ROOFLINE, STONE, cap=ROOF)
    # Two storey central projections face Bridge and Stone streets.
    for ring in ([(-9.85, -15.05), (7.28, -15.15), (7.28, -13.4), (-9.85, -13)],
                 [(8.35, 15.4), (-9.4, 15.6), (-9.4, 13.3), (8.35, 13)]):
        side = 0 if ring[0][1] < 0 else 2
        m.prism(ring, SECOND, 87.7, STONE, cap=ROOF)
        w = m.wall(ring[0], ring[1])
        windows(w, side, columns(PAIRS[side][1:4], ()), 81.75, 2, 3.35)
        w.box(w.length/2, 87.2, w.length+.2, .4, .55, TRIM)
        if m.detail:
            w.box(w.length/2, 87.75, 3.4, .4, .6, TRIM, -.2)
    for side, w in enumerate(m.walls(TOP)):
        hidden = (lambda c, j: j < 2 and -9.6 < c < 8.1) if side in (0, 2) else None
        windows(w, side, columns(TOP_PAIRS[side], TOP_SINGLES[side]), 81.75, 3, 3.35, hidden)
        if side < 3:
            cornice(w, 90.75, 1.25, .45, 1.5)
        else:
            w.box(w.length/2, ROOFLINE, w.length, .4, .9, TRIM, -.2)


def rooftop(m):
    """Survey penthouses, with the cooling plant placed by eye."""
    m.box(-3.8, .75, ROOFLINE, 11.8, 9.9, 7, STONE, top="d8d6cf", bottom=False)
    m.box(-13.25, 8.5, ROOFLINE, 9.7, 5.4, 3.2, standing_seam("d5d5ce"), bottom=False)
    m.box(-1.1, 7.2, ROOFLINE, 6.2, 3, 2.6, STONE, top="d8d6cf", bottom=False)
    m.box(-7, -8.3, ROOFLINE+.9, 16.4, 4.1, 3.6, metal("9ba6a8"))
    for x in (-12.4, -7, -1.6):
        m.column(x, -8.3, ROOFLINE+4.5, 1.7, .45, metal("7f898b"), 16 if m.detail else 8,
                 cap=metal("343a3d"))
        if m.detail:
            for k in range(3):
                m.box(x, -8.3, ROOFLINE+4.97+k*.03, 3.1, .34, .05, metal("c4cbcc"), k*pi/3, bottom=False)
            m.box(x, -6.12, ROOFLINE+1.4, 4.6, .1, 2.3, metal("4d5557"), bottom=False)
            m.box(x, -10.4, ROOFLINE+1.4, 4.6, .1, 2.3, metal("4d5557"), bottom=False)
    if m.detail:
        for x in (-14.6, -9.7, -4.4, .6):
            m.box(x, -8.3, ROOFLINE, .35, 4.1, .9, SASH, top=False, bottom=False)
        m.beam((-12.4, -5.2, 95), (2, -5.2, 95), .22, metal("dfe2df"), 6)
        for x, y in ((6.5, 7), (6.5, 2.2), (6.5, -3), (9.4, -8)):
            m.box(x, y, ROOFLINE, .7, .8, .6, TRIM, bottom=False)
        m.box(8.2, 6.6, ROOFLINE, 2, 1.2, 1.1, metal("77736c"), bottom=False)
        for y in (-2.2, 1.5, 4.4):
            m.box(2.13, y, ROOFLINE+1.2, .08, 1.2, 1.7, SASH, bottom=False)


def build(m):
    m.prism(SITE, 0, FIRST, STONE, cap=ROOF)
    for side, w in enumerate(m.walls(SITE)):
        cols = columns(PAIRS[side], SINGLES[side])
        if side < 3:
            street_base(w, side)
            field(w, side, PAIRS[side], 13.75, 56.9)
            cornice(w, 60.5, 2.1, .55, 1.25)
            windows(w, side, cols, 14.1, 13, 3.6)
        else:
            windows(w, side, cols, 10.55, 14, 3.5971)
            w.box(w.length/2, FIRST, w.length, .4, .5, TRIM, -.2)
    terrace_bays(m)
    upper(m)
    rooftop(m)
    for ring, z, r in ((SITE, 62.6, 1.7), (MID, 81.2, 1.2), (TOP, 92, 1.5)):
        for i, (x, y) in enumerate(ring):
            shell(m, x, y, z, r, 1 if i in (1, 2) else -1, 1 if i > 1 else -1)
    # The two poles on Broad Street are bare in the newest view.
    broad = m.wall(SITE[1], SITE[2])
    for c in (-4.2, 3.1):
        s = at(broad, 1, c)
        m.beam(broad.pt(s, 10, .1), broad.pt(s, 13.6, 4), .07, metal("d8d8d2"), 5 if m.detail else 3)
