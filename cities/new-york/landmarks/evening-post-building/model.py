"""The former New York Evening Post headquarters, two stepped brick towers
around a light court, crowned with coloured terra cotta.

Local axes follow the block: +X towards Washington Street, +Y towards Carlisle
Street. Every tier below uses the City's surveyed roof altitude.
"""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="New York Evening Post Building", at=[-74.0145046, 40.7090336], angle=-16.36,
             group="tower", detail=52, view=[-8, 0, 37, 18.15, 55, 80],
             anchor=[-16, 5, 80], replace=[[0, 0, 9, 9]])

BRICK, SHADE = brick("9c8570"), "84705f"
CLAY, PALE = "c3aa8c", "d9c3a3"
LIME, GRANITE = ashlar("dbd3c3"), "ab9686"
ROOF, DECK = "a9a49b", "bdb4a5"
BLUE, GOLD, CREAM = "47699b", "d9bd5a", "e8dfbf"
BRONZE, GREEN = metal("6b5140"), "2a6652"
PANES = ("5c7383", "6b8290", "4f6574")

BASE, LEDGE = 10.8, 15.2
SITE = [(-26.8, -14.8), (0, -14.9), (0, -23.4), (26.6, -23.5), (26.6, 13.1),
        (-25.6, 25.3), (-26.5, 24.2)]


def pane(w, s, z, k=0):
    return room_window(PANES[k % 3], *w.pt(s, z))


def bays(m, a, b, z, top, n, floors, *, piers=True, frieze=False, cap=True):
    """One wall of repeated sash windows. Openings stay put at both scales."""
    w = m.wall(a, b)
    m.quad(w.pt(0, z), w.pt(w.length, z), w.pt(w.length, top), w.pt(0, top), BRICK)
    if cap:
        parapet(w, top)
    if not n:
        return w
    step, h = w.length/n, (top-z)/floors
    wide = min(1.62, step*.56)
    for j in range(floors):
        for i in range(n):
            s, y = step*(i+.5), z+h*j+.85
            w.panel(s, y, wide, 2.02, pane(w, s, y, i+j), .05)
            if m.detail:
                w.panel(s, y-.17, wide+.22, .17, PALE, .09)
                w.panel(s, y+1.0, wide, .09, "4b4a48", .08)
    if m.detail and piers:
        for i in range(n+1):
            s = min(max(step*i, .42), w.length-.42)
            w.box(s, z, .74, .26, top-z+(.55 if cap else 0), BRICK, .13, top=PALE)
    if frieze:
        for i in range(n):
            w.panel(step*(i+.5), top-.72, wide, .74, "7f97ab", .07)
            if m.detail:
                for t in (-.3, 0, .3):
                    w.panel(step*(i+.5)+t*wide, top-.6, .16, .5, CREAM, .1)
    return w


def parapet(w, z, h=1.0, tint=CLAY):
    """Terra cotta coping, kept at a distance for the stepped skyline."""
    w.box(w.length/2, z-.35, w.length, .42, h+.35, tint, -.12)


def tile(w, s, z, width, h):
    """An abstract blue and gold ceramic panel."""
    w.panel(s, z, width, h, BLUE, .14)
    n = max(1, round(width/h))
    for i in range(n):
        c, r = s+width*((i+.5)/n-.5), h*.42
        y = z+h/2
        w.model.quad(w.pt(c, y-r, .19), w.pt(c+r, y, .19), w.pt(c, y+r, .19), w.pt(c-r, y, .19), GOLD)
        if w.model.detail:
            r *= .42
            w.model.quad(w.pt(c, y-r, .23), w.pt(c+r, y, .23), w.pt(c, y+r, .23), w.pt(c-r, y, .23), CREAM)


def arcade(m, a, b, n, z=54.7, top=63.9):
    """Two storeys under round arches, then a ceramic frieze."""
    w = bays(m, a, b, z, top, 0, 1)
    step = w.length/n
    wide = min(1.62, step*.56)
    for i in range(n):
        s = step*(i+.5)
        w.panel(s, z+.75, wide, 1.95, pane(w, s, z, i), .05)
        if m.detail:
            w.arch(s, z+3.05, wide+.72, 3.65, CLAY, .06, 7)
            w.panel(s, z+2.75, wide, .85, SHADE, .1)
        w.arch(s, z+3.75, wide, 2.55, pane(w, s, z+3.75, i), .13, 6 if m.detail else 3)
    if m.detail:
        for i in range(n+1):
            s = min(max(step*i, .4), w.length-.4)
            # The ceramic runs clear of the middle columns.
            inner = i == 2 if n == 4 else 0 < i < n
            w.box(s, z, .66, .34, 5.6 if inner else top-z+1.15, BRICK, .17, top=PALE)
    if n > 3:
        tile(w, step*.5, top-2.05, step*.62, 1.6)
        tile(w, w.length/2, top-2.05, step*(n-2)-1, 1.6)
        tile(w, w.length-step*.5, top-2.05, step*.62, 1.6)
    else:
        tile(w, w.length/2, top-2.05, w.length-1.3, 1.6)


