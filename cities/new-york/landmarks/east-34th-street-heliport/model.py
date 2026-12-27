"""East 34th Street Heliport. An asphalt deck on the East River bulkhead with
five landing positions, and two low terminals tucked under the FDR Drive.

+x is east and +y north. The origin stands by the north terminal. The shore
runs a little west of south, so U points inland across the deck and N follows
the bulkhead toward 34th Street.
"""
from math import atan2, cos, hypot, pi, sin, tau
from art import glass, lit, metal, room_window

Z = .25                               # deck above local ground
U, N = (-.989, .15), (.15, .989)
AXIS = atan2(N[1], N[0])

# Surveyed bulkhead, north to south, and the terminal outlines.
SHORE = [(26.6, 13.9), (38, 8.1), (19.8, -28.8), (12.9, -74.9)]
NORTH = [(-9.2, -7.2), (.9, -10.8), (8.2, 13.9), (-1.8, 17)]
SOUTH = [(-21.1, -62.5), (-12.2, -64), (-7.7, -36.8), (-16.6, -35.3)]
# The map's viaduct ramps down lower than the real one. The lounge stops short
# of the point where the roadway would cut through its roof.
LOUNGE = [(-19.4, -52.2), (-10.5, -53.7), (-7.7, -36.8), (-16.6, -35.3)]
WEST = [(8.5, 23.1), (8.2, 13.9), (.9, -10.8), (-2.9, -22.5), (-7.7, -36.8), (-12.2, -64), (-13.4, -70.9)]
SEAM = [(20.4, 17.05), (14, -8), (7, -27), (2.4, -42), (-9, -44.64)]  # old concrete meets new asphalt

ASPHALT, CONCRETE, FACE = "65676a", "a3a39f", "8b8a84"
YELLOW, RED, WHITE, BLACK = "f0bd3c", "c4423b", "ece9e1", "2d3136"
NAVY, SLATE, PALE = "343f4b", "49545f", "c3cacd"
STEEL, FENCE = metal("a9b0b3"), "30363b"
DARK = glass("36474f")


def mix(a, b, t):
    return tuple(p+(q-p)*t for p, q in zip(a, b))


def shift(p, u=0, n=0):
    return p[0]+U[0]*u+N[0]*n, p[1]+U[1]*u+N[1]*n


def shore(s):
    """Point s metres down the river edge from the northeast corner."""
    for a, b in zip(SHORE[1:], SHORE[2:]):
        d = hypot(b[0]-a[0], b[1]-a[1])
        if s <= d:
            return mix(a, b, s/d)
        s -= d
    return SHORE[-1]


def inland(p):
    """Distance from p to the west edge, straight across the deck."""
    for a, b in zip(WEST, WEST[1:]):
        ex, ey = b[0]-a[0], b[1]-a[1]
        k = U[0]*ey-U[1]*ex
        wx, wy = a[0]-p[0], a[1]-p[1]
        t, s = (wx*ey-wy*ex)/k, (wx*U[1]-wy*U[0])/k
        if 0 <= s <= 1:
            return t
    raise ValueError("Outside the deck")


def stripe(m, a, b, w=.32, tint=YELLOW, z=Z+.03):
    d = hypot(b[0]-a[0], b[1]-a[1])
    x, y = -(b[1]-a[1])/d*w/2, (b[0]-a[0])/d*w/2
    m.quad((a[0]-x, a[1]-y, z), (b[0]-x, b[1]-y, z), (b[0]+x, b[1]+y, z), (a[0]+x, a[1]+y, z), tint)


def head(m, tip, back, w, z=Z+.032):
    """Painted arrowhead."""
    d = hypot(tip[0]-back[0], tip[1]-back[1])
    x, y = -(tip[1]-back[1])/d*w/2, (tip[0]-back[0])/d*w/2
    m.tri((back[0]-x, back[1]-y, z), (*tip, z), (back[0]+x, back[1]+y, z), YELLOW)


