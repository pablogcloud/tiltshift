"""50 Broad Street. Twin terra-cotta towers around a court, 1912-13."""
from math import cos, hypot, sin, tau
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="50 Broad Street", at=[-74.0118311, 40.7057423], angle=0,
             group="building", detail=90, replace=[[0, 0, 3, 3]],
             anchor=[8, 0, 81], view=[14, 0, 45, 18.68, 42, -102])

STONE = ashlar("cfc5ad")
TERRA = ashlar("d9d2c0")
TRIM = "ddd4bd"
SHADE = "a99d86"
SPANDREL = "baa98b"
PLAIN = brick("c5b697")
PARTY = "b3a994"
SASH = metal("2b343a")
PANE = "50626d"
DARK = glass("3f505b")
ROOF = "a5a49d"
STEEL = metal("a9acaa")

# Metres from the survey point. Footprint shape on the roof survey's grid.
SE, NE = (21.43, -12.47), (24.19, 11.8)
C, D, E = (9.66, 14.93), (-9.36, 14.01), (-8.61, -2.48)
F, G, H = (-30.73, .56), (-34.63, -10.26), (-14.37, -13.04)
J = (-14.49, -1.69)
COURT = [(22.36, -4.31), (5.82, -4.63), (4.32, -2.19), (4.69, 1.19), (5.82, 3.44), (23.26, 3.62)]
HOUSE = [(3.82, -12.7), (3.76, -9.88), (.82, -9.94), (.76, -8.5), (-1.81, -8.56),
         (-1.81, -5.94), (-3.56, -5.94), (-3.62, -4.31), (-2.93, -4.31), (-2.93, -2.69),
         (-.99, -2.63), (-1.12, 3.75), (-8.87, 3.62), (-8.62, -2.5), J, H]
BASE, EAVES, WEST = 23.8, 75.5, 75.2
STOREY = (EAVES - BASE) / 15
LEVEL = [0, 0, 6.3, 10.6, 15.35, 20.15] + [BASE + STOREY*i for i in range(16)]
ARCADE = LEVEL[17]
DEEP = 5.2   # the ornamented front portion of each tower


def grow(ring, d):
    """Offset a convex counterclockwise ring outward."""
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        u, v = (p[0]-a[0], p[1]-a[1]), (b[0]-p[0], b[1]-p[1])
        k, q = hypot(*u), hypot(*v)
        n, r = (u[1]/k, -u[0]/k), (v[1]/q, -v[0]/q)
        t = d / (1 + n[0]*r[0] + n[1]*r[1])
        out.append((p[0]+(n[0]+r[0])*t, p[1]+(n[1]+r[1])*t))
    return out


def opening(w, s, z, width, h, out=.1, split=False, small=False):
    pane = room_window(PANE, *w.pt(s, z))
    if w.model.detail:
        w.panel(s, z-.08, width+.2, h+.16, SASH, out)
        w.panel(s, z, width, h, pane, out+.04)
        w.panel(s, z+h*.5, width, .1, SASH, out+.07)
        if split:
            w.panel(s, z, .13, h, SASH, out+.07)
    elif not small or pane.kind == 67:
        w.panel(s, z, width, h, pane, out)


def bay(w, s, width, first, last, split=False, small=False, back=SPANDREL):
    if back and not small:
        w.panel(s, LEVEL[first]+.1, width+.24, LEVEL[last]+STOREY-LEVEL[first]-.2, back, .06)
    for f in range(first, last+1):
        opening(w, s, LEVEL[f]+.85, width, 2.05, split=split, small=small)


