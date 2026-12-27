"""39th Street Pier, South Brooklyn Marine Terminal. A solid-fill pier rebuilt
as the staging quay for offshore wind, with a giant ring crane at the west berth.

Local axes run east and north. Pier positions use (u, v): u along the south
bulkhead from the west corner toward 39th Street, v north across the pier.
"""
from math import atan2, cos, hypot, pi, sin, tau
from art import circle, edges, lit, pavement

W, SE = (-162.2, 44.9), (89., -154.5)         # shoreline survey corners
E, JOG = (263., 26.6), (155., 112.6)
NOTCH, N = (127.2, 89.7), (-7.7, 192.8)
SHORE = [W, SE, E, JOG, NOTCH, N]             # counterclockwise, SE to E is landward

PLACE = dict(name="39th Street Pier", at=[-74.0155, 40.6590], angle=0,
             group="attraction", view=[15, 25, 24, 16.35, 60, 32],
             anchor=[-20, 60, 8], area=SHORE,
             railCut=[[W, SE, E, JOG, N]])

APRON = pavement("8d8a83")
STONE = pavement("bfbcb0")
PAD = pavement("b4b3ad")
ROAD = pavement("9a978e")
CAP = "bdbab1"
SHEET = "7d5f4e"
RIB = "68503f"
FENDER = "30363b"
FACE = "3f6d8c"
STEEL = "868f94"
DARK = "4a5257"
YELLOW = "e5ac1c"
BALLAST = ("d9d7cf", "c4c8c8")
BLADE = "eef0ee"
FABRIC = "f1f0ea"
TOP = .95                                      # clears the map ground, which rises landward


def unit(a, b):
    d = hypot(b[0]-a[0], b[1]-a[1])
    return (b[0]-a[0])/d, (b[1]-a[1])/d


UX, UY = unit(W, SE)


def P(u, v):
    return W[0]+u*UX-v*UY, W[1]+u*UY+v*UX


def inset(ring, gaps):
    """Move each edge inward by its own gap and rejoin the corners."""
    lines = []
    for (a, b), g in zip(edges(ring), gaps):
        x, y = unit(a, b)
        lines.append((a[0]-y*g, a[1]+x*g, x, y))
    out = []
    for i, (x, y, dx, dy) in enumerate(lines):
        px, py, qx, qy = lines[i-1]
        t = ((x-px)*dy-(y-py)*dx)/(qx*dy-qy*dx)
        out.append((px+t*qx, py+t*qy))
    return out


def slab(m, ring, z, top, tint):
    m.prism(ring, z, top, tint)


def lattice(m, a, b, wa, wb, bays, r, tint, side):
    """Four-chord square lattice between two points. side is horizontal."""
    axis = [q-p for p, q in zip(a, b)]
    n = hypot(*axis)
    ax = [q/n for q in axis]
    s = (side[0], side[1], 0)
    t = (ax[1]*s[2]-ax[2]*s[1], ax[2]*s[0]-ax[0]*s[2], ax[0]*s[1]-ax[1]*s[0])

    def at(k, i):
        w = (wa+(wb-wa)*k)/2
        p, q = ((-1, -1), (1, -1), (1, 1), (-1, 1))[i % 4]
        return tuple(a[j]+axis[j]*k+w*(p*s[j]+q*t[j]) for j in range(3))
    for i in range(4):
        m.beam(at(0, i), at(1, i), r, tint, 4 if m.detail else 3)
        for k in range(bays):
            j = i+(k % 2)
            m.beam(at(k/bays, j), at((k+1)/bays, i+1-(k % 2)), r*.5, tint, 3)


