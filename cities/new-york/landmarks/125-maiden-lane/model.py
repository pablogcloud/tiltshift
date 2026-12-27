"""125 Maiden Lane (Water Street Plaza), a ribbed brick block with stepped upper floors."""
from art import brick, glass, metal, room_window, warm

# Local x follows Maiden Lane toward Water Street. Local -y faces Maiden Lane.
PLACE = dict(name="125 Maiden Lane", at=[-74.0062535, 40.7066127], angle=-44.67,
             group="tower", view=[4, 0, 33, 18.2, 39, -42], detail=80,
             anchor=[0, -3, 73], replace=[[0, 0, 24, 10]])

SW, SE, NE, NW = (-35.03, -12.83), (36.42, -12.83), (37.77, 11.68), (-37.44, 13.51)
# The Fletcher Street wall splits where its middle rises two storeys higher.
NB, NA = (11.3, 12.32), (-11.6, 12.88)

BRICK = brick("c6beb1")
SPANDREL = "72767a"
PALE = "dcd5c8"
LIMESTONE = "b4aa9b"
GRANITE = "8c8881"
STEEL = metal("a9aaa9")
FRAME = metal("5b6064")
DARK = glass("34424d")
BLIND = glass("77838a")
DECK = "8f8d89"

STOREY = 3.5
WINDOW = 1.95
LOWER = [8.05 + STOREY*i for i in range(9)]
SETBACK = [39.75, 42.85, 46.2]
CROWN = [50.0, 53.4]
REVEAL = .25


def rooms(m, wall, sills, n, margin, share=.47):
    """One dark band per floor sits behind the piers. Lit rooms stay separate."""
    pitch = (wall.length-2*margin)/n
    for f, z in enumerate(sills):
        wall.panel(wall.length/2, z, wall.length-.5, WINDOW, DARK, .04-REVEAL)
        for j in range(n):
            s = margin+(j+.5)*pitch
            paint = room_window("7d8585", *wall.pt(s, z))
            on = paint.kind == 67
            if on:
                wall.panel(s, z, pitch*share, WINDOW, paint, .08-REVEAL)
            if m.detail:
                if not on and (j*7+f*5+j*f) % 6 == 0:
                    wall.panel(s, z+WINDOW*.5, pitch*share, WINDOW*.5, BLIND, .08-REVEAL)
                wall.panel(s, z+WINDOW*.47, pitch*share, .09, FRAME, .12-REVEAL)


def piers(m, wall, z, top, n, margin, share=.47):
    pitch = (wall.length-2*margin)/n
    half = pitch*share/2
    marks = [margin+(j+.5)*pitch for j in range(n)]
    starts = [0]+[s+half for s in marks]
    ends = [s-half for s in marks]+[wall.length]
    for i, (a, b) in enumerate(zip(starts, ends)):
        wall.panel((a+b)/2, z, b-a, top-z, BRICK, 0)
        if i:
            m.quad(wall.pt(a, z, -REVEAL), wall.pt(a, z), wall.pt(a, top), wall.pt(a, top, -REVEAL), BRICK)
        if i < n:
            m.quad(wall.pt(b, z), wall.pt(b, z, -REVEAL), wall.pt(b, top, -REVEAL), wall.pt(b, top), BRICK)
        # Short pale stone strips mark the head of each brick pier.
        if m.detail:
            for s in ((a+.17, b-.17) if 0 < i < n else ((b-.17,) if i == 0 else (a+.17,))):
                wall.panel(s, top-1.75, .24, 1.6, PALE, .035)


def facade(m, wall, z, deck, top, sills, n, margin):
    m.quad(wall.pt(0, z, -REVEAL), wall.pt(wall.length, z, -REVEAL),
           wall.pt(wall.length, deck, -REVEAL), wall.pt(0, deck, -REVEAL), SPANDREL)
    rooms(m, wall, sills, n, margin)
    piers(m, wall, z, top-.16, n, margin)
    parapet(wall, deck, top)


def parapet(wall, deck, top):
    wall.box(wall.length/2, deck, wall.length, .3, top-.16-deck, SPANDREL, -REVEAL-.15, top=False)
    wall.box(wall.length/2, top-.16, wall.length, .58, .16, PALE, -.27)


