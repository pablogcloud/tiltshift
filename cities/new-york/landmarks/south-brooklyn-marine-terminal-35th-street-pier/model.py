"""35th Street Pier, South Brooklyn Marine Terminal, as staged in late 2026.

A filled pier: asphalt yard, stone slopes, a scrubby north bank and a new
service vessel wharf. Local x runs from Gowanus Bay toward 2nd Avenue and y
toward the 32nd Street basin. The map's shore is nearly flat, so the deck sits
a little lower than the real one and ramps down to the yard at its root.
"""
from math import cos, hypot, pi, sin, tau
from random import Random
from art import lit, metal, pavement

H = 1.5                       # deck above the map's shore
SOUTH, NORTH = -64.4, 50.2    # survey edges
ROOT, FOOT = 150, 174         # landward end of the deck, foot of its ramp
RAMP = 13                     # run of the graded south side
# Bay end of the deck, then the outside of the stone slope that replaced the cofferdam.
END = [(-189.5, SOUTH), (-184, -31), (-178, 5), (-170.5, NORTH)]
TOE = [(-192, -68), (-206, -68.5), (-217, -67), (-223, -58), (-222.5, -44), (-218.5, -22), (-213, -4),
       (-207.5, 13), (-203, 26), (-192, 30.5), (-182, 40), (-171.5, 53.4)]

ASPHALT = pavement("767a7e")
PATCH = pavement("868a8c")
CONCRETE = "d9d5ca"
CURB = "c9c5ba"
STONE = ("a3988c", "9a8f84", "aca194", "91877d")
BLADE = "eceeed"
SHELL = "f0f1ee"
BLUE = "2d4a8c"
RUST = "a9543e"
YELLOW = "d9a032"
STEEL = metal("a9b0b5")

PLACE = dict(name="35th Street Pier", at=[-74.0115632, 40.6607047], angle=-38.25, group="attraction",
             view=[-14, 6, 3, 16.88, 54, -4], anchor=[-30, -5, 14],
             area=[*END, (FOOT, NORTH), (FOOT, SOUTH-RAMP), (101.5, SOUTH-RAMP), (101.5, SOUTH)][::-1])


def walk(path, n):
    """n+1 evenly spaced points along a polyline."""
    spans = [hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(path, path[1:])]
    out = []
    for i in range(n+1):
        t = sum(spans)*i/n
        for (a, b), s in zip(zip(path, path[1:]), spans):
            if t <= s+1e-6:
                break
            t -= s
        out.append(tuple(p+(q-p)*min(1, t/s) for p, q in zip(a, b)))
    return out


def stones(m, top, toe, step, rows, seed, foot=-.35):
    """Armor stone between two edges: one faceted sheet with rough courses."""
    rnd = Random(seed)
    length = sum(hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(top, top[1:]))
    n = max(2, round(length/(step if m.detail else step*4)))
    rows = rows if m.detail else 1
    a, b = walk(top, n), walk(toe, n)
    grid = []
    for j in range(rows+1):
        t = j/rows
        rough = .34 if 0 < j < rows else 0
        ground = foot if j == rows else .3    # stay above the shore until the outer edge
        grid.append([(p[0]+(q[0]-p[0])*t+rnd.uniform(-1, 1)*rough, p[1]+(q[1]-p[1])*t+rnd.uniform(-1, 1)*rough,
                      max(ground, H-.1+(foot-H+.1)*t+rnd.uniform(-.6, 1)*rough)) for p, q in zip(a, b)])
    for low, high in zip(grid, grid[1:]):
        for i in range(n):
            tint = STONE[rnd.randrange(4)] if m.detail else STONE[0]
            m.quad(low[i], high[i], high[i+1], low[i+1], tint)


