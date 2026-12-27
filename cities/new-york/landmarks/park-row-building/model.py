"""Twin copper cupolas over a stone Park Row front, with plain brick wings and light courts behind."""
from math import cos, pi, sin, tau
from art import ashlar, brick, glass, metal, rectangle, room_window, warm

PLACE = dict(name="Park Row Building", at=[-74.0077774, 40.7111802], angle=18.905,
             group="tower", order=112, detail=84, view=[-2, 12, 66.0, 18.2, 55.0, 187],
             anchor=[-2, 17.6, 118.9], replace=[[0.5, -2.5, 7, 7]])

STONE = ashlar("cdbb9d")
TRIM = "ddcdb0"
SHADE = "a8967b"
BRICK = brick("a5735f")
TAN = brick("b2987a")
COPPER = "6fa893"
DOME = metal("4d6159")
ROOF = "aaa59a"
STEEL = "b9a993"
PANE = "46545e"

GROUND, SHOP, LOFT, SHAFT, EAVE, ROOFTOP, WING = -2.5, 9.4, 17.6, 21.4, 97.6, 101.4, 95.4
STEP = (EAVE-SHAFT)/21
NORTH, RECESS = 22.27, 21.55
WEST, EAST = -8.6, 4.85          # inner edges of the two end piers
TOWERS = ((-13.34, 17.6), (9.59, 17.6))

# Survey outline divided at the roof steps. The triangular alley court is estimated.
FRONT = [(-18.09, 8.92), (-2.49, 8.92), (-2.49, -7.5), (14.32, -7.5), (14.34, NORTH), (EAST, NORTH),
         (EAST, RECESS), (WEST, RECESS), (WEST, NORTH), (-18.09, NORTH)]
ANN = [(-18.10, 1.05), (-18.11, -10.55), (-21.08, -12.97), (-17.67, -18.31), (-12.48, -14.94),
       (-13.19, -13.84), (-5.34, -8.74), (-4.61, -9.86), (-1.92, -8.11), (-1.92, -7.5),
       (-2.49, -7.5), (-2.49, 1.06)]
ALLEY = [(-1.92, -7.5), (-1.89, -13.2), (9.4, -13.2), (-1.87, -20.3), (-1.86, -22.07),
         (-3.59, -23.19), (.58, -29.62), (14.31, -23.65), (14.32, -7.5)]


def story(n):
    return SHAFT+(n-6)*STEP


def pane(m, w, s, z, width, h, sill=None, split=False):
    w.panel(s, z, width, h, room_window(PANE, *w.pt(s, z)), .05)
    if m.detail and sill:
        w.panel(s, z-.24, width+.3, .24, sill, .09)
    if m.detail and split:
        w.panel(s, z, .11, h, SHADE, .08)


def grid(m, w, spots, first, last, width=1.05, h=1.8, sill=None, court=False):
    for n in range(first, last+1):
        for s in spots:
            # Deep in a court the overview keeps only the occupied rooms.
            if court and not m.detail and n < 15 and room_window(PANE, *w.pt(s, story(n)+.95)) == glass(PANE):
                continue
            pane(m, w, s, story(n)+.95, width, h, sill)


def balcony(m, w, s, z, width, out):
    """A shallow stone balcony. The open rail is simplified to a solid parapet."""
    if not m.detail:
        w.box(s, z-.3, width, out, 1.25, TRIM, out/2)
        return
    w.box(s, z-.3, width, out, .3, TRIM, out/2)
    w.box(s, z, width, .22, .95, TRIM, out-.11)
    if m.detail:
        for side in (-1, 1):
            w.box(s+side*(width/2-.1), z, .2, out-.2, .95, TRIM, out/2-.1)
        for j in range(4):
            w.box(s+(j-1.5)*width*.29, z-1.15, .3, out*.7, .85, SHADE, out*.35)


def bowed(m, w, z):
    """The projecting middle balcony, canted at both ends."""
    c, half = w.length/2, w.length/2
    ring = [w.xy(c+u, v) for u, v in ((-half, 0), (-half*.55, 1.35), (half*.55, 1.35), (half, 0))]
    ring = ring[::-1] if turns(ring) < 0 else ring
    m.prism(ring, z-.35, z+.95, TRIM, cap=SHADE, bottom=True)
    if m.detail:
        for j in range(1, 5):
            w.box(w.length*j/5, z-2.1, .5, .9, 1.75, SHADE, .45)


