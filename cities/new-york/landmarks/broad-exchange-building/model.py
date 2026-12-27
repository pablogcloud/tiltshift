"""Broad Exchange Building. Plan metres run east along Exchange Place and south
from the lot corner at Broad Street, then shift to the survey anchor."""
from art import ashlar, brick, glass, metal, room_window, turf, window

PLACE = dict(name="Broad Exchange Building", at=[-74.0107696, 40.7058946],
             angle=-26.31, group="building", detail=90, replace=[[0, 0, 6, 6]],
             anchor=[-6, 8, 95], view=[-22, 4, 72, 18.75, 48, 141])

GRANITE = ashlar("d2cabb")
TERRA = "d3c6b1"
TRIM = "ddd2bf"
JOINT = "ab9e8c"
BUFF = brick("b3a18f")
REAR = brick("b9aa98")
COPPER = metal("5c8274")
IRON = metal("4d5a66")
DECK = "cbc4b6"
MECH = metal("8b908f")
PANE = "475560"


def at(points):
    return [(u-38.43, 19.56-v) for u, v in points]


# Street walls stand 1.5 m behind the surveyed cornice line.
SHELL = [(1.6, 1.5), (4.1, 32.9), (19.3, 28.7), (19.3, 20.1), (32.3, 20.1),
         (32.3, 24.4), (33.9, 24.4), (35.2, 33.6), (45.1, 33.6), (45.8, 24.2),
         (47.2, 24.2), (47.2, 18.8), (56.7, 18.8), (56.7, 30.3), (67.6, 30.3),
         (68.5, 18.6), (72.6, 18.6), (72.6, 1.5)]
FLOORS = [17+4*j for j in range(14)]


def street_band(m, out, z, top, paint, back=2.1):
    """An L along Broad Street and Exchange Place, out metres past the wall."""
    d = 1.5-out
    ring = [(d+.1, d), (2.6+d, 33.3-d*.27), (2.6+back, 33.3-back*.27),
            (back+.1, back), (72.6, back), (72.6, d)]
    m.prism(at(ring), z, top, paint)


def pane(w, s, z, width, h, frame=True):
    """The same occupied rooms at both detail levels."""
    if w.model.detail and frame:
        w.panel(s, z-.2, width+.42, h+.44, TRIM, .1)
    w.panel(s, z, width, h, room_window(PANE, *w.pt(s, z)), .15)
    if w.model.detail:
        w.panel(s, z+h*.5, width, .1, IRON, .2)


def joints(w, s, width, z, top, step, out):
    if w.model.detail:
        for j in range(1, round((top-z)/step)):
            w.panel(s, z+j*step-.06, width, .12, JOINT, out)


def shaft(w, n):
    L, p = w.length, w.length/n
    for s in (p, L-p):
        w.panel(s, 17, 2*p, 67, TERRA, .04)
        joints(w, s, 2*p, 17, 73, .8, .07)
    w.panel(L/2, 73, L-4*p, 11, TERRA, .04)
    for i in range(n):
        s = (i+.5)*p
        for z in FLOORS:
            pane(w, s, z+1.05, 1.38, 2.2)
        for z in (74.1, 78.1):
            pane(w, s, z, 1.45, 2.6, False)
        if 1 < i < n-2:
            w.panel(s, 82, p*.72, 1.75, glass(PANE), .15)
            if w.model.detail:
                for t in (-.12, .12):
                    w.panel(s+t*p, 82, .14, 1.75, TRIM, .2)
        else:
            w.panel(s, 82, 1.38, 1.75, glass(PANE), .15)
    w.box(L/2, 72.4, L, 1.3, .65, TRIM)
    w.box(L/2, 81.15, L, .7, .4, TRIM)
    # Three paired bays carry the attic colonnade and the ornament below.
    first = n//2-3
    for k in range(3):
        mid = (first+2*k+1)*p
        for t in (-1, 1):
            if w.model.detail:
                x, y = w.xy(mid+t*p*.9, .42)
                w.model.column(x, y, 73.8, .34, 6.9, TRIM, 8, cap=False)
                w.box(mid+t*p*.9, 73.05, .95, 1.5, .75, TRIM)
                w.box(mid+t*p*.9, 80.7, 1, 1.5, .45, TRIM)
            else:
                w.panel(mid+t*p*.9, 73, .7, 8, TRIM, .3)
        if w.model.detail:
            for z in (20.55, 68.55):
                w.box(mid, z, 1.15, .5, 1.15, TRIM)
                w.panel(mid, z+.25, p*1.5, .5, TRIM, .12)