def pavilion(m, a, b, z=54.7, top=63.9):
    """A solid corner that rises above the arcade beside it."""
    w = bays(m, a, b, z, top, 0, 1, cap=False)
    c = w.length/2
    w.box(c, top-2.3, w.length, .5, 4.2, CLAY, -.15)
    for y in (.75, 4.25):
        w.panel(c, z+y, 1.45, 2, pane(w, c, z+y), .05)
    if m.detail:
        for s in (.3, w.length-.3):
            w.box(s, z-2.6, .6, .3, top-z+.9, CLAY, .12)
    tile(w, c, top+.2, w.length-.8, 1.2)


def plain(m, a, b, z, top, cap=True):
    return bays(m, a, b, z, top, 0, 1, cap=cap)


def base(m):
    m.prism(SITE, -2, BASE, LIME, cap=False)
    # South and light-well walls touch the neighbouring lots.
    fronts = ((3, (.36, .53, .69, .86), 2.7), (4, (.1, .27, .44, .61, .78, .92), 2.7))
    walls = m.walls(SITE)
    west = m.wall((-26.5, 24.2), (-26.8, -14.8))
    for w, spots, wide in [(walls[i], s, d) for i, s, d in fronts]+[(west, (.09, .24, .37, .5, .63, .76), 2.7)]:
        w.panel(w.length/2, -.6, w.length, 2.4, GRANITE, .06)
        w.box(w.length/2, BASE-1.0, w.length+.3, .45, .4, PALE, .12)
        w.box(w.length/2, BASE-.05, w.length, .34, .85, LIME, .06)
        for f in spots:
            s = w.length*f
            w.panel(s, 1.8, wide+.5, 6.9, PALE, .09)
            for k, x in enumerate((-.25, .25)):
                w.panel(s+x*wide, 2.0, wide*.47, 2.75, pane(w, s+x, 2, k), .15)
                w.panel(s+x*wide, 5.7, wide*.47, 2.7, pane(w, s+x, 5.7, k), .15)
            w.panel(s, 4.75, wide, .95, BRONZE, .15)
            if m.detail:
                w.panel(s, 2.0, .14, 6.4, BRONZE, .2)
                w.panel(s, 7.3, wide, .12, BRONZE, .2)
        if m.detail:
            for i in range(round(w.length/1.5)):
                w.panel(1.5*i+.7, BASE+.08, .62, .5, "aea38f", .26)
    # Washington Street portal in dark green stone, with a blank canopy.
    w = walls[3]
    s = w.length*.19
    w.panel(s, .1, 6.4, 8.8, "42574d", .12)
    w.panel(s, .3, 5.2, 7.7, BRONZE, .16)
    for x in (-1.7, 0, 1.7):
        w.panel(s+x, .4, 1.4, 2.8, room_window(PANES[2], *w.pt(s+x, .4)), .2)
        w.panel(s+x, 5, 1.4, 2.6, room_window(PANES[0], *w.pt(s+x, 5)), .2)
    awning(w, s, 3.4)
    # West Street entrance in the south wing.
    s = west.length*.9
    west.panel(s, .1, 4.4, 8.4, PALE, .1)
    west.panel(s, .2, 3.8, 7.9, BRONZE, .15)
    west.panel(s, .3, 3.3, 2.7, glass("394a50"), .2)
    west.panel(s, 4.8, 3.3, 2.8, room_window(PANES[1], *west.pt(s, 4.8)), .2)
    awning(west, s, 3.1)