def crane(m):
    # Ring crane on the west pad. The boom is parked over the yard.
    a, d = unit(W, N), 86
    x0, y0 = W[0]+a[0]*d+a[1]*27, W[1]+a[1]*d-a[0]*27
    f = unit((0, 0), (.62, -.785))             # boom heading
    s = (-f[1], f[0])

    def at(fwd, side, z):
        return x0+f[0]*fwd+s[0]*side, y0+f[1]*fwd+s[1]*side, z
    turn = atan2(f[1], f[0])
    z = TOP+.45
    n = 40 if m.detail else 20
    for r1, r2, h in ((21.8, 16.6, 1.1),):     # 43.6 m outside diameter
        o, i = circle(x0, y0, r1, n), circle(x0, y0, r2, n)
        m.sides(o, z, o, z+h, DARK)
        m.sides(i[::-1], z, i[::-1], z+h, DARK)
        for k in range(n):
            j = (k+1) % n
            m.quad((*o[k], z+h), (*o[j], z+h), (*i[j], z+h), (*i[k], z+h), STEEL)
    b = z+1.1
    # Bogies front and rear, with the two main girders between them.
    for fwd in (-19, 19):
        m.box(*at(fwd*.93, 0, b), 5, 20, 2.1, YELLOW, turn)
    for side in (-7.5, 7.5):
        m.box(*at(0, side, b+.5), 33, 2.2, 2.6, YELLOW, turn)
    m.box(*at(2, 0, b+.7), 7, 12.8, 3.2, DARK, turn)         # winches
    # Counterweight boxes, three high, stacked across the tail.
    for row in range(2):
        for level in range(4 if m.detail else 1):
            h = 2.6 if m.detail else 10.4
            m.box(*at(-19.5-row*3, 0, b+2.2+level*2.6), 2.7, 14+row*2, h-.12,
                  BALLAST[(row+level) % 2], turn, bottom=False)
    # Main boom, 118 m on twin legs that close toward the head.
    el, L = 76*pi/180, 118
    foot, zf = 14, b+3.2
    hx, hz = foot+L*cos(el), zf+L*sin(el)
    mx, mz = -23, zf+56
    for q in (-1, 1):
        lattice(m, at(foot, 8.2*q, zf), at(hx, 2*q, hz), 3.4, 2, 20 if m.detail else 8,
                .27 if m.detail else .33, YELLOW, s)
        lattice(m, at(foot-7, 7*q, zf), at(mx, 3*q, mz), 2.6, 1.8, 11 if m.detail else 5,
                .22 if m.detail else .3, YELLOW, s)
        m.wire(at(mx, 3*q, mz), at(hx-.6, 2*q, hz), .13, "4b5054")
        m.wire(at(mx, 3*q, mz), at(-20, 6*q, b+12.4), .15, "4b5054")
    for k in (.36, .7):
        w = 8.2+(2-8.2)*k
        m.beam(at(foot+(hx-foot)*k, -w, zf+(hz-zf)*k), at(foot+(hx-foot)*k, w, zf+(hz-zf)*k),
               .45, YELLOW, 4)
    m.box(*at(hx, 0, hz-.6), 2.6, 6.4, 2.2, YELLOW, turn)
    m.box(*at(mx, 0, mz-.5), 1.8, 8, 1.5, YELLOW, turn)
    m.box(*at(hx+.4, 0, hz+1.6), .7, .7, .8, lit("ff5a48"), turn)
    # Hook block hangs plumb below the head.
    for q in (-1, 1):
        m.wire(at(hx+1, q, hz-.4), at(hx+1, q, 43), .12, "4b5054")
    m.box(*at(hx+1, 0, 38), 2, 3.4, 5, YELLOW, turn)
    m.box(*at(hx+1, 0, 36.4), .8, 1.3, 1.6, DARK, turn)