def opening(w, s, width, lit=False):
    """A two-storey iron window with a blank spandrel."""
    w.panel(s, 1.7, width, 9.1, IRON, .06)
    paint = window("8b7258") if lit else glass(PANE)
    for t in (-.25, .25):
        w.panel(s+t*width, 1.95, width*.42, 3.9, paint, .12)
        w.panel(s+t*width, 7.1, width*.42, 3.45, glass(PANE), .12)


def base(w, n, portico):
    L, p = w.length, w.length/n
    for s in (p, L-p):
        joints(w, s, 2*p, 1.6, 11.2, .8, .04)
        joints(w, s, 2*p, 13.2, 16.4, .8, .04)
        w.panel(s, 2, 2, 3.8, glass(PANE), .12)
        w.panel(s, 7.2, 2, 3, room_window(PANE, *w.pt(s, 7.2)), .12)
        w.panel(s, 13.6, 2, 2.1, room_window(PANE, *w.pt(s, 13.6)), .12)
    pairs = (n-4)//2
    mid = pairs//2
    for k in range(pairs):
        s = (3+2*k)*p
        if portico and k == mid:
            continue
        if not portico and abs(k-mid) <= 1:
            continue
        opening(w, s, p*1.36, k % 4 == 0)
        for t in (-1, 1):
            w.box(s+t*p, 1.5, p*.34, .5, 9.6, GRANITE, .1)
    for i in range(2, n-2):
        w.panel((i+.5)*p, 13.6, 1.3, 2.1, room_window(PANE, *w.pt((i+.5)*p, 13.6)), .12)
    w.box(L/2, 0, L, .5, 1.5, GRANITE)
    w.box(L/2, 11.2, L, .7, 1.25, GRANITE)
    w.box(L/2, 12.45, L, 1.7, .5, TRIM)
    if w.model.detail:
        for t in (-3, -1, 1, 3):
            w.box(L/2+t*p, 14.7, .65, 1.5, 1.7, TRIM)
    c = L/2
    if portico:
        w.panel(c, .5, p*1.6, 10.4, IRON, .06)
        for t in (-1, 0, 1):
            w.panel(c+t*p*.48, .7, p*.41, 3.2, window("a98b61"), .13)
            w.panel(c+t*p*.48, 4.3, p*.41, 1.9, glass(PANE), .13)
            w.panel(c+t*p*.48, 7.1, p*.41, 3.3, glass(PANE), .13)
        for t in (-1, 1):
            x, y = w.xy(c+t*p, .55)
            w.box(c+t*p, 0, 1.7, 1.8, 1.9, GRANITE, .45)
            w.model.column(x, y, 1.9, .72, 9, TRIM, 14 if w.model.detail else 8, .62, False)
            w.box(c+t*p, 10.7, 1.6, 1.6, .5, TRIM, .5)
        w.box(c, 11.2, p*2+1.9, 2.4, 1.3, GRANITE, .2)
        w.box(c, 12.5, p*2+2.6, 3, .6, TRIM, .2)
        w.box(c, 0, p*2-1.8, 1.3, .55, GRANITE, .5)
        # The surviving staff carries a plain banner without lettering.
        a, b = w.pt(c, 13.1, 1), w.pt(c, 18, 6)
        w.model.beam(a, b, .07, TRIM, 4)
        lo, hi = w.pt(c, 14.6, 2.55), b
        w.model.quad(lo, hi, (hi[0], hi[1], hi[2]-3.6), (lo[0], lo[1], lo[2]-3.6), "93303a")
        w.model.quad((lo[0], lo[1], lo[2]-3.6), (hi[0], hi[1], hi[2]-3.6), hi, lo, "93303a")
    else:
        w.panel(c, 1.2, p*5.5, 9.6, TRIM, .06)
        for t in range(-2, 3):
            w.panel(c+t*p*1.02, .4, p*.72, 5.2, window("a98b61") if t == 0 else glass(PANE), .13)
            w.panel(c+t*p*1.02, 6.9, p*.72, 3.2, glass(PANE), .13)
        for t in (-3, 3):
            x, y = w.xy(c+t*p*.93, .4)
            w.model.column(x, y, 1.5, .5, 9.7, TRIM, 10 if w.model.detail else 6, cap=False)