def deck(m):
    outline = WEST+[SHORE[3], SHORE[2], SHORE[1], SHORE[0]]
    m.sides(outline, -1.4, outline, Z, FACE)
    m.cap([WEST[0], *WEST[1:5], *SEAM[::-1], ], Z, CONCRETE)
    m.cap([SEAM[4], *WEST[5:], SHORE[3], SHORE[2], SHORE[1], SHORE[0], *SEAM[:4]], Z, ASPHALT)


def markings(m):
    # Five helicopter positions share the length of the bulkhead.
    for i in range(5):
        p = shore(8.8+17.5*i)
        far = inland(p)
        a, b = shift(p, 1.1), shift(p, far-2.7)
        stripe(m, a, b, .36)
        head(m, a, shift(a, 1.5), 1.7)
        head(m, shift(b, -1.7), b, 1.8)
        c = shift(p, far*.58)
        stripe(m, shift(c, 0, -1.4), shift(c, 0, 1.4), .3, z=Z+.034)
    for i in range(4):
        p = shore(17.5+17.5*i)
        far = inland(p)
        c = shift(p, far*.56)
        stripe(m, shift(c, 0, -3.6), shift(c, 0, 3.6), .22)
        for s in (-1, 1):
            head(m, shift(c, 0, s*4.6), shift(c, 0, s*3.4), 1)
        # Open boxes guide passengers out from the walkway.
        q = shift(p, far-2.7)
        for s in (-.6, .6):
            stripe(m, shift(q, 0, s), shift(q, -6, s), .14)
        stripe(m, shift(q, -6, -.67), shift(q, -6, .67), .14)
        for k in range(1, 5 if m.detail else 0):
            stripe(m, shift(q, -1.2*k, -.6), shift(q, -1.2*k-.7, .6), .12, z=Z+.034)
    # Hatched walkway along the terminal side.
    inner, outer = [], []
    for i in range(19):
        p = shore(5+4.45*i)
        far = inland(p)
        outer.append(shift(p, far-.7))
        inner.append(shift(p, far-2.5))
    for path in (inner, outer):
        for a, b in zip(path[::1 if m.detail else 3], path[1 if m.detail else 3::1 if m.detail else 3]):
            stripe(m, a, b, .16)
    if m.detail:
        for i in range(18):
            for t in (0, .5):
                stripe(m, mix(outer[i], outer[i+1], t), mix(inner[i], inner[i+1], min(1, t+.35)), .15, z=Z+.034)


def barrier(m):
    """Low painted timbers, then perimeter lamps standing just inside the edge."""
    for a, b, tints in ((SHORE[1], SHORE[2], (WHITE, RED)), (SHORE[2], SHORE[3], (RED, WHITE))):
        d = hypot(b[0]-a[0], b[1]-a[1])
        turn = atan2(b[1]-a[1], b[0]-a[0])
        n = round(d/3.4)
        for i in range(n):
            x, y = shift(mix(a, b, (i+.5)/n), .32)
            tint = YELLOW if i == n-2 else tints[i % 2]
            m.box(x, y, Z+.1, d/n-.08, .42, .42, tint, turn)
            if m.detail:
                for s in (-1, 1):
                    m.box(x+s*cos(turn)*1.1, y+s*sin(turn)*1.1, Z, .3, .36, .1, BLACK, turn, top=False, bottom=False)
    a, b = SHORE[:2]
    d = hypot(b[0]-a[0], b[1]-a[1])
    turn = atan2(b[1]-a[1], b[0]-a[0])
    x, y = shift(mix(a, b, .5), 0, -.35)
    m.box(x, y, Z, d-.5, .3, .62, YELLOW, turn, bottom=False)
    n = 13 if m.detail else 7
    for i in range(n):
        # Slanted black bars on the face toward the deck and on top.
        t = (i+.5)/n
        x0, y0 = shift(mix(a, b, t), 0, -.35)
        ox, oy = sin(turn)*.165, -cos(turn)*.165
        w = .27 if m.detail else .42
        ex, ey = cos(turn)*w, sin(turn)*w
        k = .5
        for s in (1, -1):
            f = [(x0+s*ox-ex-k*ex, y0+s*oy-ey-k*ey, Z+.02), (x0+s*ox+ex-k*ex, y0+s*oy+ey-k*ey, Z+.02),
                 (x0+s*ox+ex+k*ex, y0+s*oy+ey+k*ey, Z+.6), (x0+s*ox-ex+k*ex, y0+s*oy-ey+k*ey, Z+.6)]
            m.quad(*(f if s > 0 else f[::-1]), BLACK)
    for i in range(10):
        x, y = shift(shore(1.2+9.4*i), .95)
        m.column(x, y, Z, .16, .42, YELLOW, 6 if m.detail else 4)
        m.column(x, y, Z+.42, .12, .24, lit("8df0a6"), 6 if m.detail else 4, .07)
        m.light(x, y, Z+.6, 3.2, "7dea9c", True)