def base(m):
    w = m.wall(SE, NE)
    end = w.length
    piers = [(.95, 1.75), (8.3, 2.35), (16.13, 2.35), (end-.95, 1.75)]
    for s, width in piers:
        w.box(s, 0, width+.25, 1.05, .9, TRIM)
        w.box(s, .9, width, .84, 12.1, STONE)
        w.box(s, 12.65, width+.3, 1.1, 1.6, TRIM)
        if m.detail:
            w.panel(s, 1.2, .12, 11.3, SHADE, .435)
            w.box(s, 12.45, width+.12, 1, .2, SHADE)
            w.box(s, 13.95, width+.55, 1.35, .34, TRIM)
            for q in (-.33, 0, .33):
                w.box(s+q*width, 12.9, .3, .22, .85, STONE, .62)
    for k, (s, width) in enumerate([(4.48, 4.75), (12.21, 4.95), (end-4.48, 4.75)]):
        # Street opening, blank sign band, four tall lights, then a broad window.
        w.panel(s, .15, width, 3.75, SASH, .04)
        if k == 0:
            opening(w, s, .3, 3.0, 3.1, .09, split=True)
            if m.detail:
                for q in (-1.95, 1.95):
                    w.box(s+q, .15, .26, .5, 3.75, TRIM)
                w.box(s, 3.75, 4.16, .5, .26, TRIM)
                w.box(s, 0, 4.4, 1.0, .16, SHADE, .3)
        else:
            for q in (-.25, .25):
                opening(w, s+q*width, .5, width*.45, 3.1, .09)
        w.panel(s, 4.1, width-.3, 1.3, TRIM, .09)
        w.box(s, 5.65, width+.2, .95, .4, TRIM)
        for i in range(4):
            q = s + (i-1.5)*width*.245
            opening(w, q, 6.5, width*.19, 3.25)
            opening(w, q, 10.75, width*.225, 2.6)
        if m.detail:
            w.panel(s, 9.85, width, .75, SPANDREL, .05)
            for i in (-1, 0, 1):
                w.box(s+i*width*.245, 6.35, .2, .3, 3.5, TRIM, .1)
        for q in (-1.38, 1.38):
            opening(w, s+q, 15.65, 1.65, 2.25, split=True)
            if k != 1:
                opening(w, s+q, 20.75, 1.65, 2.1)
        if m.detail:
            w.panel(s, 15.7, .8, 2.15, SPANDREL, .05)
        if k == 1:
            # Plain relief shapes stand in for the carved court panel.
            w.box(s, 20.75, 6.2, .24, 2.2, SPANDREL)
            if m.detail:
                for q in (-1.95, 1.95):
                    w.panel(s+q, 20.95, 1.8, 1.8, TRIM, .15)
                hub = w.pt(s, 21.85, .24)
                n = 16
                rim = [w.pt(s+1.02*cos(tau*i/n), 21.85+1.02*sin(tau*i/n), .2) for i in range(n)]
                for a, b in zip(rim, rim[1:]+rim[:1]):
                    m.tri(hub, a, b, TRIM)
        elif m.detail:
            w.panel(s, 20.9, .75, 1.8, TRIM, .07)
    if m.detail:
        for s, _ in piers:
            w.box(s, 15.75, .95, .3, 2.05, TRIM)
            w.box(s, 20.8, .8, .3, 1.95, TRIM)
    w.box(end/2, 14.35, end, 1.0, .75, TRIM)
    w.box(end/2, 18.55, end, 1.0, .5, TRIM)
    w.box(end/2, 19.25, end, 2.0, .65, TRIM)
    if m.detail:
        for i in range(34):
            w.box((i+.5)*end/34, 19.03, .26, 1.7, .22, SHADE)
    w.box(end/2, 23.25, end, .9, .55, TRIM)
    # The court is closed at the street by a low parapet.
    w.box(12.21, BASE, 7.9, .4, .75, TRIM, -.2)