def turns(ring):
    return sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(ring, ring[1:]+ring[:1]))


def cornice(m, w, z, ends=.9):
    s, width = w.length/2, w.length+ends
    w.box(s, z, width, .8, .7, COPPER, .4)
    w.box(s, z+1.35, width+.5, 1.7, .75, COPPER, .75)
    if m.detail:
        count = max(3, round(width/1.55))
        for j in range(count):
            w.box(s+(j-(count-1)/2)*width/count, z+.45, .42, 1.25, .9, COPPER, .62)
    else:
        w.box(s, z+.7, width, 1.2, .65, COPPER, .6, top=False)


def end_pier(m, w):
    size = w.length
    spots = [size/2+u for u in (-2.25, 0, 2.25)]
    pairs = [size/2-1.75, size/2+1.75]
    for z in (SHOP+1.35, SHOP+5.0):
        for s in pairs:
            pane(m, w, s, z, 2.05, 2.55, TRIM, True)
    for s in spots:
        pane(m, w, s, LOFT+1.0, 1.35, 2.0, TRIM)
    grid(m, w, spots, 6, 26, 1.25, 2.0, TRIM)
    if m.detail:
        for n in range(6, 27):
            w.panel(size/2, story(n)+3.02, 6.3, .34, TRIM, .07)
        for j in range(5):
            w.panel(size/2, SHOP+1.2+j*1.55, size, .09, SHADE, .04)
    balcony(m, w, size/2, story(10)+.35, 7.4, 1.1)
    balcony(m, w, size/2, story(18)+.35, 7.4, 1.1)
    for n in (11, 22):
        w.box(size/2, story(n)+.1, size+.2, .4, .5, TRIM, .2)
    cornice(m, w, EAVE)
    w.box(size/2, EAVE+2.1, size, .35, ROOFTOP-EAVE-1.75, TRIM, -.12)


def middle(m, w):
    size, bay = w.length, w.length/5
    for j in range(5):
        s = bay*(j+.5)
        for z in (SHOP+1.35, SHOP+5.0):
            pane(m, w, s, z, 1.9, 2.55, None, True)
        for n in range(5, 27):
            z = LOFT+1.0 if n == 5 else story(n)+.85
            pane(m, w, s, z, 1.85, 2.15, None, True)
            if m.detail and n > 6 and n not in (11, 14, 18, 22):
                w.panel(s, story(n)-.05, 1.85, .55, SHADE, .06)
    # Each stretch of pilasters stops at a belt course. The top one has round columns.
    for low, high in ((6, 11), (11, 14), (14, 17), (17, 18), (18, 22)):
        z, top = story(low)+.45, story(high)
        for j in range(1, 5):
            if m.detail:
                w.box(bay*j, z, .72, .42, top-z, STONE, .21)
                w.box(bay*j, top-.45, .92, .56, .4, TRIM, .28)
            else:
                w.panel(bay*j, z, .72, top-z, TRIM, .2)
    for j in range(1, 5):
        w.box(bay*j, story(22)+.95, .95, .85, 2.7, TRIM, .42)
        m.column(*w.pt(bay*j, story(23)+.02, .42), .42, EAVE-story(23), TRIM, 10 if m.detail else 5,
                 upper=.36, cap=False)
        if m.detail:
            w.box(bay*j, EAVE-.75, 1.05, .95, .7, SHADE, .44)
    for n in (6, 14, 17, 18):
        w.box(size/2, story(n), size, .5, .45, TRIM, .25)
    bowed(m, w, story(11)+.4)
    bowed(m, w, story(22)+.1)
    cornice(m, w, EAVE, 0)
    w.box(size/2, EAVE+2.1, size, .35, 1.1, COPPER, .1)
    for j in range(6):
        w.box(.6+(size-1.2)*j/5, EAVE+3.2, .5, .5, .85, COPPER, .1)
    # Four plain standing forms on consoles recall the 1899 figures without portraying them.
    for j in (0, 1, 4, 5):
        s = min(max(bay*j, .35), size-.35)
        if not m.detail:
            w.box(s, SHOP+1.1, .9, 1.2, 5.8, TRIM, .6)
            continue
        w.box(s, SHOP+1.1, .85, 1.2, 2.9, SHADE, .6)
        w.box(s, SHOP+4.0, 1.15, 1.45, .3, TRIM, .72)
        m.column(*w.pt(s, SHOP+4.3, .75), .43, 2.4, TRIM, 8, upper=.3)
        m.ellipsoid(*w.pt(s, SHOP+6.65, .75), .2, .2, .29, TRIM, 6, 4)