def rear(w, low):
    if w.length < 4:
        return
    n = max(1, round(w.length/3.1))
    p = w.length/n
    for i in range(n):
        for z in [9.2, 13.1]+FLOORS+[73, 77, 81]:
            if z >= low:
                pane(w, (i+.5)*p, z+1.05, 1.3, 2.1)
    if w.model.detail:
        for z in (72.4, 85.2):
            w.box(w.length/2, z, w.length, .5, .4, TRIM)


def roof_box(m, u0, u1, v0, v1, z, top, paint, cap=None):
    ring = at([(u0, v0), (u0, v1), (u1, v1), (u1, v0)])
    m.prism(ring, z, top, paint, cap=cap)
    return ring


def roof(m):
    # The set-back penthouse storey, around an open court above Exchange Place.
    ring = at([(3, 2.9), (4.1, 16.3), (18.6, 16.3), (18.6, 18), (33, 18), (33, 13),
               (47, 13), (47, 18.3), (57.5, 18.3), (57.5, 2.9), (35.5, 2.9),
               (35.5, 7), (24.5, 7), (24.5, 2.9)])
    m.prism(ring, 86, 91, "b9b2a6", cap=DECK)
    for w in m.walls(ring):
        n = int(w.length/3.6)
        for i in range(n):
            s = (i+.5)*w.length/n
            w.panel(s, 86.5, 2.3, 2.7, room_window(PANE, *w.pt(s, 86)), .1)
        if m.detail:
            w.box(w.length/2, 91, w.length, .3, .95, "8f8a80", -.16)
    # Rear stem, with its walled plant deck.
    stem = at([(33, 13.1), (33, 24.4), (33.9, 24.4), (35.2, 33.6), (45.1, 33.6),
               (45.8, 24.2), (47, 24.2), (47, 13.1)])
    m.prism(stem, 86, 88.3, REAR, cap="99958c")
    for w in m.walls(stem):
        if w.length > 2:
            w.box(w.length/2, 88.3, w.length, .35, 1.2, REAR, -.18)

    white = "d9d8d1"
    roof_box(m, 33.4, 40, 6, 10.5, 91, 95, white)
    roof_box(m, 13.4, 17.8, 9.8, 12.9, 91, 94.1, metal("5a5f60"))
    roof_box(m, 60.2, 67.4, 13.1, 16.6, 86, 94, "c4bcae", white)

    # Twin-cell cooling plant.
    roof_box(m, 35, 45.6, 20, 23.6, 89.5, 94.4, MECH)
    for u in (37.7, 42.9):
        (x, y), = at([(u, 21.8)])
        m.column(x, y, 94.4, 1.6, .35, metal("5c6466"), 14 if m.detail else 8, cap="394143")
        if m.detail:
            for a in (0, 1.05, 2.1):
                m.box(x, y, 94.77, 2.8, .32, .06, white, a, bottom=False)
    for u0, u1, v0, v1 in ((36, 39, 14.5, 16.5), (40.5, 42.5, 15, 18), (43.4, 45.6, 14.4, 18.6)):
        roof_box(m, u0, u1, v0, v1, 88.3, 90.2, MECH)

    # Timber tank on a compact steel stand.
    (x, y), = at([(38.9, 29.5)])
    for a, b in ((-1, -1), (-1, 1), (1, -1), (1, 1)):
        m.box(x+a*1.2, y+b*1.2, 88.3, .28, .28, 3.7, IRON, bottom=False)
    m.box(x, y, 92, 3.4, 3.4, .3, IRON)
    n = 16 if m.detail else 8
    m.column(x, y, 92.3, 2, 4.9, "957a60", n, cap=False)
    m.column(x, y, 97.2, 2.15, 1.7, "7d6c5c", n, 0)

    # Planting beds and pavers. Each sits clear of the roof below.
    for u0, u1, v0, v1 in ((4, 18, 3.6, 8), (19.8, 23.8, 3.6, 7), (36.4, 56.7, 3.6, 5.4)):
        roof_box(m, u0, u1, v0, v1, 91, 91.35, "91867a", turf("7f8155"))
    if m.detail:
        for u0, u1, v0, v1 in ((49, 56, 8, 8.8), (43, 47, 9, 9.7), (22, 31, 8.4, 9),
                               (6, 11, 18.3, 19), (6, 11, 24, 24.7), (60, 63, 6, 7)):
            z = 86 if v0 > 18 or u0 >= 60 else 91
            roof_box(m, u0, u1, v0, v1, z, z+.75, "8b7f6e", turf("71804f"))
        for i in range(6):
            roof_box(m, 20.5+i*1.9, 21.2+i*1.9, 12, 13.9, 91, 91.4, "efece2")