def tower(m, south):
    p, q = (SE, COURT[0]) if south else (COURT[5], NE)
    front = m.wall(p, q)
    n = front.length
    if south:
        inner = m.wall(COURT[0], COURT[1])
        outer = m.wall(H, SE)
        ring = [p, q, inner.xy(DEEP), outer.xy(outer.length-DEEP)]
        sides = [(inner, 0), (outer, outer.length-DEEP)]
    else:
        inner = m.wall(COURT[4], COURT[5])
        outer = m.wall(NE, C)
        ring = [p, q, outer.xy(DEEP), inner.xy(inner.length-DEEP)]
        sides = [(outer, 0), (inner, inner.length-DEEP)]
    for s, width in ((.93, 1.86), (n/2, 1.2), (n-.93, 1.86)):
        front.box(s, BASE, width, .4, ARCADE-BASE, TERRA)
    for s in (2.68, n-2.68):
        bay(front, s, 1.5, 6, 16)
    for w, at in sides:
        first = 6 if w is inner else 11
        if w is outer:
            w.panel(at+DEEP/2, LEVEL[11], DEEP, EAVES-LEVEL[11]-.4, TERRA, .025)
        for s in (1.7, 3.5):
            bay(w, at+s, 1.1, first, 16)
    # Two cornices and the parapet turn all corners. The arcade spans 17-19.
    m.prism(grow(ring, .32), LEVEL[16]-.25, LEVEL[16]+.05, TRIM, bottom=True)
    m.prism(grow(ring, .75), ARCADE-.35, ARCADE+.2, TRIM, bottom=True)
    m.prism(grow(ring, .5), LEVEL[20]-.4, LEVEL[20], TRIM, bottom=True)
    m.prism(grow(ring, .55), EAVES-.4, EAVES+.05, TRIM, cap=ROOF, bottom=True)
    steps = 10 if m.detail else 5

    def arch(w, s, width):
        w.arch(s, ARCADE+.2, width+.55, 8.85, TRIM, .06, steps)
        w.arch(s, ARCADE+.5, width, 8.1, DARK, .1, steps)
        if m.detail:
            w.panel(s, ARCADE+.5, .14, 7.9, SASH, .13)
            for z in (2.7, 5.4):
                w.panel(s, ARCADE+z, width, .42, SASH, .13)
    for s in (n/2-1.58, n/2+1.58):
        arch(front, s, 2.45)
    for w, at in sides:
        arch(w, at+DEEP/2, 2.5)
    x, y = front.xy(n/2, .22)
    m.column(x, y, ARCADE+.2, .29, 6.4, TRIM, 10 if m.detail else 6, cap=False)
    front.box(n/2, ARCADE+6.6, .95, .85, .5, TRIM)
    for w, spots in [(front, (n/2-1.58, n/2+1.58))]+[(w, (at+DEEP/2,)) for w, at in sides]:
        for s in spots:
            opening(w, s, LEVEL[20]+.8, 1.75, 1.35)
    # A raised open parapet around the front of each roof.
    crest = m.walls(ring)
    for i, w in enumerate(crest):
        if i != 2:
            w.box(w.length/2, EAVES, w.length, .42, 1.35, TRIM, -.21)
    if m.detail:
        for x, y in grow(ring, -.3):
            m.box(x, y, EAVES+1.35, .7, .7, .3, TRIM, front.angle)
            m.column(x, y, EAVES+1.65, .24, .5, TRIM, 6, upper=.05)


def court(m):
    walls = [m.wall(a, b) for a, b in zip(COURT, COURT[1:])]
    for k in (0, 4):
        w = walls[k]
        for t in (7.45, 11.6):
            s = t if k == 0 else w.length-t
            a, b, c, d = (w.xy(s-1.75), w.xy(s-1.05, .72), w.xy(s+1.05, .72), w.xy(s+1.75))
            m.prism([a, b, c, d], BASE, LEVEL[20]+2.9, TERRA, cap=TRIM)
            bay(m.wall(b, c), 1.05, 1.5, 6, 20)
            for side in (m.wall(a, b), m.wall(c, d)):
                bay(side, side.length/2, .52, 6, 20, small=True)
        s = 14.75 if k == 0 else w.length-14.75
        bay(w, s, 1.15, 6, 20)
    for w, width in ((walls[1], 1.25), (walls[2], 2.1), (walls[3], 1.1)):
        bay(w, w.length/2, width, 6, 20, split=width > 2)
        w.box(w.length/2, ARCADE-.3, w.length, .5, .45, TRIM)
        w.box(w.length/2, EAVES-.5, w.length, .6, .5, TRIM)
    for k in (0, 4):
        w = walls[k]
        s = (w.length+DEEP)/2 if k == 0 else (w.length-DEEP)/2
        w.box(s, EAVES-.5, w.length-DEEP, .6, .5, TRIM)