def storefront(m):
    """The 1930 metal and glass base, with every sign panel left blank."""
    w = m.wall((14.34, NORTH), (-18.09, NORTH))
    w.box(w.length/2, GROUND, w.length, .75, SHOP-GROUND, metal("4b4943"), -.375)
    bay = (w.length-2)/7
    for j in range(7):
        s = 1+bay*(j+.5)
        w.panel(s, .35, bay-.7, 3.45, warm("6d6252") if j in (1, 3, 5) else glass("394750"), .05)
        w.panel(s, 3.95, bay-.7, .85, "26282a", .07)
        w.panel(s, 4.95, bay-.7, .7, metal("a88c55"), .05)
        w.panel(s, 5.8, bay-.7, 2.55, room_window(PANE, *w.pt(s, 5.8)), .05)
        if m.detail:
            w.panel(s, .35, .12, 3.45, metal("8f836c"), .09)
            w.panel(s, 5.8, .12, 2.55, metal("8f836c"), .09)
    for j in range(1, 7):
        if not m.detail:
            w.panel(1+bay*j, -.4, .5, 9.0, metal("77705f"), .3)
        else:
            w.box(1+bay*j, -.4, .5, .3, 9.0, metal("77705f"), .15)
            w.panel(1+bay*j, 7.4, .5, 1.1, metal("b99a5b"), .32)
    for s in (.5, w.length-.5):
        w.box(s, GROUND, 1.0, .5, SHOP-GROUND, STONE, .2)
    w.box(w.length/2, 3.85, bay*.8, 1.6, .22, metal("6b675d"), .85)
    w.box(w.length/2, SHOP-.6, w.length, .5, .5, TRIM, .25)
    w.box(w.length/2, SHOP-.1, w.length+.3, 1.25, .55, TRIM, .6)


