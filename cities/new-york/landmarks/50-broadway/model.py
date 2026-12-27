"""50 Broadway, H. Craig Severance, 1927. Local west faces Broadway, east New Street."""
from art import ashlar, brick, edges, glass, metal, rectangle, room_window, window

PLACE = dict(name="50 Broadway", at=[-74.0124343, 40.7062406], angle=-30.28,
             group="tower", detail=85, replace=[[-.5, .7, 6, 6]],
             anchor=[.6, -6, 140.4], view=[0, 0, 90, 18.1, 47, 80])


def local(*points):
    """Survey corners were read along the south lot line from Broadway."""
    return [(round(u - 25.26, 2), round(v - 11.75, 2)) for u, v in points]


# South lot line first, New Street, then the north side with its light court.
COURT = local((19.6, 11.13), (32.4, 11.13), (32.4, 23.78), (19.6, 23.98))
BASE = local((0, 0), (53.1, 0), (50.22, 13.33), (47.99, 23.62), (32.4, 23.78),
             (32.4, 11.13), (19.6, 11.13), (19.6, 23.98), (.32, 24.26))
MIDDLE = local((0, 0), (47.34, 0), (47.29, 23.63), (32.4, 23.78), (32.4, 11.13),
               (19.6, 11.13), (19.6, 23.98), (.32, 24.26))
UPPER = local((3.98, 0), (39.66, 0), (39.66, 2.75), (43.56, 2.75), (43.56, 23.66),
              (32.4, 23.78), (32.4, 11.13), (19.6, 11.13), (19.6, 23.98), (3.98, 24.21))
SHAFT = local((12.35, 0), (39.66, 0), (39.66, 11.13), (12.35, 11.13))
STAIR = local((17.37, 0), (34.05, 0), (34.05, 2.38), (17.37, 2.38))
CROWN = local((16.2, 2.38), (35.54, 2.38), (35.54, 9.04), (16.2, 9.04))

STONE = ashlar("ded4c1")
TRIM = "e6ddcc"
WALL = brick("d3c7b2")
SPANDREL = "beb19b"
ROOF = "6f6b68"
SASH = metal("4b4a47")
BRONZE = metal("5d4c38")
PANE = "4a5a66"

# Paired end bays around four single ones, as on Broadway.
STREET = [.09, .175, .34, .447, .553, .66, .825, .91]


def even(n):
    return [(i + .5) / n for i in range(n)]


def windows(w, bays, z, rows, floor, width=1.5, strips=True):
    """Sash windows. The same rooms are lit at both levels of detail."""
    h = floor * .58
    for t in bays:
        s = t * w.length
        if strips:
            w.panel(s, z, width + .12, rows * floor, SPANDREL, .035)
        for j in range(rows):
            sill = z + j * floor + floor * .24
            w.panel(s, sill, width, h, room_window(PANE, *w.pt(s, sill)), .075)
            if w.model.detail:
                w.panel(s, sill + h * .5, width, .09, SASH, .11)
                w.panel(s, sill - .2, width + .24, .2, TRIM, .11)


def piers(w, bays, z, top, width=1.5):
    """Shallow masonry ribs between neighboring bays."""
    if not w.model.detail:
        return
    stops = [0] + [t * w.length for t in bays] + [w.length]
    for a, b in zip(stops[1:-2], stops[2:-1]):
        gap = b - a - width
        if gap > .3:
            rib(w, (a + b) / 2, z, gap - .25, .14, top - z, STONE)


def rib(w, s, z, width, depth, h, tint):
    """An attached strip without the unseen back and bottom."""
    a, b = s - width / 2, s + width / 2
    m, top = w.model, z + h
    m.quad(w.pt(a, z, depth), w.pt(b, z, depth), w.pt(b, top, depth), w.pt(a, top, depth), tint)
    m.quad(w.pt(a, z), w.pt(a, z, depth), w.pt(a, top, depth), w.pt(a, top), tint)
    m.quad(w.pt(b, z, depth), w.pt(b, z), w.pt(b, top), w.pt(b, top, depth), tint)
    m.quad(w.pt(a, top, depth), w.pt(b, top, depth), w.pt(b, top), w.pt(a, top), tint)


def band(w, z, h, out, tint=TRIM):
    m, n = w.model, w.length
    rib(w, n / 2, z, n + 2 * out, out, h, tint)
    m.quad(w.pt(-out, z), w.pt(n + out, z), w.pt(n + out, z, out), w.pt(-out, z, out), tint)


def parapet(w, z, h=1.1, thick=.4):
    x, y = w.xy(w.length / 2, -thick / 2)
    w.model.box(x, y, z, w.length, thick, h, TRIM, w.angle, bottom=False)


