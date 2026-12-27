"""Kimball's limestone Gothic slab beside Trinity churchyard.

+X runs up the churchyard side towards Broadway, +Y crosses Thames Street.
Heights are metres above the 32 ft survey datum, so Broadway is close to Z 1.
"""
from math import cos, pi, sin, tan
from art import ashlar, circle, glass, metal, room_window, standing_seam, warm

PLACE = dict(name="Trinity Building", at=[-74.0116413, 40.7087195], angle=-29.4246,
             group="landmark", order=126, detail=84,
             view=[4, 0, 63, 18.45, 40, -22], anchor=[35.7, 4.85, 115],
             replace=[[(-36, -8), (37, -8), (37, 7), (-36, 8)],
                      [(13.9, 10.6), (15.1, 10.6), (15.1, 19.2), (13.9, 19.2)]])

# Collinear survey points are dropped. Every remaining corner is unchanged.
SITE = [(-39.05, -10.89), (-26.97, -11.09), (-26.95, -9.69), (40.26, -10.81),
        (40.55, 7.33), (38.53, 9.70), (-40.13, 11.00)]
TOWER = (35.7, 4.85)

STONE = ashlar("e2d6bf")
TRIM = "f0e5d0"
SHADE = "a4998a"
GRANITE = ashlar("a3968f")
GRAVEL = "b3a488"
SEAM = standing_seam("8d968f")
GREEN = metal("3f6a5c")
COPPER = metal("8bbb9d")
COPPER_LIGHT = metal("a9cbae")
DARK = "3f4a4c"
PANE = "4b5b66"

ROOF, COPE = 87.35, 88.65
CORNICE = 20.0
SHAFT = 20.35
STOREY = 3.94


def floor(n):
    """Sill level of a numbered storey."""
    if n == 1:
        return 2.1
    if n < 5:
        return 8.05 + 4.3*(n-2)
    if n < 18:
        return SHAFT + STOREY*(n-5) + .95
    return 72.95 + 4.15*(n-18)