def deck(m):
    """Asphalt yard, with its two graded sides at the landward end."""
    m.cap([*END, (ROOT, NORTH), (ROOT, SOUTH), (101.5, SOUTH)][::-1], H, ASPHALT)
    low = .05
    m.quad((ROOT, SOUTH, H), (FOOT, SOUTH-RAMP, low), (FOOT, NORTH, low), (ROOT, NORTH, H), ASPHALT)
    m.quad((101.5, SOUTH-RAMP, low), (FOOT, SOUTH-RAMP, low), (ROOT, SOUTH, H), (101.5, SOUTH, H), ASPHALT)
    # Retaining face where the south ramp meets the head of the basin.
    m.tri((101.5, SOUTH, H), (101.5, SOUTH, -.3), (101.5, SOUTH-RAMP, low), CURB)
    # Concrete curb down the south side, and the bulkhead cap at the bay end.
    m.box((101.5-189.5)/2, SOUTH+.6, H, 291, 1.2, .35, CURB, bottom=False)
    for a, b in zip(END, END[1:]):
        w = m.wall(b, a)
        w.box(w.length/2, H, w.length, 1, .35, CURB, -.5)
    if not m.detail:
        return
    # Repaved lanes and painted limits.
    m.quad((-168, -45.5, H+.05), (98, -45.5, H+.05), (98, -40.5, H+.05), (-168, -40.5, H+.05), PATCH)
    m.quad((60, -36, H+.05), (112, -36, H+.05), (112, -6, H+.05), (60, -6, H+.05), PATCH)
    for y in (-46.1, -39.9):
        m.quad((-168, y-.18, H+.07), (98, y-.18, H+.07), (98, y+.18, H+.07), (-168, y+.18, H+.07), "e3b53f")


def edges(m):
    stones(m, END, TOE, 2.3, 9, 35)
    stones(m, [(101.5, SOUTH), END[0]], [(101.5, SOUTH-2.6), (-192, -67.5)], 3, 2, 8)
    for x0, x1, seed in ((-170.5, 114.5, 3), (145.5, ROOT, 5)):
        stones(m, [(x0, NORTH), (x1, NORTH)], [(x0-1, NORTH+3), (x1, NORTH+3)], 3, 2, seed)
    m.quad((ROOT, NORTH, H-.1), (ROOT, NORTH+3, -.35), (FOOT, NORTH+1, -.35), (FOOT, NORTH, 0), STONE[0])


def bank(m):
    """Scrub and young poplars left on the north bank, cut back near the wharf."""
    rnd = Random(32)
    top = [(-166+i*(17 if m.detail else 50.8), 39.6+(i % 2)*1.3) for i in range(16 if m.detail else 6)]
    top[-1] = (88, 42)
    low = [(-168.5, 49.2), (88, 49.2)]
    ring = top+low[::-1]
    m.cap(ring[::-1], H+.16, "7f8f58")
    x = -163
    while x < 86:
        y = rnd.uniform(43, 48)
        if m.detail or rnd.random() < .5:
            m.tree(x, y, H, rnd.uniform(2.6, 6.6), rnd.choice(("poplar", "poplar", "birch", "oak")))
        x += rnd.uniform(4, 9)
    # Low red barriers between the scrub and the yard.
    if m.detail:
        for i in range(64):
            m.box(-164+i*4, 37.6, H, 3.6, .5, .95, "d3543a" if i % 5 else "eceae4", bottom=False)
    else:
        m.box(-38, 37.6, H, 254, .5, .95, "d3543a", bottom=False)


def frame(m, x, y, w, d, h, tint, z=H):
    """Open steel transport frame."""
    if not m.detail:
        m.box(x, y, z, w, d, h, tint, bottom=False)
        return
    for u in (-1, 1):
        for v in (-1, 1):
            m.box(x+u*(w-.4)/2, y+v*(d-.4)/2, z, .4, .4, h, tint, bottom=False)
        for k in (0, h-.4):
            m.box(x+u*(w-.4)/2, y, z+k, .4, d-.8, .4, tint)
        m.beam((x+u*(w-.4)/2, y-d/2+.2, z+.2), (x+u*(w-.4)/2, y+d/2-.2, z+h-.2), .14, tint, 4)
    for v in (-1, 1):
        for k in (0, h-.4):
            m.box(x, y+v*(d-.4)/2, z+k, w-.8, .4, .4, tint)