def shopfront(m, wall, n, skip=None):
    """Street level: granite sill, blank steel fascia and widely spaced steel piers."""
    L = wall.length
    wall.panel(L/2, .75, L, 2.85, glass("3b4950"), -.3)
    wall.box(L/2, -.6, L, .32, 1.35, GRANITE, -.16)
    wall.box(L/2, 3.55, L, .4, .85, STEEL, -.17)
    pitch = L/n
    for j in range(n+1):
        s = min(max(j*pitch, .7), L-.7)
        if not skip or not skip[0] < s < skip[1]:
            wall.box(s, .75, 1.4 if j in (0, n) else .75, .3, 2.8, STEEL, -.16, top=False)
        if j == n:
            break
        s = (j+.5)*pitch
        if skip and skip[0]-2 < s < skip[1]+2:
            continue
        if (j*5+n) % 7 in (1, 4):
            wall.panel(s, .85, pitch-1.1, 2.55, warm("c9bfa0"), -.25)
        if m.detail:
            wall.box(s, .75, .1, .1, 2.8, FRAME, -.22, top=False)
    # Two-storey limestone base, with plain punched windows above the fascia.
    wall.panel(L/2, 4.4, L, 3.15, LIMESTONE, 0)


def second_floor(m, wall, n, margin, skip=None):
    pitch = (wall.length-2*margin)/n
    for j in range(n):
        s = margin+(j+.5)*pitch
        if skip and skip[0]-.8 < s < skip[1]+.8:
            continue
        paint = room_window("7d8585", *wall.pt(s, 4.75))
        wall.panel(s, 4.75, pitch*.47, WINDOW, paint if paint.kind == 67 else DARK, .035)
        if m.detail:
            wall.panel(s, 4.75+WINDOW*.47, pitch*.47, .09, FRAME, .07)


def flag(m, wall, s):
    foot, tip = wall.pt(s, 5.5, .4), wall.pt(s, 10.4, 1.9)
    m.beam(foot, tip, .055, metal("c9c9c4"), 4)

    def cloth(a, b, lo, hi, paint, lift):
        # The cloth hangs down from the pole and is drawn on both faces.
        def at(u, v, side):
            return wall.pt(s-u*1.35, 10.1-v*2.3-u*.75, 1.8-v*.62+side)
        for side, flip in ((lift, False), (-lift, True)):
            q = [at(a, hi, side), at(a, lo, side), at(b, lo, side), at(b, hi, side)]
            m.quad(*(q if flip else q[::-1]), paint)

    cloth(0, 1, 0, 1, "b8413f", .012)
    if m.detail:
        for i in range(3):
            cloth((2*i+1)/7, (2*i+2)/7, 0, 1, "eee9df", .025)
    cloth(0, .55, 0, .42, "34466f", .04)


def entrance(m, wall):
    """Two-storey granite portal with three gridded bays and blank steel panels."""
    c = wall.length/2
    width = 21
    for side in (-1, 1):
        wall.box(c+side*(width/2-.75), -.6, 1.5, .75, 8.4, GRANITE, .025)
    wall.box(c, 6.35, width-3, .75, 1.45, GRANITE, .025)
    wall.panel(c, 0, width-3, 6.35, glass("52636a"), .06)
    for side in (-1, 1):
        wall.box(c+side*3.25, 0, 1.3, .3, 6.35, STEEL, .2, top=False)
        bay = c+side*6.45
        wall.box(bay, 2.75, 5.1, .28, .85, STEEL, .2)
        wall.panel(bay, .1, 4.3, 2.5, warm("d8c7a0"), .09)
    wall.box(c, 5.35, 5.2, .28, 1, STEEL, .2)
    wall.panel(c, .1, 5, 5.1, warm("d3c5a5"), .09)
    if m.detail:
        for mid, w, lo, hi in ((c-6.45, 5.1, 3.6, 6.35), (c, 5.2, .1, 5.35), (c+6.45, 5.1, 3.6, 6.35)):
            for k in range(1, 5):
                wall.panel(mid-w/2+k*w/5, lo, .08, hi-lo, FRAME, .13)
            z = lo+.92
            while z < hi-.3:
                wall.panel(mid, z, w, .08, FRAME, .14)
                z += .92
        for side in (-1, 1):
            for k in (-1, 0, 1):
                wall.panel(c+side*6.45+k*1.4, .1, .09, 2.6, FRAME, .13)
    for side in (-1, 1):
        flag(m, wall, c+side*(width/2-.75))