def blades(m):
    # 379 ft rotor blades, stored three high along the north side.
    ex, ey = unit(N, NOTCH)
    turn = atan2(ey, ex)
    shape = [(0, 4.5, 4.5), (.035, 4.5, 4.4), (.1, 5.3, 3.4), (.2, 6, 2.3), (.4, 4.5, 1.5),
             (.7, 2.7, .8), (.93, 1.5, .4), (1, .3, .15)]
    if not m.detail:
        shape = [shape[k] for k in (0, 2, 3, 5, 7)]
    sides = 10 if m.detail else 6

    def at(s, inward, z):
        return N[0]+ex*s+ey*inward, N[1]+ey*s-ex*inward, z
    for back in (25, 37):
        for level in range(3):
            zc = TOP+4+level*6.5
            old = None
            for t, chord, thick in shape:
                ring = [at(27+t*115.5, back+thick/2*cos(tau*i/sides),
                           zc+chord/2*sin(tau*i/sides)) for i in range(sides)]
                if old:
                    for i in range(sides):
                        j = (i+1) % sides
                        m.quad(old[j], old[i], ring[i], ring[j], BLADE)
                else:
                    for i in range(1, sides-1):
                        m.tri(ring[0], ring[i], ring[i+1], "b9bdbd")
                old = ring
        for t in (.045, .66):
            s = 27+t*115.5
            for q in (-3.2, 3.2):
                m.box(*at(s, back+q, TOP), .5, .5, 20, FACE, turn, bottom=False)
            for level in range(4 if m.detail else 0):
                m.box(*at(s, back, TOP+.35+level*6.5), .6, 6.9, .4, FACE, turn)


def warehouse(m):
    # Tensioned-fabric shed at the street end of the south bulkhead.
    n = 10 if m.detail else 6
    u0, u1, v0, v1, wall, rise = 260, 298, 9, 35, 5.5, 5.5

    def arc(u, out=0):
        pts = [(u, v1+out, TOP)]
        for i in range(n+1):
            t = pi*i/n
            pts.append((u, (v0+v1)/2+((v1-v0)/2+out)*cos(t), TOP+wall+(rise+out)*sin(t)))
        pts.append((u, v0-out, TOP))
        return [(*P(a, b), z) for a, b, z in pts]
    a, b = arc(u0), arc(u1)
    for i in range(len(a)-1):
        m.quad(a[i], a[i+1], b[i+1], b[i], FABRIC)
    for i in range(1, len(a)-1):
        m.tri(a[0], a[i+1], a[i], "dfded8")
        m.tri(b[0], b[i], b[i+1], "dfded8")
    turn = atan2(UY, UX)
    for u in (u0-.1, u1+.1):
        m.box(*P(u, 22), TOP, .3, 7, 6, "7e8b92", turn, bottom=False)
    if m.detail:
        for k in range(1, 7):
            path = arc(u0+(u1-u0)*k/7, .06)
            m.rail(path, .1, "cfcec7", 3)


