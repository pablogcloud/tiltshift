"""29 Broadway. Plan coordinates run east along Morris Street from Trinity Place."""
from art import ashlar, glass, masonry, metal, room_window, warm

PLACE = dict(name="29 Broadway", at=[-74.0135897, 40.7061613], angle=-24.375,
             group="building", detail=62, replace=[[0, 0, 6, 6]],
             anchor=[-9, 7.6, 116], view=[4, -2, 60, 18.1, 42, -12])

STONE = ashlar("e8dec9")
TRIM = "f5ecda"
SHADE = "a59d8d"
BRICK = masonry("504e4f")
COURT = masonry("dbd0bc")
GRANITE = ashlar("8d8c8b")
PLINTH = "3e3f42"
BRONZE = metal("6f716f")
FRAME = metal("37393c")
ROOF = "d5cfc3"
PANE = "526674"
DARK = glass("354450")

STOREY = 3.32
FLOORS = [103.3 - STOREY * (i + 1) for i in range(27)]
WEST, PAVILION, EAST = (0, 15.8), (15.8, 27.9), (27.9, 55.3)
SHAFT = 5.5

# Everything standing at or above each level, from the city roof survey.
BACK = [(23, 11.4), (23.3, 25.23)]
TIERS = [
    (-2.6, 63.2, [(0, 0), (55, 0), (55.2, .6), (56.48, 8.9), *BACK, (2.6, 27.2), (.1, 1.2)]),
    (63.2, 73, [(0, 0), (44.5, 0), (44.5, 2.3), (53.5, 2.3), (53.5, 4.4), (54.1, 4.4),
                (54.6, 9), *BACK, (2.6, 27.2), (.1, 1.2)]),
    (73, 87, [(2.2, 2.4), (15.8, 2.4), (15.8, 1.2), (27.9, 1.2), (27.9, 2.5), (42.1, 2.5),
              (42.1, 5.1), (49.2, 5.1), (49.4, 9.4), *BACK, (4.1, 25.1), (3.1, 22.8)]),
    (87, 97, [(4.2, 4), (15.8, 4), (15.8, 2.4), (27.9, 2.4), (27.9, 5), (40.1, 5),
              (40.1, 5.4), (44.4, 5.4), (44.9, 9.7), *BACK, (5.7, 25), (5, 20.5)]),
    (97, 103.3, [(5.5, 5.6), (15.8, 5.6), (15.8, 4.4), (27.9, 4.4), (27.9, 6), (39, 6),
                 (39.2, 10.2), *BACK, (12.2, 25), (12.1, 23.2), (6.7, 23.2), (5, 16)]),
    (103.3, 111, [(11.6, 11.3), (22.7, 11.3), (23.05, 24.9), (15.8, 24.9), (15.7, 23),
                  (12.2, 23)]),
    (111, 115.65, [(15.6, 16.3), (22.8, 16.3), (23.05, 24.9), (15.8, 24.9)]),
]


def P(u, v):
    return u - 28.0, v - 12.36


def ring(points):
    return [P(*p) for p in points]


def ground(u):
    """The sidewalk climbs from Trinity Place to Broadway."""
    return -1.9 + 3.3 * u / 56


class Face:
    """A wall addressed by its survey coordinate, so storeys and bays line up."""

    def __init__(self, m, a, b):
        self.m, self.w = m, m.wall(P(*a), P(*b))
        du, dv = b[0]-a[0], b[1]-a[1]
        self.axis = 0 if abs(du) > abs(dv) else 1
        self.start = a[self.axis]
        self.rate = (du, dv)[self.axis] / self.w.length
        self.side = ("south" if du > 0 else "north") if self.axis == 0 else ("east" if dv > 0 else "west")
        self.lo, self.hi = sorted((a[self.axis], b[self.axis]))

    def s(self, c):
        return (c-self.start) / self.rate

    def panel(self, c, z, w, h, tint, out):
        self.w.panel(self.s(c), z, w, h, tint, out)

    def strip(self, lo, hi, z, h, tint, out):
        lo, hi = max(lo, self.lo), min(hi, self.hi)
        if hi-lo > .2:
            self.panel((lo+hi)/2, z, (hi-lo)/abs(self.rate)+2*out, h, tint, out)
        return lo, hi

    def holds(self, c, half):
        return self.lo+half <= c <= self.hi-half


def room(f, c, z, width, h, panes, out, separate=False):
    """A tenant bay. Each sash is one room, lit alike in both detail levels."""
    each = width / panes
    for i in range(panes):
        x = c+(i-(panes-1)/2)*each
        paint = room_window(PANE, *f.w.pt(f.s(x), z))
        if f.m.detail or separate or paint.kind == 67:
            f.panel(x, z, each-.14, h, paint, out)
    if f.m.detail:
        f.panel(c, z+h*.5, width-.1, .07, FRAME, out+.04)