def bulkhead(m):
    # Timber fenders on the river face.
    n = 26 if m.detail else 13
    for i in range(n):
        x, y = shift(shore(1+85.5*i/(n-1)), -.24)
        m.column(x, y, -1.4, .2, 1.4+Z+(.35 if i % 3 else .6), "76664f", 6 if m.detail else 4, cap="93826a")
    for a, b in zip(SHORE[1:], SHORE[2:]):
        for z in (-.25,):
            p, q = shift(a, -.05), shift(b, -.05)
            m.beam((*p, z), (*q, z), .13, "62574a", 4)


def fence(m, path, h=2.44, banners=()):
    for j, (a, b) in enumerate(zip(path, path[1:])):
        d = hypot(b[0]-a[0], b[1]-a[1])
        turn = atan2(b[1]-a[1], b[0]-a[0])
        n = max(1, round(d/2.5))
        for z in (.22, h-.22):
            m.beam((*a, Z+z), (*b, Z+z), .045, FENCE, 4 if m.detail else 3)
        for i in range(n+1):
            m.box(*mix(a, b, i/n), Z, .1, .1, h, FENCE, turn, bottom=False)
        k = round(d/(.42 if m.detail else 1.25))
        for i in range(k):
            p = mix(a, b, (i+.5)/k)
            m.wire((*p, Z+.1), (*p, Z+h), .02, FENCE)
        if j in banners:
            # Plain blue wind screens. Their printing is left out.
            for i in range(n):
                x, y = mix(a, b, (i+.5)/n)
                m.box(x-.09*N[0], y-.09*N[1], Z+.35, d/n-.3, .05, 1.25, "3a62a0", turn)


def steps(m, wall, s, z, w=1.5, out=0):
    """Timber stair rising toward the wall with a small landing."""
    wall.box(s, Z, w, 1.3, z-Z, "7b6a55", out+.65)
    n = 3
    for i in range(n if m.detail else 1):
        h = (z-Z)*(n-i)/(n+1) if m.detail else (z-Z)*.55
        wall.box(s, Z, w, .32 if m.detail else .9, h, "94816a", out+1.3+(.16+.32*i if m.detail else .45))
    if m.detail:
        for e in (-w/2, w/2):
            m.beam(wall.pt(s+e, z+.95, out+.1), wall.pt(s+e, z+.95, out+1.25), .035, STEEL, 4)
            m.beam(wall.pt(s+e, z+.95, out+1.25), wall.pt(s+e, Z+.95, out+2.25), .035, STEEL, 4)
            for o, lo in ((1.25, z), (2.25, Z)):
                m.beam(wall.pt(s+e, lo, out+o), wall.pt(s+e, lo+.95, out+o), .035, STEEL, 4)