def broadway(w):
    """Shops, the tall central portal and a two-story stone band."""
    n, m = w.length, w.model
    rib(w, n / 2, 0, n, .16, .75, "a59b8c")
    for t in (.1325, .8675):
        s = t * n
        w.panel(s, .75, 3.9, 4.4, SASH, .08)
        w.panel(s, .95, 3.6, 3.2, glass("506069"), .14)
        w.panel(s, 4.3, 3.6, .7, metal("8c8475"), .14)
        for z in (6.85, 10.35):
            w.panel(s, z - .25, 2.5, 2.7, TRIM, .06)
            w.panel(s, z, 1.9, 2.2, room_window(PANE, *w.pt(s, z)), .1)
            if m.detail:
                w.panel(s, z + 1.1, 1.9, .09, SASH, .13)
    s = n / 2
    w.panel(s, .75, 10.3, 12.35, BRONZE, .06)
    w.panel(s, .95, 9.9, 6.7, glass("45525a"), .1)
    w.panel(s, 9.5, 9.9, 3.35, glass("45525a"), .1)
    # Blank fascia. No lettering.
    w.panel(s, 7.85, 9.9, 1.4, TRIM, .12)
    for sign in (-1, 1):
        rib(w, s + sign * 5.75, 0, 1.1, .32, 13.6, TRIM)
    if m.detail:
        for k in range(1, 8):
            u = s - 4.95 + 9.9 * k / 8
            if k != 4:
                w.panel(u, .95, .14, 6.7, BRONZE, .15)
            w.panel(u, 9.5, .14, 3.35, BRONZE, .15)
        w.panel(s, 11.1, 9.9, .13, BRONZE, .16)
    # Stone doorway under a low pediment.
    rib(w, s, 0, 3.1, .45, 5.1, TRIM)
    w.panel(s, .3, 1.95, 3.9, window("8a7358"), .5)
    m.tri(w.pt(s - 1.8, 5.1, .5), w.pt(s + 1.8, 5.1, .5), w.pt(s, 6.05, .5), TRIM)
    m.quad(w.pt(s + 1.8, 5.1, .5), w.pt(s + 1.8, 5.1), w.pt(s, 6.05), w.pt(s, 6.05, .5), TRIM)
    m.quad(w.pt(s - 1.8, 5.1), w.pt(s - 1.8, 5.1, .5), w.pt(s, 6.05, .5), w.pt(s, 6.05), TRIM)
    windows(w, STREET, 13.5, 2, 3.6, strips=False)
    band(w, 17.05, .42, .3)
    band(w, 20.55, .6, .5)


def new_street(w):
    """The plain rear front. Its bay count is an estimate."""
    n = w.length
    count = max(2, round(n / 3.2))
    rib(w, n / 2, 0, n, .12, .7, "a59b8c")
    for t in even(count):
        w.panel(t * n, .7, 2.35, 4.4, SASH, .07)
        w.panel(t * n, .9, 2.1, 3.9, glass("4b5860"), .12)
    band(w, 5.75, .4, .22)
    windows(w, even(count), 6.4, 11, 3.6)


def shell(m, ring, z, top, stone=()):
    for i, (a, b) in enumerate(edges(ring)):
        w = m.wall(a, b)
        w.panel(w.length / 2, z, w.length, top - z, STONE if i in stone else WALL, 0)