def banded(f, zone, count, z):
    f.strip(*zone, z+.86, 1.82, BRICK, .06)
    pitch = (zone[1]-zone[0])/count
    for i in range(count):
        c = zone[0]+(i+.5)*pitch
        if f.holds(c, 1.6):
            room(f, c, z+.92, 2.9, 1.7, 2, .13)


def ribs(f, c, low, top):
    """Beaded edge of the vertical bays."""
    if not f.holds(c, .2):
        return
    f.w.box(f.s(c), low, .42, .3, top-low, TRIM)
    if f.m.detail:
        z = low+.5
        while z < top-.6:
            f.panel(c, z, .3, .34, SHADE, .2)
            z += STOREY/2


def column(f, c, z, width):
    """Window and fluted spandrel in a vertical bay."""
    if f.holds(c, width/2):
        room(f, c, z+.92, width, 1.75, 1, .1, True)
        if f.m.detail:
            for d in (-.27, 0, .27):
                f.panel(c+d*width, z-.42, .2, 1.16, TRIM, .13)
            f.panel(c, z-.5, width, 1.3, SHADE, .07)


def crown(f, c, width, top):
    """Low stepped parapet above a vertical bay."""
    if f.holds(c, width/2):
        f.w.box(f.s(c), top, width, .7, .55, TRIM, -.36)
        f.w.box(f.s(c), top+.55, width*.55, .7, .5, TRIM, -.36)


def dress(f, low, top):
    long = f.hi-f.lo
    storeys = [z for z in FLOORS if z+.8 > max(low, 13) and z+2.7 < top]
    if f.side == "south":
        for z in storeys:
            banded(f, WEST, 4, z)
            banded(f, EAST, 6, z)
            for i in range(4):
                column(f, 17.95+i*2.6, z, 1.45)
        for c in (16.2, 27.5):
            ribs(f, c, max(low, 9.5), top)
        crown(f, 21.85, 7, top)
    elif f.side == "west":
        for z in storeys:
            banded(f, (0, 27.2), 6, z)
    elif f.side == "east" and f.lo < 9:
        for z in storeys:
            banded(f, (0, SHAFT), 1, z)
            if long > 3:
                column(f, 7.2, z, 1.45)
        if long > 3:
            for c in (5.95, 8.45):
                ribs(f, c, max(low, 9.6), top)
            crown(f, 7.2, 2.6, top)
    else:
        # Court walls are plain. A neighbor covers the lower party wall.
        clear = 24 if f.lo > 11 and f.side == "east" or f.hi > 30 else 76
        n = max(1, int(long/3.5))
        for z in storeys:
            if z > clear and long > 3:
                for i in range(n):
                    room(f, f.lo+(i+.5)*long/n, z+.92, 1.5, 1.7, 1, .08, True)
    if top < 104 and long > .5:
        f.strip(f.lo, f.hi, top-.34, .34, TRIM, .1)


def base(m):
    """Limestone ground floors, with tall metal-framed openings."""
    south, front = Face(m, (0, 0), (55, 0)), Face(m, (55.2, .6), (56.48, 8.9))
    west = Face(m, (2.6, 27.2), (.1, 1.2))
    bays = [(south, 2+i*3.92, ground(2+i*3.92)) for i in range(14)]
    bays += [(west, 3.4+i*4.1, -1.9) for i in range(6)] + [(front, 3, 1.4)]
    for i, (f, c, g) in enumerate(bays):
        f.panel(c, g+.75, 2.65, 8.5-g-.75, BRONZE, .07)
        shop = warm("8a7a60") if i % 5 == 2 or f is front else DARK
        f.panel(c, g+.95, 2.35, 2.75, shop, .13)
        if m.detail:
            for d in (-.8, 0, .8):
                f.panel(c+d, 5.2, .68, 3.05, DARK, .13)
        else:
            f.panel(c, 5.2, 2.3, 3.05, DARK, .16)
        for d in (-.85, .85):
            room(f, c+d, 10, 1.25, 2, 1, .09, True)
    if m.detail:
        for f in (south, west, front):
            f.strip(f.lo, f.hi, 9.15, .16, SHADE, .05)
            f.strip(f.lo, f.hi, 13.35, .2, SHADE, .05)
        for i in range(14):
            south.panel(2+i*3.92, ground(2+i*3.92)-1.4, 3.92, 2.05, PLINTH, .05)