def awning(w, s, out):
    """Shallow barrel canopy on two posts, left blank."""
    m, n = w.model, 6 if w.model.detail else 2
    path = [(s-2.4+4.8*i/n, 3.0+1.1*(1-(2*i/n-1)**2)) for i in range(n+1)]
    for (p, z), (q, y) in zip(path, path[1:]):
        m.quad(w.pt(p, z, .1), w.pt(p, z, out), w.pt(q, y, out), w.pt(q, y, .1), GREEN)
        m.quad(w.pt(p, 2.75, out), w.pt(q, 2.75, out), w.pt(q, y, out), w.pt(p, z, out), GREEN)
    if m.detail:
        for x in (-2.3, 2.3):
            m.column(*w.xy(s+x, out-.1), 0, .06, 2.9, metal("a3895a"), 5)
    m.light(*w.xy(s, out*.6), 2.6, 4.5, "ffc98a")


def lower(m):
    """Street wings around the court, up to eight or nine storeys."""
    n, e = (8.5, 17.33), (-7.5, 21.07)
    f = BASE
    bays(m, (-26.6, -6), (-26.8, -14.8), f, 28.8, 3, 5)
    bays(m, (-26.8, -14.8), (-16.5, -14.9), f, 28.8, 3, 5, piers=False)
    plain(m, (17.9, -23.45), (26.6, -23.5), f, 29.5)
    bays(m, (26.6, -23.5), (26.6, -18.7), f, 29.5, 2, 5)
    bays(m, (26.6, -18.7), (26.6, 6.3), f, 33.4, 8, 6, frieze=True)
    bays(m, (26.6, 6.3), (26.6, 13.1), f, 29.9, 2, 5)
    plain(m, (20.9, -18.7), (26.6, -18.7), 29.5, 33.4)
    plain(m, (26.6, 6.3), (20.9, 6.3), 29.9, 33.4)
    bays(m, (26.6, 13.1), n, f, 29.9, 6, 5)
    bays(m, n, (8.5, 6.3), f, 29.9, 3, 5, piers=False)
    bays(m, n, e, f, LEDGE, 5, 1)
    bays(m, e, (-7.5, 18.5), LEDGE, 30.1, 1, 4, piers=False)
    bays(m, e, (-25.6, 25.3), f, 30.1, 6, 5)
    plain(m, (-25.6, 25.3), (-26.5, 24.2), f, 30.1)
    bays(m, (-26.5, 24.2), (-26.6, 18.5), f, 30.1, 2, 5)
    bays(m, (-5.1, -6.2), (-5.1, 11.9), f, LEDGE, 5, 1, piers=False)
    bays(m, (-5.1, 11.9), (8.5, 11.9), f, LEDGE, 4, 1, piers=False)

    m.cap([(-5.1, -6.2), (9.6, -6.2), (9.6, .3), (8.5, .3), (8.5, 11.9), (-5.1, 11.9)], f, ROOF)
    m.cap([(-7.5, -6.2), (-5.1, -6.2), (-5.1, 11.9), (8.5, 11.9), n, e], LEDGE, DECK)
    m.cap([(-26.8, -14.8), (-16.5, -14.9), (-16.5, -6), (-26.6, -6)], 28.8, ROOF)
    m.cap([(17.9, -23.45), (26.6, -23.5), (26.6, -18.7), (17.9, -18.7)], 29.5, DECK)
    m.cap([(20.9, -18.7), (26.6, -18.7), (26.6, 6.3), (20.9, 6.3)], 33.4, DECK)
    m.cap([(8.5, 6.3), (26.6, 6.3), (26.6, 13.1), n], 29.9, DECK)
    m.cap([(-7.5, 18.5), e, (-25.6, 25.3), (-26.5, 24.2), (-26.6, 18.5)], 30.1, ROOF)


