"""39 Broadway, the 1928 Harriman Building, between Broadway and Trinity Place."""
from math import sqrt

from art import ashlar, brick, glass, metal, room_window, window

# Survey outline. East is Broadway, west is Trinity Place, north is the party wall.
SITE = [(-28.33, -13.36), (27.65, -13.37), (29.0, 13.26), (-28.33, 13.26)]

PLACE = dict(name="39 Broadway", at=[-74.0134220, 40.7063550], angle=-29.8,
             group="tower", detail=60, replace=[[(-27.6, -12.6), (27, -12.6), (28.2, 12.5), (-27.6, 12.5)]],
             anchor=[-1, 6, 142.2], view=[-3, 0, 84, 18.0, 57, 84])

PITCH, BASE = 3.7, 17.9          # Office floors above a four-storey stone base
COURT = [(-9.1, -13.37), (-9.1, -3.8), (8.1, -3.8), (8.1, -13.37)]
BRICK = brick("b3997a")
PALE = brick("c6ae8d")
DEEP = brick("846b52")
STONE = ashlar("cfc4af")
TRIM = ashlar("ddd3bf")
ROOF = "b5b0a6"
PANE = "44525f"
SASH = metal("38393a")


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def block(m, ring, z, top, tint=BRICK):
    m.prism(ring, z, top, tint, cap=ROOF)


def pier(w, s, z, top, width=.8, depth=.6, tint=BRICK):
    """Straddles the wall so its tip also stands above the parapet."""
    w.model.box(*w.xy(s), z, width, depth, top - z, tint, w.angle, bottom=False)


def pane(w, s, z, width, h):
    w.panel(s, z, width, h, room_window(PANE, *w.pt(s, z)), .07)


def bays(w, z, top, kinds, first=0, crest=.9, posts=True):
    """Stacked rooms. A kind is 2 for a wide pair, 1 for a narrow pair, 0 for one."""
    m, unit = w.model, w.length / len(kinds)
    if posts:
        for i in range(len(kinds) + 1):
            s = min(max(i * unit, .4), w.length - .4)
            pier(w, s, z, top + crest)
    rows = [k for k in range(first, 34) if BASE + k * PITCH > z - .8
            and BASE + (k + 1) * PITCH < top + 1]
    for i, kind in enumerate(kinds):
        mid = (i + .5) * unit
        offsets, width = {2: ((-1.12, 1.12), 1.5), 1: ((-.76, .76), 1.08), 0: ((0,), 1.3)}[kind]
        for j, off in enumerate(offsets):
            for k in rows:
                sill = BASE + k * PITCH + .95
                pane(w, mid + off, sill, width, 2.05)
                if m.detail:
                    w.panel(mid + off, sill + 1, width, .09, SASH, .11)
                    if kind == 2:
                        # Pattern brick swaps sides from one floor to the next.
                        w.panel(mid + off, sill + 2.25, width * .82, 1.15,
                                PALE if (k + j) % 2 else DEEP, .05)
            if m.detail:
                w.panel(mid + off, top - .85, width * .7, .75, DEEP, .05)
        if m.detail and kind == 2:
            pier(w, mid, z, top + crest * .6, .42, .36, PALE)


def crown(w, n):
    """Tall glazed bays below one short attic row."""
    unit = w.length / n
    for i in range(n + 1):
        pier(w, min(max(i * unit, .45), w.length - .45), 115, 132.6, .9, .6)
    for i in range(n):
        mid = (i + .5) * unit
        for off in (-1.12, 1.12):
            for j in range(3):
                pane(w, mid + off, 116.1 + j * PITCH, 1.55, 3.05)
                if w.model.detail:
                    w.panel(mid + off, 119.15 + j * PITCH, 1.55, .65, SASH, .06)
                    w.panel(mid + off, 117.6 + j * PITCH, 1.55, .09, SASH, .11)
            pane(w, mid + off, 127.9, 1.5, 1.7)
            if w.model.detail:
                w.panel(mid + off, 130.3, 1.1, 1, DEEP, .05)
        if w.model.detail:
            pier(w, mid, 115, 132.2, .45, .4, PALE)