def grow(ring, d):
    """Offset each side of the plan by the same distance."""
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        ux, uy, vx, vy = p[0]-a[0], p[1]-a[1], b[0]-p[0], b[1]-p[1]
        l, k = (ux*ux+uy*uy)**.5, (vx*vx+vy*vy)**.5
        n1, n2 = (uy/l, -ux/l), (vy/k, -vx/k)
        q = d/(1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((p[0]+(n1[0]+n2[0])*q, p[1]+(n1[1]+n2[1])*q))
    return out


def octagon(apothem):
    return circle(*TOWER, apothem/cos(pi/8), 8, pi/8)


def windows(w, s, n, pair, height=2.15):
    """One bay on one floor. Occupied rooms match in both versions."""
    m, z = w.model, floor(n)
    offsets = (-.79, .79) if pair else (0,)
    for d in offsets:
        paint = room_window(PANE, *w.pt(s+d, z))
        if m.detail or paint != glass(PANE):
            w.panel(s+d, z, 1.12, height, paint, .085)
    if m.detail:
        w.panel(s, z-.24, 3.1 if pair else 1.6, .22, TRIM, .13)
    else:
        w.panel(s, z, 2.7 if pair else 1.12, height, glass(PANE), .045)


def tall(w, s, z, width, height, out=.09):
    """A traceried window through two or three storeys."""
    m = w.model
    paint = room_window(PANE, *w.pt(s, z))
    if m.detail:
        w.arch(s, z-.05, width+.62, height+.36, TRIM, out-.045, 8)
    w.arch(s, z, width, height, glass(DARK), out, 8 if m.detail else 4)
    if paint != glass(PANE):
        w.panel(s-width/4, z+.2, width*.36, 1.9, paint, out+.035)
    if m.detail:
        w.panel(s, z, .17, height-.2, TRIM if width > 3.3 else GREEN, out+.05)
        w.panel(s, z+height*.4, width, .55, GREEN, out+.065)


def gable(w, s, z, width, rise, out=.5):
    """A solid pointed hood standing off the wall."""
    m, h = w.model, width/2
    p = [(s-h, z), (s+h, z), (s+h, z+.4), (s, z+rise), (s-h, z+.4)]
    face = [w.pt(*q, out) for q in p]
    back = [w.pt(*q, 0) for q in p]
    m.tri(face[0], face[1], face[2], TRIM)
    m.tri(face[0], face[2], face[4], TRIM)
    m.tri(face[4], face[2], face[3], STONE)
    for i in range(5):
        j = (i+1) % 5
        m.quad(back[i], back[j], face[j], face[i], TRIM)


def featured(w, s):
    """The enriched groups that alternate up the shaft."""
    for n, h in ((6, .95), (12, .95)):
        w.box(s, floor(n)-.95, 3.75, .75, h, TRIM, .37)
    for n in (7, 13):
        for d in (-1.75, 1.75):
            w.panel(s+d, floor(n-1), .28, STOREY+2.4, TRIM, .17)
    w.arch(s, floor(8)-.35, 3.75, 3.6, TRIM, .055, 8)
    for d in (-1.75, 1.75):
        w.box(s+d, floor(14)-.6, .33, .36, 3.0, TRIM, .18)
    gable(w, s, floor(14)+2.3, 4.0, 1.75)


def pavilion(w, s, wide=4.35):
    """A gabled base bay, plain shaft and triple-height Gothic crown."""
    m = w.model
    for n in range(5, 19):
        windows(w, s, n, True)
        for d in (-wide, wide):
            windows(w, s+d, n, False)
    for n in (2, 3, 4, 19, 20):
        for d in (-wide, wide):
            windows(w, s+d, n, False)
    for d in ((-1.35, 0, 1.35) if m.detail else (0,)):
        w.panel(s+d, floor(2), 1.02 if m.detail else 3.7, 2.4, glass(PANE), .085)
    for d in (-.92, .92):
        tall(w, s+d, floor(3)-.2, 1.42, 7.7)
    tall(w, s, 76.75, 3.35, 11.1, .13)
    gable(w, s, CORNICE-.1, 5.5, 3.0, .78)
    if m.detail:
        for d in (-2.45, 2.45):
            w.box(s+d, 7.3, .5, .46, 13.9, TRIM, .23)
            w.box(s+d, 76.2, .5, .5, 13.5, TRIM, .25)
        w.box(s, floor(3)-.95, 4.4, .55, .7, TRIM, .27)
        w.box(s, 75.75, 5.4, .8, .7, TRIM, .4)
        featured(w, s)


def battlement(w, s, width, depth=1.0):
    """A curved, ribbed panel above an end bay."""
    m = w.model
    n, h = 6 if m.detail else 4, width/2
    low, top = 91.75, 92.55
    curve = [(s+h*(1-2*i/n), low+(top-low)*(1-(1-2*i/n)**2)) for i in range(n+1)]
    path = [(s-h, ROOF), (s+h, ROOF)] + curve
    f, b = [[w.pt(*p, o) for p in path] for o in (.32, .32-depth)]
    for i in range(1, len(path)-1):
        m.tri(f[0], f[i], f[i+1], STONE)
        m.tri(b[0], b[i+1], b[i], STONE)
    for i in range(1, len(path)):
        j = (i+1) % len(path)
        m.quad(f[i], b[i], b[j], f[j], TRIM)
    if m.detail:
        for i in range(8):
            w.panel(s+(i-3.5)*width*.092, 89.6, .23, 1.75, SHADE, .37)


def bar(w, a, b, z, h, out, paint, inside=0):
    w.box((a+b)/2, z, b-a, out+inside, h, paint, (out-inside)/2)


def cupola(m):
    base = octagon(4.85)
    m.prism(base, ROOF, 99.6, STONE, False)
    m.prism(octagon(5.35), 99.6, 100.3, TRIM, bottom=True)
    m.prism(octagon(4.9), 100.3, 101.95, STONE, GRAVEL)
    for i, w in enumerate(m.walls(base)):
        c = w.length/2
        w.arch(c, 90.1, 1.75, 8.3, glass(DARK), .09, 8 if m.detail else 4)
        x, y = octagon(5.0)[i]
        m.column(x, y, 100.2, .4, 3.9, TRIM, 4, 0)
        if m.detail:
            w.arch(c, 90, 2.35, 8.65, TRIM, .05, 8)
            w.panel(c, 90.1, .16, 8, TRIM, .14)
            w.panel(c, 94.2, 1.75, .5, GREEN, .15)
            m.box(x, y, ROOF, .62, .62, 12.2, TRIM, pi*i/4+pi/8, False, False)
    # Two copper lanterns below the ribbed dome.
    lower, upper = octagon(3.35), octagon(2.72)
    m.prism(lower, 101.95, 106.4, COPPER, False)
    m.prism(octagon(3.85), 106.4, 106.95, COPPER_LIGHT, bottom=True)
    m.prism(upper, 106.95, 109.1, COPPER, False)
    m.prism(octagon(3.1), 109.1, 109.5, COPPER_LIGHT, bottom=True)
    for i, (w, u) in enumerate(zip(m.walls(lower), m.walls(upper))):
        w.arch(w.length/2, 102.7, 1.25, 3.1, glass(DARK), .06, 6 if m.detail else 3)
        u.panel(u.length/2, 107.5, 1.25, 1.1, glass(DARK), .06)
        if m.detail:
            w.panel(w.length/2, 102.7, .13, 2.9, COPPER_LIGHT, .1)
            x, y = octagon(3.6)[i]
            m.column(x, y, 106.95, .2, 1.5, COPPER_LIGHT, 4, 0)
    m.dome(*TOWER, 109.5, 2.78, 2.75, COPPER_LIGHT, 16 if m.detail else 8,
           5 if m.detail else 3)
    m.column(*TOWER, 112.1, .42, .75, COPPER, 6, .16)
    m.column(*TOWER, 112.8, .16, 1.85, COPPER_LIGHT, 4, .04)


def block(m, x0, x1, y0, y1, z0, z1, side, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, side, 0, cap, False)


def rooftop(m):
    """Survey levels for the penthouses, tank, fans and bridge."""
    shed = "8f968f"
    block(m, -30.4, -20.9, -5.4, 5.7, ROOF, 90.65, shed, SEAM)
    block(m, -20.9, -.5, -5.6, -2.55, ROOF, 90.5, shed, SEAM)
    block(m, -20.9, -13.7, -2.55, 1.9, ROOF, 91.8, "a57d62", "b2927a")
    block(m, -13.7, 4.4, -2.55, 1.9, ROOF, 91.95, "a3aaa2", "a8aba3")
    block(m, .2, 8.7, -8.9, -2.55, ROOF, 90.65, shed, SEAM)
    block(m, 4.4, 19.0, -2.55, 1.9, ROOF, 91.6, "a3aaa2", "a8aba3")
    block(m, .0, 13.1, 2.7, 6.9, ROOF, 90.55, shed, SEAM)
    block(m, 19.0, 29.6, 1.0, 3.8, ROOF, 90.6, "a9b3a5", "a4b19f")
    block(m, 12.2, 19.0, -6.2, -2.55, ROOF, 90.55, shed, SEAM)
    m.column(15.0, -3.6, 90.5, 2.45, 4.3, "82664b", 14 if m.detail else 8, cap="b08a62")
    m.column(15.0, -3.6, 94.8, 2.5, .45, "ad8963", 14 if m.detail else 8, .3)
    # Twin-cell cooling tower on an open steel stand.
    white = "c9c8bf"
    m.box(25.4, -4.95, 90.1, 8.3, 8.4, 4.45, white)
    for dy in (-2.05, 2.05):
        m.column(25.8, -4.95+dy, 94.55, 1.65, .3, "8e928e", 12 if m.detail else 6,
                 cap="394145")
    for x in (21.7, 29.1):
        for y in (-8.7, -1.2):
            block(m, x-.15, x+.15, y-.15, y+.15, ROOF, 90.1, "70777a")
    if m.detail:
        for z in (91.2, 92.2, 93.2):
            m.box(25.4, -4.95, z, 8.42, 8.52, .2, "969c9a", 0, False, False)
        for x, y in ((-35.5, 7.0), (-35.0, -1.0), (-24.5, -8.0), (-17.8, -7.7), (-11.6, -7.8),
                     (-8.0, 7.2), (-5.4, 6.0), (21.0, 7.5), (33.8, -7.2)):
            block(m, x-.7, x+.7, y-.55, y+.55, ROOF, 88.95, "c5b898")
    # The 1912 footbridge keeps the full width of its survey outline.
    iron = metal("52645b")
    m.box(14.5, 14.85, 88.45, 1.35, 9.5, .3, iron)
    for x in (13.88, 15.12):
        m.box(x, 14.85, 88.75, .1, 9.5, 1.35, iron, 0, None, False)
        if m.detail:
            arc = [(x, 10.15+9.4*i/6, 88.35-1.7*(1-2*i/6)**2) for i in range(7)]
            m.rail(arc, .11, iron, 4)
            for i in range(9):
                m.box(x, 10.7+i*1.04, 89.0, .14, .62, .8, "93a094", 0, False, False)


def build(m):
    m.prism(SITE, .9, ROOF, STONE, GRAVEL)
    m.prism(grow(SITE, .16), -4.5, 1.25, GRANITE)
    m.prism(grow(SITE, .72), CORNICE-.35, CORNICE+.4, TRIM, bottom=True)
    for z, h, d in ((6.75, .4, .3), (31.95, .34, .24), (55.6, .34, .24), (67.45, .3, .2),
                    (75.55, .34, .25)):
        if m.detail:
            m.prism(grow(SITE, d), z, z+h, TRIM, bottom=True)
        else:
            m.sides(grow(SITE, .1), z, grow(SITE, .1), z+h, TRIM)

    flank = m.wall(SITE[0], SITE[1])
    south = m.wall(SITE[2], SITE[3])
    east = m.wall(SITE[3], SITE[4])
    angle = m.wall(SITE[4], SITE[5])
    north = m.wall(SITE[5], SITE[6])
    west = m.wall(SITE[6], SITE[0])
    end = south.length-6.05

    # Two pavilions frame eleven bays above the churchyard.
    pavilion(flank, 6.04)
    pavilion(south, end)
    step = (south.length-12.1)/11
    for i in range(11):
        s = step*(i+.5)
        south.arch(s, 1.75, 3.15, 4.65, glass(DARK), .09, 7 if m.detail else 3)
        tall(south, s, 7.75, 3.0, 7.4)
        tall(south, s, 76.75, 2.95, 7.65)
        for n in (4, *range(5, 19)):
            windows(south, s, n, True)
        if m.detail and i % 2:
            featured(south, s)
        if m.detail and i:
            south.box(step*i, 7.2, .5, .4, 12.4, TRIM, .2)
            south.box(step*i, 76, .55, .5, 8.9, TRIM, .25)
            south.box(step*i, COPE, .5, .5, .8, TRIM, -.1)
    bar(south, 0, end-6.05, 85.1, .55, .55, TRIM)
    if m.detail:
        south.row(66, 84.45, .55, .42, SHADE, 0, .1)

    # Trinity Place has a pair of matching end bays.
    pavilion(west, 6.35, 4.1)
    pavilion(west, 15.75, 4.1)
    west.panel(west.length/2, -1.0, 2.3, 2.15, glass(DARK), .22)

    # Old Broadway bay to the south, the 1907 tower to the north.
    pavilion(east, 4.85, 3.75)
    for n in (*range(2, 21),):
        windows(east, 13.7, n, n < 5)
        windows(angle, angle.length/2, n, False)
        for s in (2.25, north.length-2.25):
            windows(north, s, n, False)
    for w, s, width in ((east, 2.75, 3.0), (east, 6.95, 3.0), (east, 13.7, 2.5),
                        (angle, angle.length/2, 1.6), (flank, 6.04, 2.8), (south, end, 2.8),
                        (west, 6.35, 2.6), (west, 15.75, 2.6)):
        door = w is east and s == 6.95
        w.arch(s, 1.3, width, 5.1, warm("9b8158") if door else glass(DARK), .1,
               8 if m.detail else 4)
    if m.detail:
        for s in (.75, 4.85, 9.0):
            east.box(s, 1.25, .72, .75, 4.0, TRIM, .37)
            east.box(s, 5.25, .5, .5, 1.5, TRIM, .25)
        gable(east, 6.95, 6.95, 2.7, 1.4, .55)
        for w, s in ((east, 13.7),):
            w.box(s, floor(12)-.95, 2.3, .7, .9, TRIM, .35)
            w.box(s, floor(6)-.95, 2.3, .7, .9, TRIM, .35)
            gable(w, s, floor(14)+2.3, 2.3, 1.2)
        for s in (9.85, east.length-.35):
            east.box(s, 1.25, .42, .4, 86, TRIM, .2)

    # Thames Street is plain, paired sash on every storey.
    for i in range(14):
        s = 6.7+(north.length-13.4)*i/13
        for n in range(1, 21):
            windows(north, s, n, True)

    # Verdigris gallery on the three formal elevations.
    for w, a, b in ((flank, -1.1, flank.length+.6), (south, .1, south.length+1.1),
                    (east, 0, 9.7), (west, 0, west.length)):
        bar(w, a, b, 71.35, .5, 1.1, GREEN)
        if m.detail:
            w.model.wall(w.xy(a), w.xy(b)).row(round((b-a)/1.25), 70.55, .8, .3, GREEN, .2, .3)
            bar(w, a, b, 71.85, .55, 1.0, GREEN, -.9)

    # Parapets follow separate surveyed levels.
    bar(south, 0, end-6.05, ROOF, COPE-ROOF, .3, STONE, 1.0)
    bar(north, 11, north.length, ROOF, 88.75-ROOF, .1, STONE, .8)
    for w, a, b in ((flank, 0, flank.length), (south, end-6.05, south.length),
                    (west, 0, west.length), (east, 0, 9.8)):
        bar(w, a, b, ROOF, 90.25-ROOF, .2, STONE, .65)
        if m.detail:
            bar(w, a, b, 90.25, .22, .36, TRIM, .72)
    for w, s, width in ((flank, 6.04, 5.6), (south, end, 5.6), (west, 6.35, 5.4),
                        (west, 15.75, 5.4), (east, 4.85, 5.4)):
        battlement(w, s, width)
    rooftop(m)
    cupola(m)