def shafts(m):
    """The tall U, to the first upper setback near 55 m."""
    f, t = BASE, 54.7
    bays(m, (-26.6, 18.5), (-26.6, -6), f, t, 8, 12, frieze=True, cap=False)
    bays(m, (-26.6, -6), (-16.5, -6), 28.8, t, 3, 7, frieze=True)
    bays(m, (-16.5, -6), (-16.5, -14.9), 28.8, t, 3, 7, frieze=True, cap=False)
    bays(m, (-16.5, -14.9), (0, -14.9), f, 63.9, 5, 14, piers=False)
    bays(m, (0, -14.9), (0, -23.4), f, 70.7, 2, 16, piers=False)
    plain(m, (0, -23.4), (17.9, -23.45), f, 70.7)
    bays(m, (17.9, -23.45), (17.9, -18.7), 29.5, 70.7, 1, 11, piers=False)
    bays(m, (17.9, -18.7), (20.9, -18.7), 29.5, t, 1, 7)
    bays(m, (20.9, -18.7), (20.9, 6.3), 33.4, t, 8, 6, frieze=True)
    bays(m, (20.9, 6.3), (8.5, 6.3), 29.9, t, 4, 7, frieze=True)
    bays(m, (8.5, 6.3), (8.5, .3), f, t, 2, 12, piers=False, cap=False)
    plain(m, (8.5, .3), (9.6, .3), f, 63.9, False)
    bays(m, (9.6, .3), (9.6, -6.2), f, 63.9, 2, 14, piers=False)
    bays(m, (9.6, -6.2), (-7.5, -6.2), f, 63.9, 5, 14, piers=False)
    bays(m, (-7.5, -6.2), (-7.5, 18.5), LEDGE, t, 8, 11, piers=False, cap=False)
    bays(m, (-7.5, 18.5), (-26.6, 18.5), 30.1, t, 6, 7, frieze=True)
    # End returns where the upper shoulders step inside the main walls.
    for a, b in (((-26.6, 18.5), (-26.6, 15.4)), ((-26.6, -3.1), (-26.6, -6)),
                 ((8.5, 6.3), (8.5, 3.4)), ((-7.5, 15.4), (-7.5, 18.5))):
        parapet(m.wall(a, b), t)
    for x, y, u, v in ((-26.6, -6, -16.5, -3.1), (-26.6, 14.3, -7.5, 18.5), (-8.6, .1, -7.5, 11.8),
                       (18.7, -12.5, 20.9, .1), (17.9, -18.7, 20.9, -15.7), (8.5, 3.4, 20.9, 6.3)):
        m.cap([(x, y), (u, y), (u, v), (x, v)], t, DECK)


def shoulders(m):
    z, t = 54.7, 63.9
    # West Street: four arched bays between solid corners.
    pavilion(m, (-26.6, 15.4), (-26.6, 12.3))
    arcade(m, (-26.6, 12.3), (-26.6, 0), 4)
    pavilion(m, (-26.6, 0), (-26.6, -3.1))
    pavilion(m, (-26.6, -3.1), (-22.7, -3.1))
    arcade(m, (-22.7, -3.1), (-16.5, -3.1), 2)
    plain(m, (-16.5, -3.1), (-16.5, -6), z, t)
    arcade(m, (-16.5, -6), (-16.5, -14.9), 3)
    # North face, with the arcade a metre behind the corners.
    pavilion(m, (-7.5, 15.4), (-10.9, 15.4))
    plain(m, (-10.9, 15.4), (-10.9, 14.3), z, t)
    arcade(m, (-10.9, 14.3), (-22.3, 14.3), 4)
    plain(m, (-22.3, 14.3), (-22.3, 15.4), z, t)
    pavilion(m, (-22.3, 15.4), (-26.6, 15.4))
    # West side of the light court.
    bays(m, (-7.5, -6.2), (-7.5, .1), z, t, 2, 2, piers=False)
    plain(m, (-7.5, .1), (-8.6, .1), z, t)
    arcade(m, (-8.6, .1), (-8.6, 11.8), 4)
    plain(m, (-8.6, 11.8), (-7.5, 11.8), z, t)
    pavilion(m, (-7.5, 11.8), (-7.5, 15.4))
    # Washington Street.
    bays(m, (17.9, -18.7), (17.9, -15.7), z, 70.7, 1, 4, piers=False)
    pavilion(m, (17.9, -15.7), (20.9, -15.7))
    pavilion(m, (20.9, -15.7), (20.9, -12.5))
    plain(m, (20.9, -12.5), (18.7, -12.5), z, t)
    arcade(m, (18.7, -12.5), (18.7, .1), 4)
    plain(m, (18.7, .1), (20.9, .1), z, t)
    pavilion(m, (20.9, .1), (20.9, 3.4))
    pavilion(m, (20.9, 3.4), (17.6, 3.4))
    arcade(m, (17.6, 3.4), (8.5, 3.4), 3)
    plain(m, (8.5, 3.4), (8.5, .3), z, t)

    m.cap([(-26.6, -3.1), (-16.5, -3.1), (-16.5, -14.9), (0, -14.9), (0, -12.3), (17.9, -12.3),
           (17.9, -15.7), (20.9, -15.7), (20.9, -12.5), (18.7, -12.5), (18.7, .1), (20.9, .1),
           (20.9, 3.4), (8.5, 3.4), (8.5, .3), (9.6, .3), (9.6, -6.2), (-7.5, -6.2), (-7.5, .1),
           (-8.6, .1), (-8.6, 11.8), (-7.5, 11.8), (-7.5, 15.4), (-10.9, 15.4), (-10.9, 14.3),
           (-22.3, 14.3), (-22.3, 15.4), (-26.6, 15.4)], t, ROOF)