def build(m):
    ring = at(SHELL)
    m.prism(ring, -1, 86, BUFF, cap=DECK)
    walls = m.walls(ring)
    shaft(walls[0], 10)
    shaft(walls[-1], 26)
    # Low neighbors hide the first storeys of the Broad Street return.
    rear(walls[1], 53)
    for i in range(2, 15):
        rear(walls[i], 7)

    street_band(m, .6, -1, 16.6, GRANITE)
    front = m.wall(*at([(1, .9), (3.4, 33.05)]))
    side = m.wall(*at([(72.6, .9), (1, .9)]))
    base(front, 10, True)
    base(side, 26, False)
    street_band(m, 1, 16.6, 17.1, TRIM)

    # Copper reaches the roof outline recorded in the city survey.
    street_band(m, .6, 84.1, 85, TRIM)
    street_band(m, 1.5, 85.4, 87.1, COPPER)
    if m.detail:
        street_band(m, 1.05, 85, 85.4, COPPER)
        for w, n in ((walls[0], 30), (walls[-1], 66)):
            for i in range(n):
                w.box((i+.5)*w.length/n, 84.45, .36, .75, .9, COPPER, .95)

    # Low roofs in both light courts, then the terrace left after removal of
    # the south wing.
    m.prism(at([(19.2, 20), (19.2, 28.5), (25.1, 28.5), (26.1, 30.5), (29.6, 30.5),
                (34.7, 29.3), (34, 24.3), (32.4, 24.3), (32.4, 20)]), -1, 8, REAR, cap="a39d92")
    m.prism(at([(47.1, 18.7), (47.1, 24.1), (45.7, 24.1), (45.1, 32.2), (56.8, 32.2),
                (56.8, 18.7)]), -1, 8, REAR, cap="a39d92")
    m.prism(at([(37.6, 33.4), (40.8, 41.3), (42.1, 43.1), (50.5, 41), (50.1, 38),
                (48.6, 35.8), (46.9, 33.4)]), -1, 2.1, GRANITE, cap=turf("81906a"))
    roof(m)