def quay(m):
    out = inset(SHORE, [-1.8, 0, -.7, -.7, -.7, -.7])   # new sheeting stands outside the south wall
    m.cap(out, TOP, APRON)
    for i, (a, b) in enumerate(edges(out)):
        if i == 1:                                      # ramp down to the upland yard
            x, y = unit(a, b)
            c, d = (a[0]+y*9, a[1]-x*9), (b[0]+y*9, b[1]-x*9)
            m.quad((*c, -.25), (*d, -.25), (*b, TOP), (*a, TOP), APRON)
            m.tri((*c, -.25), (*a, TOP), (*a, -.25), APRON)
            m.tri((*d, -.25), (*b, -.25), (*b, TOP), APRON)
            continue
        w = m.wall(a, b)
        m.quad(w.pt(0, -4), w.pt(w.length, -4), w.pt(w.length, TOP), w.pt(0, TOP), SHEET)
        # Concrete cap beam reads as a pale curb from every side.
        w.box(w.length/2, TOP-1.1, w.length, 1.3, 1.45, CAP, .15)
        if m.detail:
            n = int(w.length/3.2)
            for k in range(n):
                s = (k+.5)*w.length/n
                m.quad(w.pt(s-.7, -4, .22), w.pt(s+.7, -4, .22),
                       w.pt(s+.7, TOP-1.1, .22), w.pt(s-.7, TOP-1.1, .22), RIB)
            for k in range(int(w.length/18)):
                x, y = w.xy(9+k*18, -.1)
                m.column(x, y, TOP+.35, .38, .55, FENDER, 6, .5)
    yard = inset(SHORE, [9, 3, 11, 11, 11, 13])
    slab(m, yard, TOP, TOP+.15, STONE)
    # Heavy-lift pads and the haul road between them.
    a = unit(W, N)
    turn = atan2(a[1], a[0])
    m.box(W[0]+a[0]*86+a[1]*27, W[1]+a[1]*86-a[0]*27, TOP, 92.4, 45.7, .45, PAD, turn, bottom=False)
    along = atan2(UY, UX)
    m.box(*P(152, 14.5), TOP, 130.1, 24.1, .45, PAD, along, bottom=False)
    slab(m, [P(66, 104), P(329, 104), P(330, 118), P(66, 118)], TOP, TOP+.3, ROAD)
    slab(m, [P(228, 14), P(242, 14), P(242, 103.8), P(228, 103.8)], TOP, TOP+.3, ROAD)
    # Fenders. Cone units with steel faces south and west, floating ones north.
    south, west, north = (m.wall(out[0], out[1]), m.wall(out[5], out[0]), m.wall(out[4], out[5]))
    spots = [(south, 26+k*17.5) for k in range(13)]+[(west, 24+k*27.5) for k in range(7)]
    for w, s in spots:
        w.box(s, -2.6, 1.6, .35, 2.75, FACE, 1.45)
        if m.detail:
            w.box(s, -1.8, 1, 1, 1, FENDER, .75)
    for k in range(8):
        s = 14+k*20
        m.beam(north.pt(s-2, -1.5, 1.4), north.pt(s+2, -1.5, 1.4), 1.2, FENDER, 8 if m.detail else 5)


def dolphin(m):
    # Mooring point beyond the north corner, reached by a grated walkway.
    a = unit(W, N)
    turn = atan2(a[1], a[0])

    def at(s, side=0):
        return N[0]+a[0]*s-a[1]*side, N[1]+a[1]*s+a[0]*side
    m.box(*at(20, -5), TOP-.1, 35, 1.6, .3, STEEL, turn)
    m.box(*at(41, -5), TOP-1, 8, 8, 1.7, CAP, turn)
    for p in (-2.6, 2.6):
        for q in (-2.6, 2.6):
            m.column(*at(41+p, -5+q), -4, .6, 4-.5, SHEET, 6, cap=False)
    m.column(*at(20, -5), -4, .45, 4.4, SHEET, 6, cap=False)
    m.column(*at(41, -5), TOP+.7, .5, .8, FENDER, 6, .65)
    if m.detail:
        for q in (-.75, .75):
            m.beam((*at(2.5, -5+q), TOP+1.3), (*at(37, -5+q), TOP+1.3), .05, STEEL, 3)
            for k in range(8):
                m.beam((*at(2.5+k*4.9, -5+q), TOP+.2), (*at(2.5+k*4.9, -5+q), TOP+1.3), .05, STEEL, 3)


def masts(m):
    for u, v in ((112, 48), (208, 48), (306, 62), (112, 140), (208, 140), (304, 140), (300, 226)):
        x, y = P(u, v)
        m.column(x, y, TOP, .42, 30, STEEL, 6 if m.detail else 4, .2, cap=False)
        m.column(x, y, TOP+29.6, 1.5, .5, DARK, 8 if m.detail else 5)
        m.column(x, y, TOP+29.25, 1.2, .35, lit("ffe2b0"), 8 if m.detail else 5)
        if m.detail:
            m.box(x, y, TOP, 1.7, 1.7, 1, CAP, bottom=False)
            for k in range(6):
                t = tau*k/6
                m.box(x+1.7*cos(t), y+1.7*sin(t), TOP+29.2, .7, .7, .45, lit("ffe2b0"), t)
        m.light(x, y, TOP+1, 30, "ffcf96")


def build(m):
    quay(m)
    dolphin(m)
    warehouse(m)
    blades(m)
    crane(m)
    masts(m)
