"""52 Broadway, the former Exchange Court Building. +X east, +Y north."""
from math import cos, sin, tau

from art import edges, glass, metal, room_window, window

PLACE = dict(name="52 Broadway", at=[-74.0122721, 40.7064886], angle=0,
             group="tower", detail=85, replace=[[0, 0, 6, 6]],
             anchor=[-1, 3, 88.2], view=[3, 1, 58, 19.2, 46, 238])

# Lot corners, then the points where survey setbacks meet the street walls.
W, S, E, N = (-28.95, -4.16), (11.92, -28.75), (26.29, 7.29), (-8.42, 27.55)
B1, B2, B3 = (-26.02, .37), (-23.28, 4.61), (-11.08, 23.44)       # Broadway
E1, E2, E3 = (13.92, -23.73), (15.79, -19.04), (24.37, 2.46)      # New Street
P1, P2 = (-13.68, -13.35), (-3.31, -19.59)                       # party wall
C1, C2, C3 = (-10.37, -8.69), (-.06, -15), (5.13, -18.19)
D1, D2, F1 = (-15.43, -5.56), (-12.87, -1.56), (8.01, -13.75)
TURN = -.5287                                                    # Exchange Place

FOOT, SOFFIT = -5, 5
SILL, FLOOR, PANE, FLOORS = 8.3, 3.92, 1.72, 17
PANEL = metal("a5a5a1")
SEAM = metal("6f7476")
STEEL = metal("c0bcb3")
PLAIN = "b0b0ab"
DARK = glass("394852")
LOUVER = metal("454c50")
ROOF = "c9c1b1"
DECK = "8f908c"
UNIT = metal("aeb1b0")

# Ring, roof level, roof paint, and (base, face) for every exposed edge.
# Faces: r ribbon windows, p plain wall, s small square windows.
BASE = SOFFIT
TIERS = [
    ([W, P1, C1, D1, B1], 56.8, DECK, [(FOOT, "p"), None, None, None, (BASE, "r")]),
    ([P1, P2, C2, C1], 76.2, DECK, [(FOOT, "p"), (53.3, "p"), None, (56.8, "p")]),
    ([P2, S, E1, C3, C2], 53.3, DECK, [(FOOT, "p"), (BASE, "r"), None, None, None]),
    ([B1, D1, D2, B2], 75.4, DECK, [(56.8, "r"), None, None, (BASE, "r")]),
    ([C3, E1, E2, F1], 75.4, ROOF, [(53.3, "r"), (BASE, "r"), None, None]),
    ([B2, D2, D1, C1, C2, C3, F1, E2, E3, B3], 81.3, ROOF,
     [(75.4, "p"), (75.4, "p"), (56.8, "p"), (76.2, "p"), (53.3, "p"),
      (75.4, "p"), (75.4, "p"), (BASE, "r"), (76, "s"), (BASE, "r")]),
    ([E3, E, N, B3], 76, DECK, [(BASE, "r"), (BASE, "r"), (BASE, "r"), None]),
]


def ribbons(w, base, top):
    """Flush window bands. One room spans two metal panel widths."""
    m = w.model
    rooms = max(1, round(w.length / 3.26))
    unit = w.length / rooms
    levels = [z for z in (SILL + FLOOR*j for j in range(FLOORS))
              if z > base + .6 and z + PANE < top - .5]
    for z in levels:
        paints = [room_window("5a6a73", *w.pt((i+.5)*unit, z)) for i in range(rooms)]
        w.panel(w.length/2, z, w.length, PANE, DARK, .03)
        for i, paint in enumerate(paints):
            if paint.kind == window("000000").kind:
                w.panel((i+.5)*unit, z+.05, unit-.1, PANE-.1, paint, .07)
        if m.detail:
            w.panel(w.length/2, z-.07, w.length, .07, SEAM, .05)
            w.panel(w.length/2, z+PANE, w.length, .07, SEAM, .05)
    if m.detail:
        for i in range(rooms*2):
            w.panel(i*unit/2, base, .1, top-base, SEAM, .11)


def inset(ring, d):
    """Offset the three street sides and leave the party wall in line."""
    walls = [(a, b, 0 if k == 0 else d) for k, (a, b) in enumerate(edges(ring))]
    lines = []
    for a, b, q in walls:
        dx, dy = b[0]-a[0], b[1]-a[1]
        r = (dx*dx + dy*dy)**.5
        nx, ny = -dy/r, dx/r
        lines.append((nx, ny, nx*a[0] + ny*a[1] + q))
    out = []
    for (a, b, c), (d1, e, f) in zip(lines[-1:] + lines[:-1], lines):
        k = a*e - b*d1
        out.append(((c*e - b*f)/k, (a*f - c*d1)/k))
    return out