def crowns(m):
    z, t = 63.9, 73.4
    ring = [(-22.7, -.5), (-10.5, -.5), (-10.5, 12.5), (-22.7, 12.5)]
    for a, b in zip(ring, ring[1:]+ring[:1]):
        w = bays(m, a, b, z, t, 0, 1)
        step = (w.length-3.2)/4
        for i in range(4):
            s = 1.6+step*(i+.5)
            for y in (.8, 4.1):
                w.panel(s, z+y, 1.45, 2, pane(w, s, z+y, i), .05)
                if m.detail:
                    w.panel(s, z+y-.75, 1.45, .7, SHADE, .08)
        if m.detail:
            for i in range(5):
                w.box(1.6+step*i, z, .6, .28, 6.6, BRICK, .14, top=PALE)
        w.panel(w.length/2, t-2.85, w.length, 2.6, CLAY, .08)
        for s in (.75, w.length-.75):
            w.panel(s, z+3, 1.5, 3.7, CLAY, .08)
            tile(w, s+(.15 if s < 1 else -.15), t-1.95, 1.1, .8)
        tile(w, w.length/2, t-2.3, w.length-4, 1.4)
        w.box(w.length/2, t+.9, w.length-2.4, .42, .5, CLAY, -.12)
    m.cap(ring, t, DECK)
    # Enclosed roof tank with a shallow metal lid, east of centre.
    n = 20 if m.detail else 12
    m.column(-15, 6.6, t, 3.3, 2.7, metal("80766b"), n, cap=False)
    m.column(-15, 6.6, t+2.7, 3.5, 1.0, metal("c4ad91"), n, .25)
    m.box(-12.6, 1.4, t, 2.4, 2.4, 2.3, "c9c4b9", top=ROOF, bottom=False)
    if m.detail:
        for r in range(2):
            m.edge([(-15+3.32*c, 6.6+3.32*d) for c, d in
                    ((1, 0), (.707, .707), (0, 1), (-.707, .707), (-1, 0), (-.707, -.707), (0, -1), (.707, -.707))],
                   t+.8+r, .06, metal("514b45"), 3)

    # The south tower is plainer. Its two other sides come from the shafts.
    t = 70.7
    w = bays(m, (17.9, -12.3), (0, -12.3), z, t, 5, 2, piers=False)
    plain(m, (0, -12.3), (0, -14.9), z, t)
    plain(m, (17.9, -15.7), (17.9, -12.3), z, t)
    m.cap([(0, -23.4), (17.9, -23.45), (17.9, -12.3), (0, -12.3)], t, ROOF)
    m.box(9.75, -16.1, t, 7.1, 3.1, 6.3, metal("7fa19d"), top="9db5b0", bottom=False)
    if m.detail:
        for a, b in (((6.2, -17.65), (13.3, -17.65)), ((13.3, -14.55), (6.2, -14.55))):
            w = m.wall(a, b)
            for j in range(1, 6):
                w.panel(3.55, t+j, 6.9, .28, metal("5f827f"), .05)

    m.box(-14, -12.4, z, 2.9, 2.9, 2.6, BRICK, top=ROOF, bottom=False)
    for x, y, a, b, h in ((-9.2, -9.8, 1.8, 1.2, 1.3), (-5.4, -9.4, 2.2, 1.4, 1.5), (-2.6, -11.4, 1.5, 2.2, 1.4),
                          (13.6, -2.4, 2.4, 1.6, 1.6), (13.2, -7.2, 1.7, 2.4, 1.3)):
        m.box(x, y, z, a, b, h, metal("b9bdba"), bottom=False)
    if m.detail:
        for x, y, h in ((-22.4, -10.2, 28.8), (-19.6, -11.4, 28.8), (23.8, -4, 33.4), (23.8, -11, 33.4)):
            m.box(x, y, h, 1.7, 1.2, 1.1, metal("b9bdba"), bottom=False)


def build(m):
    base(m)
    lower(m)
    shafts(m)
    shoulders(m)
    crowns(m)