def tower(m, x, y):
    n = 24 if m.detail else 10
    base, belt, spring = ROOFTOP, 108.3, 109.6
    m.column(x, y, base, 3.85, belt-base, TAN, n, cap=False, phase=pi/n)
    # Three bays face each side between the diagonal piers.
    for side in range(4):
        for j in (-1, 0, 1):
            a = side*pi/2+j*.36
            px, py = x+3.86*cos(a), y+3.86*sin(a)
            tx, ty = -sin(a), cos(a)
            w = m.wall((px-tx*.45, py-ty*.45), (px+tx*.45, py+ty*.45))
            for z, h in ((base+.7, 1.9), (base+4.0, 2.1)):
                w.panel(.45, z, .9, h, room_window(PANE, px, py, z), .06)
            if m.detail:
                w.panel(.45, base+2.95, .95, .75, TRIM, .07)
        if m.detail:
            for j in (-.18, .18):
                a = side*pi/2+j
                m.box(x+3.95*cos(a), y+3.95*sin(a), base, .3, .4, belt-base, TAN, a, top=False)
    m.column(x, y, belt, 4.15, .75, COPPER, n, cap=False, phase=pi/n)
    m.column(x, y, belt+.75, 4.5, spring-belt-.75, COPPER, n, phase=pi/n)
    steps, tall = (6, 4.6) if m.detail else (4, 4.6)
    stop = .33*pi
    curve = [(4.2*cos(stop*i/steps), spring+tall*sin(stop*i/steps)) for i in range(steps+1)]
    m.lathe(x, y, curve, DOME, n)
    if m.detail:
        for j in range(12):
            a = tau*(j+.5)/12
            for (r1, z1), (r2, z2) in zip(curve[::2], curve[2::2]):
                m.beam((x+r1*cos(a), y+r1*sin(a), z1), (x+r2*cos(a), y+r2*sin(a), z2), .06, COPPER, 3)
        for j in range(8):
            a = tau*(j+.5)/8
            r, z = curve[2]
            centre = (x+r*cos(a), y+r*sin(a), z)
            m.beam(centre, (centre[0]+.28*cos(a), centre[1]+.28*sin(a), z), .42, COPPER, 8)
            m.box(centre[0]+.24*cos(a), centre[1]+.24*sin(a), z-.2, .14, .4, .4, "2d3838", a)
    for j in range(4):
        a = pi/4+j*pi/2
        px, py = x+4.35*cos(a), y+4.35*sin(a)
        k = 8 if m.detail else 6
        m.column(px, py, base, .95, belt-base-.6, TAN, k, cap=False, phase=pi/8)
        m.column(px, py, belt-.6, 1.05, 2.0, COPPER, k, phase=pi/8)
        m.column(px, py, belt+1.4, .92, .75, DOME, k, upper=.55, cap=False, phase=pi/8)
        m.column(px, py, belt+2.15, .55, .35, DOME, k, upper=.2, phase=pi/8)
    # Lantern. Its finial meets the surveyed 118.9 m height.
    foot = curve[-1][1]-.05
    m.column(x, y, foot, 2.15, .75, COPPER, 8, phase=pi/8)
    if m.detail:
        for j in range(8):
            a = pi/8+tau*j/8
            m.box(x+1.72*cos(a), y+1.72*sin(a), foot+.75, .42, .4, 1.8, COPPER, a, top=False, bottom=False)
    else:
        m.column(x, y, foot+.75, 1.65, 1.8, "4f7468", 8, cap=False, phase=pi/8)
    m.column(x, y, foot+2.55, 2.2, .4, COPPER, 8, phase=pi/8, cap=COPPER)
    if m.detail:
        m.cap([(px, py) for px, py in rectangle(x, y, 2.6, 2.6)][::-1], foot+2.54, "4f7468")
    lid = foot+2.95
    m.dome(x, y, lid, 1.8, 118.55-lid, COPPER, 12 if m.detail else 8, 4 if m.detail else 3)
    m.column(x, y, 118.35, .28, .55, COPPER, 6)


def ann_street(m, w):
    size = w.length
    m.quad(w.pt(0, GROUND, .04), w.pt(size, GROUND, .04), w.pt(size, WING, .04), w.pt(0, WING, .04), STONE)
    spots = [size*(j+.5)/3 for j in range(3)]
    for n in range(3, 26):
        for s in spots:
            z = SHOP+(n-3)*4.0+1.1 if n < 6 else story(n)+.95
            w.panel(s, z, 1.1, 1.9, room_window(PANE, *w.pt(s, z)), .1)
    w.panel(size/2, .2, 3.8, 3.5, glass("394750"), .1)
    w.box(size/2, SHOP-.3, size+.2, .7, .6, TRIM, .35)
    w.box(size/2, SHAFT-.4, size+.2, .5, .5, TRIM, .25)
    for n in (11, 18, 25):
        balcony(m, w, size/2, story(n)+.35, 5.4, 1.0)
    w.box(size/2, WING-.7, size+.8, 1.5, 1.2, COPPER, .6)


def struts(m, a, b, first, gap, rise):
    """Eight steel braces hold each light court open."""
    for i in range(8):
        z = first+i*gap
        mid = ((a[0]+b[0])/2, (a[1]+b[1])/2)
        if rise and m.detail:
            points = [(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, z+rise*4*t*(1-t)) for t in (0, .25, .5, .75, 1)]
            m.rail(points, .24, STEEL, 4)
        else:
            m.beam((*a, z), (*mid, z+rise), .24, STEEL, 3)
            m.beam((*mid, z+rise), (*b, z), .24, STEEL, 3)