def blade(m, x, y):
    """A 115.5 m blade on two frames, root toward the bay."""
    cz = H+3.9
    cuts = [(0, 4.6, 4.6, 0), (.035, 4.6, 4.5, 0), (.19, 6.1, 2.5, .15), (.45, 4.1, 1.4, .3), (.75, 2.3, .7, .75), (1, .35, .16, 1.7)]
    if not m.detail:
        cuts = [cuts[i] for i in (0, 2, 4, 5)]
    n = 10 if m.detail else 5
    rings = [[(x+115.5*t, y+bend+thick/2*cos(tau*i/n), cz+chord/2*sin(tau*i/n)) for i in range(n)]
             for t, chord, thick, bend in cuts]
    for a, b in zip(rings, rings[1:]):
        for i in range(n):
            k = (i+1) % n
            m.quad(a[i], a[k], b[k], b[i], BLADE)
    for i in range(1, n-1):
        m.tri(rings[0][0], rings[0][i+1], rings[0][i], "4b5057")
    frame(m, x+2.2, y, 3.4, 5.9, 7, BLUE)
    frame(m, x+72, y, 2.6, 4.4, 5.8, BLUE)


def nacelle(m, x, y, turn=1):
    """Turbine housing in transit covers: 21 m long and 12 m high on its stand."""
    m.box(x, y, H, 15, 6, 1.7, BLUE, bottom=False)
    z = H+1.7
    side = [(-10, .8), (-8.6, 0), (6, 0), (7.4, 1.2), (7.4, 7), (6, 8.3), (-8.8, 8.3), (-10, 7)]
    for a, b in ((side[i], side[(i+1) % 8]) for i in range(8)):
        m.quad((x+turn*a[0], y-4.3, z+a[1]), (x+turn*b[0], y-4.3, z+b[1]),
               (x+turn*b[0], y+4.3, z+b[1]), (x+turn*a[0], y+4.3, z+a[1]), SHELL) if turn < 0 else \
            m.quad((x+a[0], y+4.3, z+a[1]), (x+b[0], y+4.3, z+b[1]), (x+b[0], y-4.3, z+b[1]), (x+a[0], y-4.3, z+a[1]), SHELL)
    for s in (-1, 1):
        ring = [(x+turn*u, y+s*4.3, z+w) for u, w in side]
        if s*turn > 0:
            ring.reverse()
        for i in range(1, 7):
            m.tri(ring[0], ring[i], ring[i+1], SHELL)
    # Rotor flange at one end, cooler on the roof at the other.
    m.beam((x+turn*7.4, y, z+4), (x+turn*11, y, z+4), 2.7, BLUE, 12 if m.detail else 6)
    end = [(x+turn*11, y+2.7*cos(tau*i/12), z+4+2.7*sin(tau*i/12)*turn) for i in range(12)]
    for i in range(1, 11):
        m.tri(end[0], end[i], end[i+1], "dfe3e4")
    m.box(x-turn*7.4, y, z+8.3, 3.6, 7, 2, "e8733a")
    if m.detail:
        for u in (-5, -1.4, 2.2):
            for s in (-1, 1):
                m.box(x+turn*u, y+s*4.34, z+1.1, .16, .1, 6, "c5cac9")
        m.box(x+turn*1, y, z+8.3, 4.6, 4, .35, "d5d9d8")


def yard(m):
    # Two sets of three blades, side by side.
    for i, y in enumerate((26, 18, 10)):
        blade(m, -165+i*2.5, y)
    for i, y in enumerate((-18, -26, -34)):
        blade(m, -168+i*2.5, y)
    for x, y, t in ((-26, 23, 1), (4, 24, 1), (2, 9, -1), (31, 22, 1), (29, 7, 1), (58, 18, -1)):
        nacelle(m, x, y, t)
    # Empty frames wait along the south edge in three colors.
    rnd = Random(39)
    x = -178
    while x < 62:
        tint = RUST if x < -92 else BLUE if x < -12 else YELLOW
        w = rnd.choice((7, 9, 11))
        if not -96 < x < -92:
            y = -54.5+rnd.uniform(-.5, .5)
            m.box(x+w/2, y, H, w-1, 5, .9, tint, bottom=False)
            if m.detail:
                frame(m, x+w/2, y, w, 6, rnd.choice((1.6, 2.6, 3.2)), tint)
        x += w+rnd.uniform(1.4, 3.2)
    # Timber crane mats near the wharf approach.
    for i, (x, y) in enumerate(((78, 15), (84, 9), (90, 17), (118, 24), (124, 17), (131, 25))):
        m.box(x, y, H, 5.4, 3.6, .7+.35*(i % 3), "b08a70", .12*(i % 3), bottom=False)


