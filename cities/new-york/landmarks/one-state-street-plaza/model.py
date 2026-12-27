"""Black steel mullions, pale spandrels and a paired louver band above South Ferry."""
from math import cos, pi, sin
from art import curtain, edges, glass, metal, rectangle, warm

PLACE = dict(name="One State Street Plaza", at=[-74.0133487, 40.7027666], angle=2.97,
             group="tower", order=128, detail=60, view=[0, -2, 74, 17.65, 56, 20],
             anchor=[0, 0, 141], replace=[[0, 0, 9, 9]])

# Footprint corners in metres, squared to the State Street front.
SITE = [(17.74, -27.03), (17.74, 28.55), (-15.10, 28.55), (-16.48, 1.13),
        (-19.44, 1.13), (-19.44, -27.03)]
LOBBY, EAVE, ROOF, PARAPET = 7.2, 132.9, 134.1, 134.8
FLOORS = 32
RISE = (EAVE-LOBBY)/FLOORS
PLANT = (11, 12)  # two louvered floors

STEEL = metal("30343a")
EDGE = metal("3d4248")
SPANDREL = metal("788087")
DARK = metal("23272c")


def shaft(m):
    m.prism(SITE, LOBBY, EAVE, curtain("46515a"), cap=False)
    for k, w in enumerate(m.walls(SITE)):
        n = max(2, round(w.length/1.487))
        step = w.length/n
        mid = w.length/2
        for j in range(FLOORS):
            z = LOBBY+j*RISE
            # Spandrel at the foot of each storey, with a dark rail above and below.
            w.panel(mid, z, w.length, .92, SPANDREL, .05)
            if m.detail:
                w.panel(mid, z-.07, w.length, .15, STEEL, .09)
                w.panel(mid, z+.85, w.length, .15, STEEL, .09)
            if j in PLANT:
                w.panel(mid, z+.92, w.length, RISE-.92, glass("343b42"), .045)
                if w.length > 20:
                    for s in (step*2.5, w.length-step*2.5):
                        w.panel(s, z+.95, step*3, RISE-1, DARK, .07)
                        if m.detail:
                            for i in range(-3, 4):
                                w.panel(s+i*step*.46, z+1.05, .2, RISE-1.2, "626a70", .1)
            elif m.detail:
                # Partly lowered blinds. Window lighting remains in the curtain wall.
                for i in range(n):
                    pick = (i//2*37+j*61+k*29+i//2*j*13) % 100
                    if pick < 13:
                        h = RISE*(.24 if pick < 8 else .42)
                        w.panel(step*(i+.5), z+RISE-h-.08, step*.88, h,
                                glass("717b80"), .035)
        for i in range(1, n):
            if m.detail:
                w.box(i*step, LOBBY, .17, .26, EAVE-LOBBY, STEEL, .1, top=False)
            else:
                w.panel(i*step, LOBBY, .24, EAVE-LOBBY, STEEL, .14)
        for s in (.24, w.length-.24):
            w.panel(s, LOBBY, .48, EAVE-LOBBY, EDGE, .25)


def lobby(m):
    m.prism(SITE, -2.5, LOBBY, metal("292e33"), cap=False)
    for w in m.walls(SITE):
        n = max(1, round(w.length/7.43))
        step = w.length/n
        for i in range(n):
            s = step*(i+.5)
            # Two occupied lobby bays, with the other shopfront panes dark.
            pane = warm("67604f") if w.length > 30 and i == n//2 else glass("3a474d")
            w.panel(s, .35, step-.9, 5.5, pane, .06)
            if m.detail:
                for q in (-1, 0, 1):
                    w.panel(s+q*(step-.9)/4, .35, .12, 5.5, STEEL, .1)
                w.panel(s, 2.75, step-.9, .14, STEEL, .11)
        w.panel(w.length/2, 6.15, w.length, 1.0, EDGE, .13)


def crown(m):
    m.prism(SITE, EAVE, PARAPET, STEEL, cap=False)
    # A pale maintenance curb runs just inside the black fascia.
    middle = (-.85, .76)
    inner = [(x-.85*(1 if x > middle[0] else -1), y-.85*(1 if y > middle[1] else -1))
             for x, y in SITE]
    inner[3] = (SITE[3][0]+.85, SITE[3][1]-.85)
    inner[4] = (SITE[4][0]+.85, SITE[4][1]-.85)
    m.cap(SITE, PARAPET, metal("aeb3b2"), holes=[inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], PARAPET, "85837d")
    m.cap(inner, ROOF, "ad9f8c")
    if m.detail:
        for w in m.walls(SITE):
            n = max(2, round(w.length/1.487))
            for i in range(1, n):
                w.panel(i*w.length/n, EAVE, .06, PARAPET-EAVE, EDGE, .03)


def cooling(m):
    x, y, w, d, top = -4.6, -17.1, 17.74, 6.95, 139.0
    m.box(x, y, ROOF, w-.8, d-1.2, 1.1, "4d5357")
    m.box(x, y, ROOF+1.1, w, d, top-ROOF-1.1, metal("99a3a1"), top="b9beb8")
    for i in range(5):
        a = x+(i-2)*w/5
        m.column(a, y, top, 1.46, .55, metal("a7aeab"), 14 if m.detail else 8,
                 cap="394147")
        if m.detail:
            for t in range(4):
                c, s = cos(t*pi/4)*1.2, sin(t*pi/4)*1.2
                m.beam((a-c, y-s, top+.62), (a+c, y+s, top+.62), .07, "8b9392", 3)
            for side in (-1, 1):
                for h in (1.7, 2.35, 3.0, 3.65):
                    m.box(a, y+side*(d/2+.04), ROOF+h, w/5-.35, .08, .32, "5c666a")


def rooftop(m):
    # Elevator penthouse and small bulkhead follow surveyed roof faces.
    m.box(-.66, 11.87, ROOF, 14.17, 15.58, 138.9-ROOF, "8d8981", top="c7c6bd", bottom=False)
    m.box(-2.4, -5.9, ROOF, 5.4, 2.8, 138.6-ROOF, "a5a39a", top="cfcdc2", bottom=False)
    cooling(m)
    # Conical metal cap between the two housings.
    n = 18 if m.detail else 8
    m.column(-2.9, -.2, ROOF, 2.15, 2.9, "8b8074", n, cap=False)
    m.column(-2.9, -.2, ROOF+2.9, 2.55, 1.15, metal("c8cccb"), n, upper=0)
    # White membrane over the southeast corner.
    white = [(5.6, -23), (13.2, -23), (15.2, -21), (15.2, -4.2), (5.6, -4.2)]
    m.cap(white, ROOF+.08, "e5e3da")
    # Open steel framework set diagonally around the penthouse.
    rust = metal("655a52")
    frame = [(-12.2, 12.8), (-.2, -1.8), (10.2, 9.6), (-1.6, 23.2)]
    size = .15
    for z in ((136.7, 140.8) if m.detail else (140.8,)):
        m.edge(frame, z, size, rust, 4)
    for a, b in edges(frame):
        n = 4 if m.detail else 1
        p = [(a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n) for i in range(n+1)]
        for i, (u, v) in enumerate(zip(p, p[1:])):
            m.beam((*u, ROOF), (*u, 140.8), size, rust, 4)
            if m.detail:
                low, high = (u, v) if i % 2 else (v, u)
                m.beam((*low, 136.7), (*high, 140.8), .1, rust, 4)
    if not m.detail:
        return
    m.box(10.4, 22.4, ROOF, 2.8, 3.7, .5, "8e8a81", top="444b4f")
    for x in (-4.3, -2.2):
        m.box(x, 22.1, ROOF, 1.3, 1.5, 1.25, metal("a1a8a6"), top="485156")
    # Window-washing rig on the west side, and condenser piping.
    m.box(-12.7, 12, ROOF+.15, .26, 9.0, .22, "68706f")
    m.box(-14.2, 11.6, ROOF, 1.4, 2.5, 1.5, "777b78")
    m.beam((-14.2, 7.2, ROOF+1.8), (-13.8, 17.2, ROOF+1.8), .16, "555d60", 5)
    for x in (2.0, 3.2):
        m.rail([(x, -13.7, 137.2), (x, -6, 137.2), (x, -3.8, ROOF+.2)], .27, "a8adaa", 6)


def build(m):
    lobby(m)
    shaft(m)
    crown(m)
    rooftop(m)