def pane(m, wall, s, z, w, h, room=True, out=.05, frame="d9dcdc"):
    tint = room_window("5d7884", *wall.pt(s, z)) if room else DARK
    if m.detail:
        wall.panel(s, z-.07, w+.14, h+.14, frame, out-.02)
    wall.panel(s, z, w, h, tint, out)
    if m.detail and h > .8:
        wall.box(s, z+h*.5-.03, w, .03, .06, frame, out+.01)


def door(m, wall, s, z, out=.05, w=1.05, tint="27323b", reach=5):
    wall.panel(s, z, w, 2.05, tint, out)
    if m.detail:
        wall.panel(s, z+1.05, w-.35, .75, glass("8ba9b2"), out+.02)
    m.light(*wall.pt(s, z+2.3, out+.5), reach, "ffd7a0", True)


def aircon(m, x, y, z, turn, w=2.2):
    m.box(x, y, z, w, 1.4, .75, "a4abad", turn, top="b8bebf", bottom=False)
    if m.detail:
        m.column(x, y, z+.75, .48, .07, "5e666a", 10, cap="3f474b")


def shed(m, ring, wall_tint, roof, top):
    """Modular unit on a recessed skirt, with a thin parapet around the roof."""
    m.prism(ring, -.2, Z+.5, "2a2f34", cap=False)
    m.prism(ring, Z+.5, top-.3, wall_tint, cap=roof)
    for w in m.walls(ring):
        w.box(w.length/2, top-.62, w.length+.12, .16, .62, SLATE if wall_tint == NAVY else NAVY)
        if m.detail:
            # Joints between the wall sheets.
            n = round(w.length/2.45)
            for i in range(1, n):
                w.panel(w.length*i/n, Z+.55, .05, top-Z-1.25, "2a343f" if wall_tint == NAVY else "3c4650", .025)


def floodlights(m, wall, s, z, reach):
    for i in range(3):
        wall.box(s, z+.45*i, .42, .22, .34, BLACK, .22)
        wall.panel(s, z+.05+.45*i, .34, .24, lit("ffe9bd"), .345)
    m.light(*wall.pt(s, z+.2, 2.6), reach, "ffd9a2")


def north_terminal(m):
    """Slate unit with a pale glazed lobby, steps and an accessible ramp."""
    top = 3.35+Z
    floor = Z+.62
    shed(m, NORTH, SLATE, "a7acae", top)
    south, east, north, west = m.walls(NORTH)
    # The pale front half with its lobby pushed out toward the deck.
    east.box(17.1, Z+.5, 14.6, .3, top-Z-1.14, PALE, .05)
    east.box(19.4, Z, 7.6, 1.7, 2.78, PALE, .95, top="dfe3e2")
    for i in range(5):
        pane(m, east, 16.5+1.45*i, floor+.75, 1.15, 1.15, out=1.86)
    for s in (11.1,):
        pane(m, east, s, floor+.75, 1.2, 1.15, out=.26)
    for s in (2.2, 5.1, 8):
        pane(m, east, s, floor+.8, 1.2, 1.05)
    door(m, east, 13.6, floor, .26)
    steps(m, east, 13.6, floor, 1.5, .2)
    # Ramp down toward the gate beside the north fence.
    a, b = east.xy(23.2, 1.1), east.xy(30.2, 1.1)
    for s in (-.65, .65):
        p, q = east.xy(23.25, 1.1+s), east.xy(30.6, 1.1+s)
        for h in (.5, .98):
            m.beam((*p, floor+h), (*q, Z+h), .035, STEEL, 4 if m.detail else 3)
        for i in range(5):
            x, y, z = mix((*p, floor), (*q, Z), i/4)
            m.beam((x, y, Z), (x, y, z+.98), .035, STEEL, 4 if m.detail else 3)
    l0, r0 = east.pt(23.25, floor, .4), east.pt(23.25, floor, 1.8)
    l1, r1 = east.pt(30.6, Z+.05, .4), east.pt(30.6, Z+.05, 1.8)
    m.quad(r0, r1, l1, l0, "b9bdbb")
    m.quad(east.pt(23.25, Z, 1.8), east.pt(30.6, Z, 1.8), r1, r0, "9a9e9d")
    m.quad(l0, l1, east.pt(30.6, Z, .4), east.pt(23.25, Z, .4), "9a9e9d")
    for i in range(3):
        pane(m, south, 2.2+3.1*i, floor+.8, 1.2, 1.05)
        pane(m, north, 2.2+3.1*i, floor+.8, 1.2, 1.05, room=i == 1)
    for i in range(6):
        pane(m, west, 2.6+4*i, floor+.8, 1.2, 1.05)
    floodlights(m, east, .5, 1.95, 14)
    aircon(m, 1.4, 9, top-.3, east.angle)
    aircon(m, -3.4, -1.5, top-.3, east.angle)
    # Wind indicator on the corner of the roof, clear of the viaduct.
    x, y = east.xy(1, .32)
    m.column(x, y, Z, .055, 6.2, STEEL, 6 if m.detail else 4)
    sock = [(0, .3), (.55, .26), (1.1, .22), (1.65, .17), (2.2, .12)]
    for i, ((u, r), (v, q)) in enumerate(zip(sock, sock[1:])):
        m.beam((x+u*.95+.1, y-u*.3, Z+6.05-.1*u), (x+v*.95+.1, y-v*.3, Z+6.05-.1*v), r,
               ("ef7a35", "f4efe5")[i % 2], 8 if m.detail else 5, q)