def enclosure(m):
    """Cooling-tower screen: the brick ribs continue past open upper rows."""
    x0, x1, y0, y1 = -9.6, 9.5, -8.6, 2.2
    floor, top = 60.5, 68.7
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    walls = m.walls(ring)
    for wall, n in zip(walls[:2]+walls[3:], (6, 3, 3)):
        z = 49 if n == 6 else 56.6
        sills = CROWN+[57.3] if n == 6 else [57.3]
        m.quad(wall.pt(0, z, -REVEAL), wall.pt(wall.length, z, -REVEAL),
               wall.pt(wall.length, floor, -REVEAL), wall.pt(0, floor, -REVEAL), SPANDREL)
        rooms(m, wall, sills, n, .45)
        pitch = (wall.length-.9)/n
        for j in range(n+1):
            a = .45+(j-.265)*pitch if j else 0
            b = .45+(j+.265)*pitch if j < n else wall.length
            wall.box((a+b)/2, z, b-a, .42, top-z-.15, BRICK, -.21, top=False)
        for lo, hi in ((62.15, 63.35), (65.15, 66.15), (67.85, 68.55)):
            wall.box(wall.length/2, lo, wall.length-.1, .26, hi-lo, SPANDREL, -.22)
        wall.box(wall.length/2, top-.15, wall.length, .5, .15, PALE, -.24)
    north = walls[2]
    north.box(north.length/2, floor, north.length, .42, top-floor, BRICK, -.21, top=PALE)
    m.cap([(x0+.2, y0+.2), (x1-.2, y0+.2), (x1-.2, y1-.2), (x0+.2, y1-.2)], floor, "77787a")
    for x in (-2.75, 3.35):
        m.box(x, -3.75, floor, 4.7, 5.9, 5.9, "a3a7a5", top="959a99", bottom=False)
        m.column(x, -3.75, floor+5.9, 1.95, .9, "a9adaa", 16 if m.detail else 8,
                 cap=glass("30363a"))
        if m.detail:
            m.column(x, -3.75, floor+6.8, .42, .14, "9da19f", 8)
            for k in range(4):
                m.box(x, -3.75, floor+6.83, 3.5, .3, .05, "6f7576", k*.7854, bottom=False)
            for y in (-6.72, -.78):
                for k in range(4):
                    m.box(x, y, floor+.9+k*1.15, 4.3, .06, .5, "747b7c", bottom=False)


def roof(m):
    # Lift and stair housings behind the cooling-tower screen.
    core = [(-11.6, -1.6), (11.3, -1.6), (11.3, 9.2), (-11.6, 9.2)]
    m.prism(core, 49, 63.8, BRICK, cap=DECK)
    for wall in m.walls(core)[1:]:
        wall.box(wall.length/2, 63.8, wall.length, .32, .6, PALE, -.16)
    north = m.walls(core)[2]
    rooms_wall = m.wall(north.xy(0, REVEAL), north.xy(north.length, REVEAL))
    pitch = north.length/7
    for f, z in enumerate((50, 53.4, 57.3)):
        for j in range(7):
            if m.detail or room_window(SPANDREL, *rooms_wall.pt((j+.5)*pitch, z)).kind == 67:
                north.panel((j+.5)*pitch, z, 1.5, WINDOW,
                            room_window("7d8585", *rooms_wall.pt((j+.5)*pitch, z)), .05)
    m.box(-.175, 5.2, 63.8, 7.85, 8.08, 6.4, BRICK, top=DECK, bottom=False)
    for wall in m.walls([(-4.1, 1.16), (3.75, 1.16), (3.75, 9.24), (-4.1, 9.24)]):
        wall.box(wall.length/2, 70.2, wall.length, .3, .7, PALE, -.15)
    m.box(-13.35, 1.55, 56.6, 3.5, 6.3, 3.9, BRICK, top=DECK, bottom=False)
    m.box(13.15, 3.5, 49, 3.7, 10.2, 12, BRICK, top=DECK, bottom=False)

    # Recent pitched pavilion on the Pearl Street end. Its height is estimated.
    x0, x1, xm, y0, y1, z, eave, ridge = -28.4, -19.4, -23.9, -7.4, 5.6, 56.6, 59, 60.5
    m.quad((x0, y0, eave), (xm, y0, ridge), (xm, y1, ridge), (x0, y1, eave), "6f7275")
    m.quad((xm, y0, ridge), (x1, y0, eave), (x1, y1, eave), (xm, y1, ridge), "b3b0a8")
    m.sides([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)],
            eave, glass("657178"))
    m.tri((x0, y0, eave), (x1, y0, eave), (xm, y0, ridge), "aaa79f")
    m.tri((x1, y1, eave), (x0, y1, eave), (xm, y1, ridge), "aaa79f")
    if m.detail:
        for y in (y0, y1):
            for k in range(4):
                m.box(x0+k*3, y, z, .14, .14, 2.4, FRAME, bottom=False)
        for x in (x0, x1):
            for k in range(1, 5):
                m.box(x, y0+k*2.6, z, .14, .14, 2.4, FRAME, bottom=False)

    # Planted terrace toward Water Street.
    m.box(23.15, -1.35, 56.6, 16.6, 14.0, .06, "b9b4aa", bottom=False)
    for x, y, w, d in ((15.7, -5.1, 6.8, 3.7), (21.6, 1.6, 6.6, 3.7), (24.2, -5.0, 4.6, 2.5)):
        m.box(x, y, 56.66, w, d, .4, "8c8980", top="6d7d50", bottom=False)
        if m.detail:
            for k in range(4):
                m.ellipsoid(x-w*.36+k*w*.24, y+(.5 if k % 2 else -.6), 57.05, .5, .45, .4,
                            ("5f7447", "78864f")[k % 2], 6, 3)