def arcade(m):
    outer = [W, S, E, N]
    inner = inset(outer, 1.45)
    centre = inset(outer, .72)
    m.sides(inner, FOOT, inner, SOFFIT, glass("33414a"))
    # New Street, Exchange Place, Broadway. Bay counts are estimated.
    for side, bays in ((1, 6), (2, 7), (3, 6)):
        j = (side+1) % 4
        m.quad(*[(*p, SOFFIT) for p in (outer[side], inner[side], inner[j], outer[j])], metal("7c8185"))
        line, shop = m.wall(centre[side], centre[j]), m.wall(inner[side], inner[j])
        step = line.length / bays
        for i in range(bays + (side != 3)):
            s = i*step
            if side == 1 and i == 0:
                s = .55
            m.column(*line.xy(s), FOOT, .5, SOFFIT-FOOT, STEEL, 14 if m.detail else 6, cap=False)
        if side == 3:
            m.column(*line.xy(line.length-.55), FOOT, .5, SOFFIT-FOOT, STEEL, 14 if m.detail else 6, cap=False)
        bay = shop.length / bays
        for i in range(bays):
            s = (i+.5)*bay
            entry = side == 3 and i in (0, 3)
            # Some shop bays glow at night. The others stay dark.
            if (i*3 + side) % 5 == 0 or (side == 3 and i == 3):
                shop.panel(s, .5, bay-1.2, 3.1, window("6e756f"), .06)
            if entry:
                shop.box(s, 3.15, bay-1, .5, .85, STEEL, .3)       # blank sign panel
            elif side != 3:
                shop.box(s, FOOT, bay-.9, .7, 5.7, STEEL, .4)      # sloping-street plinth
            if not m.detail:
                continue
            shop.panel(s, 4.55, bay-.9, .2, STEEL, .1)
            for q in (-.5, 0, .5):
                shop.box(s + q*(bay-1.1), 0, .1, .14, 4.6, STEEL, .1)
            if entry:
                for q in (-1, 1):
                    shop.box(s + q*(bay-1.05)/2, FOOT, .22, .5, 9.6, STEEL, .3)
                for k in range(8):
                    shop.panel(s, .35+k*.34, bay-1.3, .035, SEAM, .13)


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .35, UNIT, 12 if m.detail else 6, cap=metal("30383c"))
    if m.detail:
        for i in range(3):
            a = tau*i/6
            m.box(x, y, z+.36, r*1.8, .14, .05, UNIT, a, bottom=False)


def local(x, y, u, v):
    return x + u*cos(TURN) - v*sin(TURN), y + u*sin(TURN) + v*cos(TURN)


def rooftop(m):
    # Survey penthouse south of the open plant yard.
    crown = [(-10.87, -8.38), (-10.37, -8.69), (-.06, -15), (3.94, -8.44),
             (.76, -6.5), (-.81, -9), (-8.37, -4.38)]
    m.prism(crown, 81.3, 85.4, PLAIN, "dad7ce")
    # Four-cell cooling tower and its low screen.
    x, y = 1.7, .6
    m.box(x, y, 81.3, 9.6, 9.2, .06, "55585a", TURN, bottom=False)
    for u, v, w, d in ((0, 4.6, 9.8, .2), (4.8, 0, .2, 9.2)):
        m.box(*local(x, y, u, v), 81.3, w, d, 1.5, PLAIN, TURN, bottom=False)
    m.box(x, y, 82, 6.2, 6, 3.3, UNIT, TURN)
    for u in (-1.5, 1.5):
        for v in (-1.45, 1.45):
            fan(m, *local(x, y, u, v), 85.3, 1.2)
    # Wood tank with a conical cover.
    tank = (-3.2, -4.3)
    n = 18 if m.detail else 9
    m.box(*tank, 81.3, 2.8, 2.8, 1, "55585a", TURN, bottom=False)
    m.column(*tank, 82.3, 2.05, 4.2, "8a6a50", n)
    m.column(*tank, 86.5, 2.2, 1.4, "b37a50", n, upper=0)
    # Two-fan cooler by Broadway.
    x, y = -10, 7.4
    m.box(x, y, 81.9, 7.6, 4.2, 2.6, UNIT, TURN)
    for u in (-1.85, 1.85):
        fan(m, *local(x, y, u, 0), 84.5, 1.55)
    # Shallow light well near the Exchange Place setback.
    well = [(11.57, 9.06), (1.13, 15.38), (-.56, 12.56), (9.82, 6.25)]
    m.cap(well, 81.36, "3a3f42")
    for a, b in edges(well):
        wx, wy = (a[0]+b[0])/2, (a[1]+b[1])/2
        w = m.wall(a, b)
        m.box(wx, wy, 81.3, w.length, .25, .5, PLAIN, w.angle, bottom=False)
    if not m.detail:
        return
    for x, y in ((-8, 16.5), (14.5, 3.2)):
        m.box(x, y, 81.3, 1.7, 1.5, 1.1, PLAIN, TURN, bottom=False)
    for x, y in ((-10.2, 17.3), (17.2, .8)):
        m.column(x, y, 81.3, .35, .9, UNIT, 8)
    m.beam((-6.5, 5.3, 82.4), (-1.3, 2.3, 82.4), .22, UNIT, 6)
    m.beam((-2.6, -2.4, 83), (-.8, -.4, 83), .18, UNIT, 6)


def build(m):
    arcade(m)
    for ring, top, roof, sides in TIERS:
        m.cap(ring, top, roof)
        for (a, b), side in zip(edges(ring), sides):
            if not side:
                continue
            base, kind = side
            w = m.wall(a, b)
            paint = PLAIN if kind == "p" else PANEL
            w.panel(w.length/2, base, w.length, top-base, paint, 0)
            # Low coping, with its outer face just proud of the wall.
            w.box(w.length/2, top, w.length, .3, .45, paint, -.12)
            if kind == "r":
                ribbons(w, base, top)
            if kind == "s":
                n = 12
                for i in range(n):
                    s = (i+.5)*w.length/n
                    w.panel(s, 77.5, 1.45, 1.65, room_window("56656e", *w.pt(s, 77.5)), .05)
    # Plant louver at the top of the Broadway wall.
    w = m.wall(B3, B2)
    w.panel(w.length*.47, 77.7, w.length*.88, 1.35, LOUVER, .13)
    if m.detail:
        for k in range(4):
            w.panel(w.length*.47, 77.95+k*.3, w.length*.88, .06, PANEL, .17)
    rooftop(m)