def south_terminal(m):
    """Charcoal lounge with a deep eave, a parapet porch and roof beacons."""
    top = 3.35+Z
    floor = Z+.62
    shed(m, LOUNGE, NAVY, "7f878c", top)
    south, east, north, west = m.walls(LOUNGE)
    # Eave over the front, with a blank fascia.
    east.box(11.1, top-.72, 12.2, 1.3, .72, "3b4a5b", .65, top="6d767c")
    if m.detail:
        for i in range(4):
            east.box(6.4+3.1*i, top-.76, .5, .5, .05, lit("ffe6b8"), .7)
    m.light(*east.pt(11.6, Z+1.4, 2.2), 4, "ffd9a0")
    door(m, east, 9.8, floor, reach=2.4)
    # Porch with a solid front, an empty sign panel and steps to one side.
    east.box(9, Z, 3.6, 1.3, floor-Z, "4c555b", .65)
    east.box(9, Z, 3.6, .14, floor-Z+1.05, "2d3843", 1.36)
    east.box(7.2, Z, .14, 1.4, floor-Z+1.05, "2d3843", .7)
    east.panel(9, Z+.45, 1.7, .95, "465564", 1.45)
    for i in range(3 if m.detail else 1):
        east.box(10.95+.3*i if m.detail else 11.2, Z, .3 if m.detail else .7, 1.2,
                 (floor-Z)*(3-i)/4 if m.detail else .35, "94816a", .65)
    for s in (1.8, 4.2, 13.2, 15.4):
        pane(m, east, s, floor+.7, 1.5, 1.2, frame="667480")
    for i in range(3):
        pane(m, south, 1.8+2.7*i, floor+.8, 1.2, 1.05, frame="667480")
        pane(m, north, 1.8+2.7*i, floor+.8, 1.2, 1.05, frame="667480")
    for i in range(4):
        pane(m, west, 2+4.3*i, floor+.8, 1.2, 1.05, frame="667480")
    floodlights(m, east, 16.8, 1.75, 5)
    # Heliport beacon: white, green and yellow lenses on short stems.
    for i, tint in enumerate(("fff4dc", "57dc8c", "ffc14d")):
        x, y = east.xy(15.1+.75*i, 1)
        m.column(x, y, top, .19, .16, "d9622f", 8 if m.detail else 4)
        m.column(x, y, top+.16, .17, .3, lit(tint), 8 if m.detail else 4, .1)
        m.light(x, y, top+.35, 1.3, tint, True)