def rear(m):
    # New Street: two bays, with thin courses above floors three and four.
    w = m.wall(F, G)
    for s in (3.15, w.length-3.15):
        w.panel(s, .3, 3.9, 4.6, SASH, .04)
        opening(w, s, .7, 3.4, 3.4, .07, split=True)
        w.panel(s, 6.5, 3.5, 8.2, SPANDREL, .025)
        for f in (2, 3, 4, 5):
            opening(w, s, LEVEL[f]+.95, 2.9, 2.35, split=True)
        bay(w, s, 2.9, 6, 20, split=True, back=None)
    for z, d in ((5.35, .6), (14.75, .5), (19.4, .5), (WEST-.55, .75)):
        w.box(w.length/2, z, w.length, d, .4, TRIM)
    # Plain light-court walls above the seven-storey neighbor.
    w = m.wall(E, F)
    for i in range(6):
        bay(w, 2+i*3.62, 1.35, 7, 20, back=None)
    w = m.wall(D, E)
    for i in range(4):
        bay(w, 2.2+i*3.9, 1.35, 7, 20 if i < 2 else 19, back=None)
    # Close the narrow survey seam to the lower neighbor on New Street.
    m.prism([(-9.2, -2.42), (-9.2, -1.52), (-30.6, 1.42), (-30.95, .52)], 0, 24.6, PARTY)


def fan(m, x, y, z, size, height):
    m.box(x, y, z, size, size, height, STEEL, bottom=False)
    m.column(x, y, z+height, size*.36, .32, "d0d1cc", 12 if m.detail else 8, cap=SASH)


def roof(m):
    m.prism(HOUSE, EAVES, 79.3, PLAIN, cap=ROOF)
    # Parapets where the bulkhead does not already meet the outer wall.
    for a, b in [(NE, C), (C, D), (D, (-8.87, 3.62)), (J, F), (F, G), (G, H),
                 ((3.82, -12.75), SE)] + list(zip(COURT, COURT[1:])):
        w = m.wall(a, b)
        z = WEST if a in (J, F, G) else EAVES
        w.box(w.length/2, z, w.length, .36, .72, TRIM, -.18)
    # Conical tank, cooling units and vents, positioned by eye.
    m.column(-11, -6, 79.3, 1.9, .5, STEEL, 18 if m.detail else 10, cap=False)
    m.column(-11, -6, 79.8, 2.02, .9, "c5c7c3", 18 if m.detail else 10, upper=0)
    fan(m, -6, 0, 79.3, 2.9, 1.0)
    fan(m, 10, -10.5, EAVES, 3.1, 2.2)
    m.box(10, -7, EAVES, 3.3, 2.7, 2.4, PLAIN, top=ROOF, bottom=False)
    m.column(-17, -5, WEST, .8, 1.4, STEEL, 8)
    if m.detail:
        m.box(-4, 6.5, EAVES, 1.1, 1.8, 1.0, STEEL, bottom=False)
        m.column(-24, -9, WEST, .35, .9, STEEL, 8)


def build(m):
    m.prism([SE, NE, C, D, E, F, G, H], 0, BASE, STONE, cap=False)
    m.cap(COURT[::-1], BASE, ROOF)
    shaft = [SE, *COURT, NE, C, D, E, J, H]
    for i, w in enumerate(m.walls(shaft)):
        paint = TERRA if i < 7 else PARTY if i in (8, 11, 12) else PLAIN
        m.quad(w.pt(0, BASE), w.pt(w.length, BASE), w.pt(w.length, EAVES), w.pt(0, EAVES), paint)
    m.cap(shaft, EAVES, ROOF)
    m.prism([J, F, G, H], BASE, WEST, PLAIN, cap=ROOF)
    base(m)
    tower(m, True)
    tower(m, False)
    court(m)
    rear(m)
    roof(m)