def segmental(w, s, z, width, spring, rise, tint, out):
    n = 8 if w.model.detail else 4
    half = width / 2
    radius = (half * half + rise * rise) / (2 * rise)
    top = []
    for i in range(n + 1):
        x = half * (1 - 2 * i / n)
        top.append((s + x, z + spring + rise - radius + sqrt(radius * radius - x * x)))
    points = [w.pt(s - width / 2, z, out), w.pt(s + width / 2, z, out)] + [w.pt(a, b, out) for a, b in top]
    for a, b in zip(points[1:], points[2:]):
        w.model.tri(points[0], a, b, tint)


def broadway(w):
    """Shops, three large arches and the entrance in the northern bay."""
    unit = w.length / 5
    for i in range(5):
        s = (i + .5) * unit
        if i == 4:
            w.panel(s, .1, 3.7, 4.7, TRIM, .08)
            w.panel(s, .1, 2.7, 4.1, window("8a6a4a"), .13)
            w.box(s, 4.25, 3.5, .7, .3, metal("6f5a3d"), .3)
        else:
            w.panel(s, .25, 4.1, 3.4, window("6f6253") if i in (1, 2) else glass(PANE), .08)
            w.panel(s, 3.7, 4.1, .8, SASH, .08)          # Blank sign band
        if i in (0, 4):
            for z in (6.4, 10.2, 14.1):
                pane(w, s, z, 1.7, 2.5)
                if w.model.detail:
                    w.panel(s, z + 1.2, 1.7, .1, SASH, .11)
            w.box(s, 5.75, 2.8, .5, .6, TRIM, .2)
            if w.model.detail:
                w.box(s, 9.7, 2.3, .4, .45, SASH, .2)
                w.panel(s, 13.05, 1.1, .8, TRIM, .09)
        else:
            segmental(w, s, 5.8, 4.3, 6.3, 1, TRIM, .06)
            segmental(w, s, 5.95, 3.6, 6, .8, glass(PANE), .11)
            if w.model.detail:
                for off in (-.62, .62):
                    w.panel(s + off, 5.95, .13, 6.4, SASH, .15)
                for z in (8, 9.7, 11.3):
                    w.panel(s, z, 3.55, .13 if z != 9.7 else .5, SASH, .15)
            for off in (-1, 1):
                pane(w, s + off, 14.1, 1.35, 2.4)
    for i in range(6):
        pier(w, min(max(i * unit, .5), w.length - .5), 0, 16.8, .95, .4, STONE)
    w.box(w.length / 2, 5.15, w.length, .5, .4, TRIM, .1)
    w.box(w.length / 2, 17.15, w.length, 1.2, .75, TRIM, .1)
    if w.model.detail:
        for i in range(38):
            w.box((i + .5) * w.length / 38, 16.8, .32, .35, .35, TRIM, .28)


def trinity(w):
    """The rear base is plain, with service openings and vents."""
    w.box(w.length / 2, 17.15, w.length, .9, .75, TRIM, .1)
    for s, width, h in ((4, 3.6, 3.4), (10.4, 2.2, 3), (18.4, 5, 3.8)):
        w.panel(s, -.2, width, h, SASH, .06)
    if w.model.detail:
        for i in range(5):
            w.panel((i + .5) * w.length / 5, 8.8, 2.6, 1.5, metal("77736b"), .06)
            w.panel((i + .5) * w.length / 5, 13.2, 2.6, 1.5, metal("77736b"), .06)