def service(m):
    """Fuel cabinet, bollards and wheeled extinguishers between the terminals."""
    a, b = WEST[2], WEST[3]
    turn = atan2(b[1]-a[1], b[0]-a[0])
    x, y = shift(mix(a, b, .52), .9)
    m.box(x, y, Z, 4.4, 1.5, .95, "b9bfc0", turn, bottom=False)
    m.box(x, y, Z+2.2, 4.9, 2, .16, "e3e5e2", turn)
    for i in (-1, 1):
        for j in (-1, 1):
            m.box(x+i*2.2*cos(turn)-j*.8*sin(turn), y+i*2.2*sin(turn)+j*.8*cos(turn), Z, .1, .1, 2.2,
                  STEEL, turn, bottom=False)
    for i in range(6):
        p = shift(mix(a, b, .27+.1*i), -.75)
        m.column(*p, Z, .11, 1.1, YELLOW, 7 if m.detail else 4)
    for w, s, o in ((m.walls(NORTH)[1], 1.8, .75), (m.walls(LOUNGE)[1], 15.9, 2)):
        x, y, _ = w.pt(s, 0, o)
        m.column(x, y, Z+.25, .2, .9, RED, 8 if m.detail else 4, cap=BLACK)
        if m.detail:
            m.dome(x, y, Z+1.15, .2, .14, RED, 8, 2)
            for e in (-.24, .24):
                m.beam(w.pt(s+e-.04, Z+.25, o), w.pt(s+e+.04, Z+.25, o), .25, BLACK, 8)


def wheel(m, at, u, v, r, w):
    n = 10 if m.detail else 6
    m.beam(at(u, v-w, r), at(u, v+w, r), r, BLACK, n)
    for s in (-1, 1):
        rim = [at(u+r*cos(tau*i/n), v+s*w, r+r*sin(tau*i/n)) for i in range(n)]
        for a, b in zip(rim, rim[1:]+rim[:1]):
            m.tri(at(u, v+s*(w+.01), r), *((a, b) if s < 0 else (b, a)), "4a5056")