def build(m):
    # Four stacked plans. The light court opens above the fifth floor.
    shell(m, BASE, 0, 46, (1, 2, 8))
    shell(m, MIDDLE, 46, 64, (1, 7))
    shell(m, UPPER, 64, 82.1, (3, 9))
    shell(m, SHAFT, 82.1, 131.2)
    m.cap(COURT, 22.7, ROOF)
    north = m.wall(COURT[2], COURT[3])
    north.panel(north.length / 2, 0, north.length, 22.7, WALL, 0)
    for ring, z in ((BASE, 46), (MIDDLE, 64), (UPPER, 82.1), (SHAFT, 131.2)):
        m.cap(ring, z, ROOF)

    base, middle, upper, shaft = (m.walls(r) for r in (BASE, MIDDLE, UPPER, SHAFT))

    # Broadway: thirteen office rows, a balustrade, then five set-back rows.
    front = base[8]
    broadway(front)
    windows(front, STREET, 21.1, 11, 3.6)
    piers(front, STREET, 21.15, 60.2)
    windows(middle[7], STREET, 60.7, 1, 3.3)
    band(front, 60.2, .3, .2)
    band(front, 63.75, .35, .4)
    parapet(front, 64.1, 1.3)
    crown = upper[9]
    windows(crown, STREET, 64, 4, 3.6)
    windows(crown, STREET, 78.2, 1, 3)
    band(crown, 70.9, .3, .18)
    band(crown, 77.85, .3, .6)
    band(crown, 81.6, .5, .6)
    parapet(crown, 82.1, 1.5)
    if m.detail:
        # Balusters, the upper loggia columns and small parapet panels.
        for t in (.1325, .34, .447, .553, .66, .8675):
            wide = 2.4 if t in (.1325, .8675) else 1.3
            for w, z in ((front, 64.45), (crown, 82.5)):
                w.panel(t * w.length, z, wide, .65, SPANDREL, .04)
        for t in (.287, .3935, .5, .6065, .713):
            s = t * crown.length
            x, y = crown.xy(s, .3)
            m.column(x, y, 78.15, .27, 3.45, TRIM, 8, cap=False)

    # New Street steps back twice, with a narrow notch at the south end.
    for w in base[1:3]:
        new_street(w)
        band(w, 45.6, .4, .25)
        parapet(w, 46)
    windows(middle[1], even(7), 46.1, 5, 3.55)
    band(middle[1], 63.6, .4, .25)
    parapet(middle[1], 64)
    windows(upper[3], even(6), 64.1, 5, 3.55)
    band(upper[3], 81.7, .4, .25)
    parapet(upper[3], 82.1)
    windows(upper[2], [.5], 64.1, 5, 3.55)
    parapet(upper[2], 82.1)

    # North lot line above the neighboring roof, and the deep court.
    windows(middle[6], even(5), 57, 1, 3.6, strips=False)
    windows(upper[8], even(5), 64.1, 5, 3.55, strips=False)
    windows(middle[2], even(4), 57, 1, 3.6, strips=False)
    windows(upper[4], even(3), 64.1, 5, 3.55, strips=False)
    for walls, z, rows, i in ((base, 24.3, 6, 4), (middle, 46.1, 5, 3), (upper, 64.1, 5, 5)):
        for k, n in ((0, 4), (1, 4), (2, 4)):
            windows(walls[i + k], even(n), z, rows, 3.55, strips=False)
    for i in (4, 5, 7, 8):
        parapet(upper[i], 82.1, .9)

    # Slender shaft, eight bays by three.
    for i, w in enumerate(shaft):
        n = 3 if i % 2 else 8
        first = 0 if i else 3  # The neighbor hides the lowest south rows.
        windows(w, even(n), 82.1 + first * 3.45, 14 - first, 3.45)
        piers(w, even(n), 90, 119.6)
        band(w, 88.85, .3, .16)
        band(w, 119.8, .3, .2)
        band(w, 123.2, .3, .2)
        band(w, 130.6, .6, .5)
        parapet(w, 131.2, 1.2)

    # Penthouse with a cornice and softly rounded parapet.
    m.prism(STAIR, 131.2, 137.2, WALL, cap=ROOF)
    m.prism(CROWN, 131.2, 137.3, STONE, cap=False)
    for i, w in enumerate(m.walls(CROWN)):
        band(w, 137.2, .4, .35)
        if i == 2:
            windows(w, even(8), 133.1, 1, 3, 1.2, False)
        elif i % 2:
            w.panel(w.length / 2, 133.1, 2.9, 3.5, TRIM, .05)
            w.panel(w.length / 2, 133.3, 2.4, 2.2, room_window(PANE, *w.pt(0, 133.3)), .1)
    cx, cy = (CROWN[0][0] + CROWN[2][0]) / 2, (CROWN[0][1] + CROWN[2][1]) / 2
    def rim(d):
        return rectangle(cx, cy, 19.34 - 2 * d, 6.66 - 2 * d)
    for a, b, low, high in ((0, 0, 137.3, 138.9), (0, .3, 138.9, 139.8), (.3, .95, 139.8, 140.4)):
        m.sides(rim(a), low, rim(b), high, TRIM)
    m.cap(rim(.95), 140.4, TRIM, [rim(1.2)[::-1]])
    m.sides(rim(1.2)[::-1], 139.8, rim(1.2)[::-1], 140.4, TRIM)
    m.cap(rim(1.2), 139.8, ROOF)

    # Survey-positioned cooling tower and the low roof house by Broadway.
    (x, y), = local((38, 4.72))
    m.box(x, y, 131.2, 2.2, 3.6, 4.4, metal("aab0ae"), bottom=False)
    m.column(x, y, 135.6, .85, .25, SASH, 12)
    (x, y), = local((9.31, 1.51))
    m.box(x, y, 82.1, 6.07, 3.02, 2.9, WALL, top=ROOF, bottom=False)
    if m.detail:
        for z in (132, 133, 134):
            m.box(*local((38, 4.72))[0], z, 2.32, 3.72, .3, SASH)