def roofscape(m):
    # The 1940 elevator housing: flat to the west and faceted toward the east.
    curve = [(8.0+5.9*sin(pi*j/8), .3-6.6*cos(pi*j/8)) for j in range(9)]
    house = [(4.9, -6.3)]+curve+[(4.9, 6.9)]
    m.prism(house, ROOFTOP, 105.6, "b5b6ad", cap="c5c7c2")
    m.box(1.2, 1.2, ROOFTOP, 4.2, 6.0, 2.5, TAN, top=ROOF)
    m.box(-2.2, 12.4, ROOFTOP, 9.5, 3.2, 2.2, TAN, top=ROOF)
    m.box(-10.6, -4.4, WING, 7.4, 6.4, 3.0, BRICK, top="6d6c69")
    m.box(-5.0, -2.6, WING, 3.2, 4.6, 1.6, metal("8e979b"))
    m.box(3.2, -23.5, WING, 6.2, 3.4, 1.9, metal("a5abac"), pi/7.6)
    if m.detail:
        for j in range(3):
            u = (j-1)*1.95
            m.column(3.2+u*cos(pi/7.6), -23.5+u*sin(pi/7.6), WING+1.9, .78, .25, "5d6568", 10)
        for x, y in ((-1.2, 5.2), (1.4, 6.6), (11.2, -10.4), (8.4, -9.9)):
            m.box(x, y, ROOFTOP if y > -7 else WING, 1.7, 1.3, 1.2, metal("a5abac"))


def build(m):
    storefront(m)
    m.prism([(-18.09, 8.92), (-2.49, 8.92), (-2.49, -7.5), (14.32, -7.5), (14.34, RECESS-.05),
             (-18.09, RECESS-.05)], GROUND, SHOP, BRICK, cap=False)
    walls = m.walls(FRONT)
    for i, w in enumerate(walls):
        w.panel(w.length/2, SHOP, w.length, ROOFTOP-SHOP if i not in (6,) else EAVE+3.2-SHOP,
                STONE if 4 <= i <= 8 else BRICK, 0)
    m.cap(FRONT, ROOFTOP-.6, ROOF)
    for ring in (ANN, ALLEY):
        m.prism(ring, GROUND, WING, BRICK, cap=ROOF)
    for i in (4, 8):
        end_pier(m, walls[i])
        s = walls[i].length/2
        walls[i].box(s, LOFT-.1, walls[i].length+.2, .6, .55, TRIM, .3)
        walls[i].box(s, SHAFT-.55, walls[i].length+.3, 1.0, .6, TRIM, .5)
    middle(m, walls[6])
    walls[6].box(walls[6].length/2, LOFT-.1, walls[6].length, .6, .9, TRIM, .3)
    walls[6].box(walls[6].length/2, SHAFT-.55, walls[6].length, 1.0, .6, TRIM, .5)
    for x, y in TOWERS:
        tower(m, x, y)

    # Party walls start above the lower neighbours. Their openings are plain.
    west = walls[9]
    grid(m, west, (2.0, 6.6, 11.2), 9, 26, sill=SHADE)
    for s in (1.6, 3.2, 5.9, 7.5, 10.2, 11.8):
        pane(m, west, s, EAVE+.9, .95, 1.6)
    grid(m, walls[0], (2.2, 5.6, 9.4, 13.0), 8, 26, 1.7, court=True)
    court = m.wall((-2.49, 8.92), (-2.49, 1.06))
    grid(m, court, (2.0, 5.8), 8, 26, 1.7, court=True)
    south = m.wall((-2.49, 1.06), (-18.10, 1.05))
    grid(m, south, (2.6, 6.2, 9.8, 13.2), 8, 25, 1.7, court=True)
    ann = m.walls(ANN)
    ann_street(m, ann[2])
    grid(m, ann[1], (1.9,), 12, 25)
    grid(m, ann[3], (1.7, 4.5), 7, 25)
    grid(m, ann[5], (1.7, 4.7, 7.7), 7, 25)
    alley = m.walls(ALLEY)
    grid(m, alley[1], (2.4, 5.0, 7.6), 8, 25, court=True)
    grid(m, alley[6], (1.7, 4.6, 7.5, 10.4, 13.3), 3, 25, 1.2, 1.9, SHADE)
    grid(m, alley[7], (2.4, 8.4, 11.2), 11, 25)
    struts(m, (-17.7, 1.06), (-17.7, 8.92), 16.5, 10.9, 1.25)
    struts(m, (-1.7, -13.2), (-1.7, -20.2), 16.5, 10.9, 0)
    roofscape(m)