def helicopter(m):
    """A plain twin-engine executive helicopter, nose toward 34th Street."""
    c = shift(shore(26.3), 11.4)
    turn = AXIS+.03
    cs, sn = cos(turn), sin(turn)
    def at(u, v, z):
        return c[0]+u*cs-v*sn, c[1]+u*sn+v*cs, Z+z
    # Stations along the body: position, half width, bottom, top.
    body = [(5.25, .1, 1.05, 1.25), (4.7, .55, .8, 1.62), (3.7, .88, .68, 2.05), (2.7, 1.03, .62, 2.5),
            (.6, 1.06, .6, 2.62), (-1.7, 1, .7, 2.6), (-3, .72, 1.0, 2.42), (-4.4, .4, 1.38, 2.2), (-7.4, .2, 1.72, 2.1)]
    n = 12 if m.detail else 6
    rings = []
    for u, w, lo, hi in body:
        ring = []
        for i in range(n):
            a = tau*(i+.5)/n
            f = lambda q: (1 if q > 0 else -1)*abs(q)**.72
            ring.append(at(u, w*f(cos(a)), (lo+hi)/2+(hi-lo)/2*f(sin(a))))
        rings.append(ring)
    for k, (p, q) in enumerate(zip(rings, rings[1:])):
        for i in range(n):
            j = (i+1) % n
            up = sin(tau*(i+1)/n)
            tint = "f0f0ec" if up > -.55 else "4b545c"
            if k in (1, 2) and up > .2:
                tint = glass("26343d")
            m.quad(p[i], p[j], q[j], q[i], tint)
    for s in (-1, 1):
        for u0, u1 in ((2.3, 1.45), (1.2, .35), (.1, -.75)):
            f = [at(u0, s*1.075, 1.6), at(u1, s*1.075, 1.6), at(u1, s*1.03, 2.18), at(u0, s*1.03, 2.18)]
            m.quad(*(f if s < 0 else f[::-1])[::-1], DARK)
        # Sponson, main wheel and tailplane.
        m.box(*at(-1.6, s*1.12, .74), 2, .62, .46, "e6e6e1", turn)
        wheel(m, at, -1.7, s*1.16, .32, .11)
        m.beam(at(-1.7, s*1.16, .32), at(-1.7, s*1.16, .8), .08, STEEL, 4)
        m.quad(*[at(u, v, 2.0) for u, v in ((-6.5, 0), (-7.3, 0), (-7.3, s*1.55), (-6.8, s*1.55))][::s], "e9e9e4")
        m.quad(*[at(u, v, 1.96) for u, v in ((-6.5, 0), (-7.3, 0), (-7.3, s*1.55), (-6.8, s*1.55))][::-s], "c9cac6")
        if m.detail:
            m.beam(at(-2.6, s*.45, 2.86), at(-3.25, s*.62, 2.9), .17, "3b4247", 7)
    wheel(m, at, 3.4, 0, .27, .12)
    m.beam(at(3.4, 0, .27), at(3.4, 0, .9), .07, STEEL, 4)
    # Engine housing, mast and fin.
    m.prism([at(u, v, 0)[:2] for u, v in ((-2.9, -.5), (.9, -.62), (1.6, 0), (.9, .62), (-2.9, .5))],
            Z+2.4, Z+3.02, "e8e8e3")
    m.column(*at(-.2, 0, 3.02), .15, .6, metal("59636a"), 8 if m.detail else 5)
    fin = [(-7.0, 1.95), (-7.75, 1.8), (-8.75, 3.75), (-8.15, 3.75)]
    for s in (-1, 1):
        m.quad(*[at(u, s*.07, z) for u, z in fin][::s], "f0f0ec")
    for (u, z), (v, w) in zip(fin, fin[1:]+fin[:1]):
        m.quad(at(u, -.07, z), at(v, -.07, w), at(v, .07, w), at(u, .07, z), "d9dad5")
    blades = 4
    for i in range(blades):
        a = turn+pi/4+tau*i/blades
        hub = at(-.2, 0, 3.58)
        for r0, r1, tint in ((.2, 5.3, "3f474c"), (5.3, 6.6, "d9d8d1")):
            p = (hub[0]+cos(a)*r0, hub[1]+sin(a)*r0)
            q = (hub[0]+cos(a)*r1, hub[1]+sin(a)*r1)
            t = (-sin(a)*.2, cos(a)*.2)
            z0, z1 = hub[2]-.006*r0*r0*.7, hub[2]-.006*r1*r1*.7
            f = [(p[0]-t[0], p[1]-t[1], z0), (q[0]-t[0], q[1]-t[1], z1), (q[0]+t[0], q[1]+t[1], z1), (p[0]+t[0], p[1]+t[1], z0)]
            m.quad(*f, tint)
            m.quad(*[(x, y, z-.05) for x, y, z in f[::-1]], tint)
        b = tau*i/blades+.4
        o = at(-8.45, .22, 3.6)
        e = at(-8.45+cos(b)*1.15, .22, 3.6+sin(b)*1.15)
        m.beam(o, e, .06, "4b545c", 3)


PLACE = dict(
    name="East 34th Street Heliport", at=[-73.9722, 40.7426], angle=0, group="attraction", order=40,
    view=[9, -26, 1, 18.78, 57, -52], detail=60, anchor=[12, -24, 5],
    area=WEST+SHORE[::-1],
    replace=[NORTH, SOUTH],
    clear=[WEST+SHORE[::-1]],
)


def build(m):
    deck(m)
    markings(m)
    barrier(m)
    bulkhead(m)
    corner = (8.9, 22.75)
    fence(m, [corner, (17.4, 18.45), (26.3, 13.95)], banners=(0,))
    fence(m, [(12.2, -74.5), (-10.4, -71.07)])
    north_terminal(m)
    south_terminal(m)
    service(m)
    helicopter(m)