def lamp(m, x, y):
    m.column(x, y, H, .6, 1, CONCRETE, 6)
    m.beam((x, y, H+1), (x, y, H+29), .32, STEEL, 6 if m.detail else 3, .17)
    m.box(x, y, H+28.6, 3.4, 3.4, .4, STEEL)
    for a, b in ((-1.3, 0), (1.3, 0), (0, -1.3), (0, 1.3))[:4 if m.detail else 0]:
        m.box(x+a, y+b, H+28.2, .9, .9, .4, lit("ffe2b4"))
    m.light(x, y, H+.4, 24, "ffd59a")


def wharf(m):
    """Service vessel wharf: 100 ft square on pipe piles, four dolphins and catwalks."""
    s = 30.48
    x0, y0 = 114.8, NORTH-3
    cx, cy, face = x0+s/2, y0+s/2, y0+s
    m.box(cx, cy, H-.5, s, s, .62, CONCRETE)
    nx, ny = (6, 5) if m.detail else (3, 2)
    for i in range(nx):
        for j in range(ny):
            m.column(x0+1.5+(s-3)*i/(nx-1), NORTH+4+(s-8.5)*j/(ny-1), -.6, .46, H+.15, STEEL, 8 if m.detail else 4, cap=False)
    # Dolphins: one toward the bay, three stepping back toward the root.
    d = 4.9
    west = [(x0-18.3-d/2, face-d/2)]
    east = [(x0+s+12.2+d/2, face-d/2), (x0+s+12.2+d/2+18, face-9.5), (x0+s+12.2+d/2+36, face-d/2)]
    for x, y in west+east:
        m.box(x, y, H-1, d, d, 1.12, CONCRETE)
        m.column(x, y+1, H+.12, .3, .6, "3e444a", 6)
        for u in (-1, 1) if m.detail else ():
            for v in (-1, 1):
                m.beam((x+u*1.5, y+v*1.5, H-1), (x+u*2.4, y+v*2.4, -.6), .46, STEEL, 6)
    spans = [((x0, face-d/2), west[0]), ((x0+s, face-d/2), east[0]), (east[0], east[1]), (east[1], east[2])]
    for a, b in spans:
        w = m.wall(a, b)
        w.box(w.length/2, H-.25, w.length, 1.3, .3, STEEL)
        if m.detail:
            for side in (-.6, .6):
                m.beam(w.pt(0, H+1.1, side), w.pt(w.length, H+1.1, side), .045, YELLOW, 4)
                k = max(2, round(w.length/3))
                for i in range(k+1):
                    m.beam(w.pt(w.length*i/k, H, side), w.pt(w.length*i/k, H+1.1, side), .04, YELLOW, 3)
    # Fender panels on the berth line, bollards, curb and shore power cabinet.
    for x in (x0+4, x0+s-4, *(p[0] for p in west+east[::2])):
        m.box(x, face+.45, -.2, 1.9, .5, H+.3, "2f353b")
    m.box(cx, face-.3, H+.12, s, .5, .3, "e2b13c", bottom=False)
    if m.detail:
        for i in range(4):
            m.column(x0+3+i*(s-6)/3, face-1.6, H+.12, .32, .65, "3e444a", 8, .42)
        for i in range(1, 4):
            m.quad((x0+s*i/4-.06, y0+.3, H+.15), (x0+s*i/4+.06, y0+.3, H+.15),
                   (x0+s*i/4+.06, face-1, H+.15), (x0+s*i/4-.06, face-1, H+.15), "b7b3a9")
    m.box(x0+s-3, face-5, H+.12, 2.2, 4, 2.3, "e9e8e2", bottom=False)
    for x, y in west+east:
        m.light(x, y, H+1.6, 5, "ffcf8f", m.detail)


def build(m):
    deck(m)
    edges(m)
    bank(m)
    yard(m)
    wharf(m)
    for x, y in ((-150, 34.5), (-80, 34.5), (-10, 34.5), (72, 33), (-115, -38), (-35, -38), (45, -38), (108, -30)):
        lamp(m, x, y)