def build(m):
    base = [SW, SE, NE, NW]
    south, east, _, west = m.walls(base)
    skip = (south.length/2-10.5, south.length/2+10.5)

    # Street base and entrance.
    north = m.wall(NE, NW)
    for wall, n, bays, gap in ((south, 13, 22, skip), (east, 4, 7, None),
                               (north, 13, 23, None), (west, 5, 8, None)):
        shopfront(m, wall, n, gap)
        second_floor(m, wall, bays, .85, gap)
    m.cap(base, 7.55, LIMESTONE)
    entrance(m, south)

    # Eleven full-block storeys.
    facade(m, south, 7.55, 38.6, 39.3, LOWER, 22, .85)
    facade(m, east, 7.55, 38.6, 39.3, LOWER, 7, 1)
    facade(m, m.wall(NE, NB), 7.55, 38.6, 39.3, LOWER, 8, .5)
    facade(m, m.wall(NA, NW), 7.55, 38.6, 39.3, LOWER, 8, .5)
    facade(m, west, 7.55, 38.6, 39.3, LOWER, 8, .85)
    m.cap(base, 38.6, DECK)

    # The flush middle of Fletcher Street, then the first recessed tier.
    facade(m, m.wall(NB, NA), 7.55, 49, 49.6, LOWER+SETBACK, 7, .3)
    for a, b in ((NA, (-11.6, 9.3)), ((11.3, 8.6), NB)):
        side = m.wall(a, b)
        side.panel(side.length/2, 38.6, side.length, 11, BRICK, 0)
    m.cap([(-11.6, 8.5), (11.3, 8.5), NB, NA], 49, DECK)

    first = [(-31.9, -11.06), (34.4, -11.06), (34.35, 8.6), (-31.9, 9.7)]
    m.cap(first, 49, DECK)
    s, e, n, w = m.walls(first)
    facade(m, s, 38.6, 49, 49.6, SETBACK, 20, .8)
    facade(m, e, 38.6, 49, 49.6, SETBACK, 6, .5)
    facade(m, m.wall(n.a, (11.3, 8.98)), 38.6, 49, 49.6, SETBACK, 7, .5)
    facade(m, m.wall((-11.6, 9.36), n.b), 38.6, 49, 49.6, SETBACK, 6, .5)
    facade(m, w, 38.6, 49, 49.6, SETBACK, 6, .7)

    # Two office floors either side of the taller centre.
    second = [(-29.4, -8.6), (31.75, -8.6), (31.7, 5.9), (-29.4, 7.1)]
    m.cap(second, 56.6, DECK)
    s, e, n, w = m.walls(second)
    facade(m, m.wall(s.a, (-9.6, -8.6)), 49, 56.6, 57.2, CROWN, 6, .4)
    facade(m, m.wall((9.5, -8.6), s.b), 49, 56.6, 57.2, CROWN, 7, .4)
    facade(m, e, 49, 56.6, 57.2, CROWN, 4, .7)
    facade(m, m.wall(n.a, (15, 6.23)), 49, 56.6, 57.2, CROWN, 5, .4)
    facade(m, m.wall((-11.6, 6.75), n.b), 49, 56.6, 57.2, CROWN, 5, .5)
    facade(m, w, 49, 56.6, 57.2, CROWN, 5, .4)

    enclosure(m)
    roof(m)