def build(m):
    ends, tower, neck = [1, 2, 2, 2, 1], [1, 2, 1], [0, 2, 0]

    # Base. Trinity Place falls away, so the stone continues below local ground.
    m.prism(SITE, -5, BASE, STONE, cap=False)
    base = m.walls(SITE)
    broadway(base[1])
    trinity(base[3])

    # Lower body wraps a south light court. Street fronts step back by pavilion.
    m.prism(SITE, BASE, 26.5, BRICK, cap=False)
    m.cap(rect(-9.1, -13.37, 8.1, -3.8), 26.5, ROOF)
    lower = [SITE[0], *COURT, *SITE[1:]]
    block(m, lower, 26.5, 56.1)
    middle = [(-25.7, -13.36), *COURT, SITE[1], SITE[2], (-25.7, 13.26)]
    block(m, middle, 56.1, 62.3)
    upper = [(-25.7, -13.36), *COURT, (25.5, -13.37), (26.1, 13.26), (-25.7, 13.26)]
    block(m, upper, 62.3, 77)
    for y0, y1 in ((-13.36, -9.4), (7.9, 13.26)):
        block(m, rect(-28.33, y0, -25.7, y1), 56.1, 58.6)
    block(m, [(25.5, -13.37), (27.65, -13.37), (27.9, -8.7), (25.6, -8.7)], 62.3, 65.8)
    block(m, [(26, 8.6), (28.76, 8.6), (29, 13.26), (26.1, 13.26)], 62.3, 65.8)

    bays(m.wall(SITE[3], SITE[0]), BASE, 56.1, ends)
    bays(m.wall(SITE[1], SITE[2]), BASE, 62.3, ends)
    bays(m.wall(upper[-1], upper[0]), 56.1, 77, ends)
    bays(m.wall(upper[5], upper[6]), 62.3, 77, ends)
    # Rooms on the court and above the low wing of 29 Broadway.
    bays(m.wall(COURT[0], COURT[1]), 27, 77, [2, 2], 3, posts=False)
    bays(m.wall(COURT[1], COURT[2]), 27, 77, [2, 2, 2], 3, posts=False)
    bays(m.wall(COURT[2], COURT[3]), 27, 77, [2, 2], 3, posts=False)
    bays(m.wall(COURT[3], (25.5, -13.37)), 27, 77, [2, 2, 2], 3)

    # The slim tower stands against the north line, with raised corner pavilions.
    shaft = rect(-20.6, -3.8, 19.7, 13.26)
    block(m, shaft, 77, 104.8)
    for ring in (rect(-20.6, -3.8, -14.4, 1.95), rect(-20.6, 6.9, -11.6, 13.26),
                 rect(13.5, -3.8, 19.7, 2.3), rect(10.7, 7.5, 19.7, 13.26)):
        block(m, ring, 104.8, 107.9)
    walls = m.walls(shaft)
    bays(walls[0], 77, 104.8, [1, 2, 2, 2, 2, 2, 1])
    bays(walls[1], 77, 104.8, tower, crest=.6)
    bays(walls[3], 77, 104.8, tower, crest=.6)

    collar = [(-18.5, -2.45), (17.8, -2.45), (17.8, 12), (10.7, 12), (10.7, 13.26),
              (-11.6, 13.26), (-11.6, 11.8), (-18.5, 11.8)]
    block(m, collar, 104.8, 115)
    for ring in (rect(-18.5, -2.45, -14.3, 1.9), rect(-18.5, 6.8, -14.8, 11.8),
                 rect(13.5, -2.45, 17.8, 2.2), rect(13.6, 7.3, 17.8, 12)):
        block(m, ring, 115, 118.3)
    sides = m.walls(collar)
    bays(sides[0], 104.8, 115, [0, 2, 2, 2, 2, 2, 0], crest=.5)
    bays(sides[1], 104.8, 115, neck, crest=.5)
    bays(sides[7], 104.8, 115, neck, crest=.5)

    # Chamfered crown, then the lift and tank houses.
    top = [(-17, 1.2), (-15.4, -.1), (14.4, -.1), (16, 1.5), (16, 8), (14.2, 9.6),
           (10.7, 9.6), (10.7, 13.26), (-11.6, 13.26), (-11.6, 9.2), (-15.3, 9.2), (-17, 7.4)]
    block(m, top, 115, 131.7)
    faces = m.walls(top)
    crown(faces[1], 5)
    crown(faces[3], 1)
    crown(faces[11], 1)
    house = rect(-10.1, 6.1, 8.7, 13.26)
    block(m, house, 131.7, 139.4)
    for i, w in enumerate(m.walls(house)):
        n = 5 if i % 2 == 0 else 2
        for j in range(n + 1):
            pier(w, min(max(j * w.length / n, .4), w.length - .4), 131.7, 140.1, .7, .45)
        for j in range(n):
            pane(w, (j + .5) * w.length / n, 134.2, 1.3, 1.8)
    block(m, rect(-3, 2.7, 2.5, 9.7), 131.7, 142.2, PALE)

    # Low plant seen from above. Sizes are estimates.
    for x, y, w, d, h in ((-13, 3.4, 3.2, 4, 1.7), (-7, 2.4, 4, 2.6, 1.4), (7, 2.6, 4.4, 3, 1.6), (12.4, 4.6, 2.6, 4, 1.9)):
        m.box(x, y, 131.7, w, d, h, metal("aaa79f"), bottom=False)
    m.beam((-6, 9.8, 139.4), (-6, 9.8, 143), .07, SASH, 3)