def entrance(m):
    f = Face(m, (55.2, .6), (56.48, 8.9))
    c, z = 7.2, 1.3
    f.panel(c, z, 2.35, 7, "2b2a2a", .06)
    f.panel(c, z+.05, 1.9, 2.7, warm("806a4c"), .1)
    f.w.box(f.s(c), 5.4, .42, .42, 1.15, warm("ffd08a"), .3)
    for side in (-1, 1):
        f.w.box(f.s(c+side*1.38), z, .46, .75, 7.5, TRIM)
        if m.detail:
            for i in range(9):
                f.panel(c+side*1.38, z+.5+i*.75, .4, .3, SHADE, .41)
            m.column(*f.w.xy(f.s(c+side*1.38), .2), z+7.5, .3, .5, TRIM, 8)
    f.w.box(f.s(c), 8.3, 2.4, .8, 1.3, STONE)
    if m.detail:
        for i in range(5):
            f.w.box(f.s(c+(i-2)*.26), 8, .17, 1.05, 1.9, TRIM)
    # Two poles, one with a flag, stand out over Broadway.
    for d in (-1.5, 1.5):
        s = f.s(c+d)
        m.beam(f.w.pt(s, 12), f.w.pt(s, 15, 4), .06, metal("c4c5c2"), 4)
    s = f.s(c-1.5)
    for i in range(5):
        a, b = 1.75+i*.42, 1.75+(i+1)*.42
        tint = "a9363c" if i % 2 == 0 else "ebe6dc"
        q = [f.w.pt(s, 12+a*.75-2.1, a), f.w.pt(s, 12+b*.75-2.1, b),
             f.w.pt(s, 12+b*.75-.05, b), f.w.pt(s, 12+a*.75-.05, a)]
        m.quad(*q, tint)
        m.quad(*q[::-1], tint)
    if m.detail:
        for d in (-.05, .05):
            q = [f.w.pt(s+d, 12+a*.75-e, a) for a, e in ((2.7, 1), (3.85, 1), (3.85, .05), (2.7, .05))]
            m.quad(*(q if d > 0 else q[::-1]), "34466b")
            m.quad(*(q[::-1] if d > 0 else q), "34466b")


def wing(m):
    """Low north wing on Broadway, with its granite shopfront and roof plant."""
    m.prism(ring([(23.1, 11.4), (56.48, 8.9), (58.3, 21.9), (23.2, 25.24)]), -1, 23.3, STONE, ROOF)
    f = Face(m, (56.48, 8.9), (58.3, 21.9))
    f.strip(9.1, 21.8, .8, 8.2, GRANITE, .05)
    f.panel(15.4, 1.5, 10.6, 3.1, DARK, .11)
    f.panel(15.4, 1.6, 4.2, 2.8, warm("a08d6c"), .16)
    f.panel(15.4, 4.75, 10.8, .95, "8b4b46", .2)
    f.panel(15.4, 5.95, 10.6, 2.3, DARK, .11)
    for k in range(4):
        z = 9.3+k*3.4
        f.strip(9.1, 21.8, z+.8, 1.85, BRICK, .06)
        for i in range(3):
            room(f, 11.2+i*4.2, z+.87, 3.4, 1.7, 3, .13)
    f.strip(8.9, 21.9, 22.95, .35, TRIM, .1)
    if m.detail:
        for i in range(7):
            f.panel(10.1+i*1.767, 1.5, .1, 6.7, FRAME, .22)
    for u, v, w, d, top in [(26.2, 14.6, 5.2, 5.6, 26), (41.7, 16.6, 4, 4.6, 27),
                            (50.8, 15.8, 6.2, 4.4, 27)]:
        x, y = P(u, v)
        m.box(x, y, 23.3, w, d, top-23.3, metal("a7a8a3"), -.08, bottom=False)
        if m.detail:
            for e in (-.25, .25):
                m.column(x+e*w, y, top, .75, .18, FRAME, 8)


def roof(m):
    x, y = P(41.3, 8)
    m.box(x, y, 97, 2.2, 1.9, 1.7, metal("9a9c99"), bottom=False)
    x, y = P(13.9, 24)
    m.column(x, y, 103.3, .95, 3.2, "a48678", 10)
    if m.detail:
        for u, v in [(17.5, 13.2), (20.6, 13.4)]:
            m.box(*P(u, v), 111, 1.2, 1.2, .7, metal("9a9c99"), bottom=False)
        m.box(*P(46.6, 7.9), 87, .9, .9, .7, SHADE, bottom=False)


def build(m):
    for low, top, plan in TIERS:
        m.prism(ring(plan), low, top, STONE if top < 104 else COURT, ROOF)
        for a, b in zip(plan, plan[1:]+plan[:1]):
            if abs(a[0]-b[0])+abs(a[1]-b[1]) > .3:
                dress(Face(m, a, b), low, top)
    base(m)
    entrance(m)
    wing(m)
    roof(m)
