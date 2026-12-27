"""44 Wall Street: a brick office block with a stone base and stepped, arched crown.

Local +y runs along William Street towards Pine. Wall Street is the short south end.
"""
from art import ashlar, brick, glass, metal, room_window, warm

PLACE = dict(name="44 Wall Street", at=[-74.0093891, 40.7067926], angle=-34.434,
             group="tower", view=[0, 3, 62, 18.6, 45, -122], anchor=[0, 0, 107],
             detail=80, replace=[[0, 0, 8, 8]])

BRICK = brick("96604f")
STONE = ashlar("d9ccb5")
TRIM = "e3d8c4"
SHADE = "b3a58d"
ROOF = "c9c3b6"
DECK = "a99678"
SASH = "3d3b38"
METAL = metal("aeb5b5")
PANES = ("4b5b64", "435159", "56666d")
DARK = glass("37444b")

# Exact city outline, south-west corner first.
SITE = [(-10.69, -29.54), (9.8, -31.09), (11.79, -31.24), (11.85, 8.8), (11.89, 28.59),
        (-1.55, 29.45), (-12.97, 30.19), (-12.13, 7.99), (-11.39, -11.31)]
FLOOR = 3.72
BRICK_Z = 15.9          # top of the stone base
MAIN = 64.4             # roof of the street wall, inside its parapet


def west(y):
    """The party wall shared with 40 Wall Street."""
    return -11.83 - .0386*y


def tier(points):
    """Register the roof survey to the footprint. None stands for the party wall."""
    out = []
    for x, y in points:
        y += .68
        out.append((west(y) if x is None else x-.55, y))
    return out


FIRST = tier([(9.12, -26.9), (9.1, 24.18), (8.09, 25.54), (-6.31, 25.98), (-6.27, 24.71),
              (None, 24.69), (None, -22.95), (-6.5, -23.26), (-6.5, -26.4), (-5.2, -27.65),
              (7.7, -28.4)])
SECOND = tier([(7.96, -26.23), (8.35, 21.63), (6.44, 24.18), (-4.76, 24.61), (-4.81, 22.91),
               (None, 23.06), (None, 10.1), (-8.44, 10.19), (-8.72, -5.31), (None, -5.24),
               (None, -22.22), (-4.81, -22.63), (-5.03, -25.29), (-3.98, -26.38), (6.83, -27.23)])
THIRD = tier([(6.36, -25.21), (7.24, 22.69), (-4.81, 22.91), (-4.83, 20.4), (None, 20.48),
              (None, 10.1), (-8.44, 10.19), (-8.72, -5.31), (None, -5.24), (None, -18.01),
              (-3.45, -18.75), (-3.29, -24.4), (-2.58, -24.89), (5.88, -25.61)])
CROWN = tier([(5.21, -24.1), (5.06, 21.11), (-1.54, 21.13), (-1.55, 19.16), (None, 19.89),
              (None, 10.1), (-8.42, 10.19), (-8.9, -17.1), (-2.55, -17.52), (-2.35, -23.45)])
UPPER = tier([(5.21, -24.1), (5.16, -9.43), (-1.53, -9.4), (-1.87, -.61), (-1.11, 9),
              (-1.12, 14), (-8.42, 13.69), (-8.9, -17.1), (-2.55, -17.52), (-2.35, -23.45)])

PINE = [3.55, 5.8, 9.3, 11.1, 12.9, 16.5, 18.7, 22.6]
WALL = [3.45, 5.6, 9.45, 11.25, 13.05, 16.9, 19.05]
WILLIAM = ([3.5, 5.75] + [9.3+7.4*k+1.8*j for k in range(6) for j in range(3)]
           + [54.05, 56.3])


def sash_window(m, w, s, z, width=1.4, height=2.1):
    pane = room_window(PANES[round(s*7+z*3) % 3], *w.pt(s, z))
    w.panel(s, z, width, height, pane, .07)
    if m.detail:
        w.panel(s, z+height*.5, width, .1, SASH, .1)
        w.panel(s, z-.2, width+.26, .2, TRIM, .13)


def band(m, w, z, height, depth, tint=TRIM):
    """A projecting stone course with a shadow line below."""
    w.box(w.length/2, z, w.length+depth*1.7, depth, height, tint, depth/2)
    if m.detail:
        w.panel(w.length/2, z-.16, w.length, .16, SHADE, .06)


def ball(m, x, y, z, r):
    """Ribbed stone dome standing on a drum at a terrace corner."""
    m.column(x, y, z, r, r*.6, STONE, 8 if m.detail else 5)
    n = 10 if m.detail else 5
    m.lathe(x, y, [(r*.92, z+r*.6), (r*.86, z+r*1.15), (r*.5, z+r*1.6), (0, z+r*1.8)], TRIM, n)


def base(m, w, columns, groups, door=None):
    """Tall shopfronts, one office floor and two stone courses."""
    for i, (a, b) in enumerate(groups):
        s, width = (a+b)/2, b-a+1.75
        entry = i == door
        w.panel(s, .15 if entry else .75, width, 8.9 if entry else 8.2, DARK, .07)
        # A few lamps behind the glass, separated by dark panes.
        n = max(1, round(width/1.9))
        for j in range(n):
            if entry or (i*5+j*3+n) % 7 == 1:
                w.panel(s+(j+.5-n/2)*width/n, .95, width/n-.36, 2.8, warm("7a6248"), .11)
        if entry:
            for side in (-1, 1):
                w.box(s+side*(width/2+.45), -2, .8, .5, 11.4, TRIM, .25)
            w.box(s, 9.05, width+2.4, .85, .75, TRIM, .4)
        if m.detail:
            for j in range(1, n):
                w.panel(s+(j-n/2)*width/n, .75, .15, 8.2, SASH, .15)
            for z in (4.05, 6.6):
                w.panel(s, z, width, .22, SASH, .17)
    for s in columns:
        sash_window(m, w, s, 12.0, 1.55, 2.6)
    band(m, w, 10.35, .75, .4)
    band(m, w, 15.2, .8, .6)
    if m.detail:
        for z in (2.6, 4.4, 6.2, 8, 9.7):
            for a, b in zip([0]+[q+.88 for _, q in groups], [p-.88 for p, _ in groups]+[w.length]):
                if b-a > .3:
                    w.panel((a+b)/2, z, b-a, .06, SHADE, .035)


def street(m, w, columns, groups, door=None):
    base(m, w, columns, groups, door)
    for k in range(13):
        z = BRICK_Z+k*FLOOR+.95+(.45 if k > 10 else 0)
        for s in columns:
            sash_window(m, w, s, z, height=1.85 if k == 12 else 2.1)
    band(m, w, 56.75, .85, .25)
    band(m, w, 60.75, .75, .75)
    if m.detail:
        # Shallow corbels carry the upper course.
        n = round(w.length/1.25)
        for i in range(n):
            s = (i+.5)*w.length/n
            w.panel(s, 59.95, .42, .64, TRIM, .2)
    w.panel(w.length/2, 59.85, w.length, .9, STONE, .05)


def spread(length, margin, groups, pitch=1.75):
    """Centre each room group within an equal pilaster bay."""
    step = (length-2*margin)/len(groups)
    return [margin+step*(i+.5)+(j-(n-1)/2)*pitch for i, n in enumerate(groups) for j in range(n)]


def pilasters(m, w, groups, margin=1.35):
    """Four floors: a low brick course, then three between stone piers."""
    for k in range(4):
        z = MAIN+1.2+k*3.72
        for s in spread(w.length, margin, groups):
            sash_window(m, w, s, z, 1.25, 1.95)
    step = (w.length-2*margin)/len(groups)
    for i in range(len(groups)+1):
        end = i in (0, len(groups))
        s = margin+i*step + (-.62 if i == 0 else .62 if end else 0)
        w.box(s, 68.5, 1.35 if end else .85, .36, 10.8, STONE, .18)
    band(m, w, 67.85, .65, .5)


def arched(m, w, s, z, width, height):
    n = 10 if m.detail else 5
    w.arch(s, z-.1, width+.9, height+.55, TRIM, .09, n)
    w.arch(s, z, width, height, DARK, .16, n)
    spring = z+height-width/2
    # One half of an occasional tall room is lit.
    pane = room_window(PANES[0], *w.pt(s, z))
    w.panel(s-width/4, z+.2, width/2-.25, spring-z-.4, pane, .2)
    if m.detail:
        for x in (-width/4, 0, width/4):
            w.panel(s+x, z, .1, spring-z+width*.36, SASH, .24)
        for q in (z+(spring-z)*.5, spring):
            w.panel(s, q, width, .12, SASH, .25)


def parapet(m, ring, sides, z, height, tint, width=.45):
    for i, w in enumerate(m.walls(ring)):
        if i in sides:
            w.box(w.length/2, z, w.length, width, height, tint, -width/2)


def cooling(m):
    """Two fan cells on the main roof beside William Street."""
    x, y, z = 1.35, 4.9, 96.7
    m.box(x, y, z, 5.4, 8.2, 2.9, METAL, top="6b7474", bottom=False)
    for dy in (-2, 2):
        m.column(x, y+dy, z+2.9, 1.65, .5, METAL, 14 if m.detail else 8, cap="3c4648")
        if m.detail:
            for a, b in ((1.4, 0), (0, 1.4)):
                m.beam((x-a, y+dy-b, z+3.46), (x+a, y+dy+b, z+3.46), .09, "cfd3cf", 4)
            m.column(x, y+dy, z+3.42, .36, .16, "cfd3cf", 8)
    if m.detail:
        for w in m.walls([(x-2.7, y-4.1), (x+2.7, y-4.1), (x+2.7, y+4.1), (x-2.7, y+4.1)]):
            for j in range(4):
                w.panel(w.length/2, z+.45+j*.6, w.length-.4, .17, "707b7d", .05)


def crown(m):
    m.prism(FIRST, MAIN, 80.5, BRICK, ROOF)
    walls = m.walls(FIRST)
    pilasters(m, walls[0], [1, 3, 3, 3, 3, 3, 3, 1])
    pilasters(m, walls[2], [1, 3, 1])
    pilasters(m, walls[9], [1, 3, 1])
    for i in (1, 8, 10):     # canted stone corners
        w = walls[i]
        w.panel(w.length/2, 68.5, w.length, 10.8, STONE, .06)
    for i, columns in ((4, (1.7, 3.6)), (6, (1.6, 3.3))):
        for k in range(4):
            for s in columns:
                sash_window(m, walls[i], s, MAIN+1.2+k*3.72, 1.25, 1.95)
    for i, w in enumerate(walls):
        if i != 5:
            band(m, w, 79.3, 1.2, .55)
    for ring, z, top, party in ((SECOND, 80.5, 84.5, (5, 9)), (THIRD, 84.5, 88.1, (4, 8))):
        m.prism(ring, z, top, BRICK, ROOF)
        for i, w in enumerate(m.walls(ring)):
            if i in party:
                continue
            band(m, w, top-.55, .55, .35)
            if w.length > 3:
                n = max(1, round(w.length/2.7))
                for j in range(n):
                    sash_window(m, w, (j+.5)*w.length/n, z+1.0, 1.2, 1.75)
    # Raised floor of the narrow light court beside 40 Wall Street.
    m.prism(tier([(-8.72, -5.31), (-8.44, 10.19), (None, 10.1), (None, -5.24)]),
            80.5, 81.8, ROOF)
    m.prism(CROWN, 88.1, 96.7, BRICK, DECK)
    faces = m.walls(CROWN)
    # Stone end pavilions with a single great window, linked by brick arcades.
    for i in (1, 9):
        w = faces[i]
        w.panel(w.length/2, 88.1, w.length, 8.6, STONE, .05)
        arched(m, w, w.length/2, 89.1, 3.3, 5.9)
        for s in (.5, w.length-.5):
            w.box(s, 88.1, 1, .36, 8.6, TRIM, .18)
    w = faces[0]
    for a, b in ((0, 6.6), (w.length-6.6, w.length)):
        w.panel((a+b)/2, 88.1, 6.6, 8.6, STONE, .05)
        arched(m, w, (a+b)/2, 89.1, 3.3, 5.9)
        for s in (a+.5, b-.5):
            w.box(s, 88.1, 1, .36, 8.6, TRIM, .18)
    for j in range(7):
        arched(m, w, 6.6+(j+.5)*(w.length-13.2)/7, 89.1, 2.7, 5.4)
    for j in range(3):
        arched(m, faces[3], 1.8+j*3.35, 89.1, 2.35, 5.2)
    arched(m, faces[7], faces[7].length/2, 89.1, 2.7, 5.4)
    for i in (0, 1, 2, 3, 7, 8, 9):
        band(m, faces[i], 95.75, .95, .6)
    parapet(m, CROWN, (0, 1, 2, 3), 96.7, .75, STONE)
    m.prism(UPPER, 96.7, 99.5, BRICK, ROOF)
    for i, w in enumerate(m.walls(UPPER)):
        if w.length > 2:
            band(m, w, 99.0, .5, .25)
    m.prism(tier([(-7.99, 13.7), (-7.99, 19.59), (None, 19.89), (None, 12.8)]),
            96.7, 99.7, BRICK, ROOF)


def rooftop(m):
    cooling(m)
    for ring, top in ((tier([(-1.07, 5.62), (-1.12, 14), (-6.01, 13.83), (-5.69, 5.41)]), 105.9),
                      (tier([(-1.53, -9.6), (-1.61, -7.18), (-8.39, -6.9), (-8.25, -9.54)]), 105.1)):
        m.prism(ring, 99.5, top, brick("b59c83"), "ddd8cd")
        for w in m.walls(ring):
            w.panel(w.length/2, top-.4, w.length, .4, TRIM, .05)
    if m.detail:
        m.box(-3.6, -13.2, 99.5, 3.2, 2.4, 1.7, METAL, bottom=False)
        m.box(-6.2, .8, 99.5, 1.8, 3, 1.3, METAL, bottom=False)
        for y in (-14.0, -13.2, -12.4):
            m.box(-3.6, y, 101.2, 2.6, .3, .35, "7c8585", bottom=False)
        m.box(-5, -20.2+2.8, 99.5, 1.5, 1.5, .8, "8b9292", bottom=False)
        m.box(-9.6, 16.8, 99.7, 1.3, 1.6, .9, METAL, bottom=False)


def build(m):
    m.prism(SITE, -3.5, BRICK_Z, STONE, cap=False)
    m.prism(SITE, BRICK_Z, MAIN, BRICK, ROOF)
    corner = [SITE[0], SITE[2], SITE[4], SITE[6]]
    south, east, north = [m.wall(corner[i], corner[i+1]) for i in range(3)]
    street(m, south, WALL, [(3.45, 5.6), (9.45, 13.05), (16.9, 19.05)], 1)
    street(m, east, WILLIAM, [(3.5, 5.75)]+[(9.3+7.4*k, 12.9+7.4*k) for k in range(6)]
           + [(54.05, 56.3)])
    street(m, north, PINE, [(3.55, 5.8), (9.3, 12.9), (16.5, 18.7), (22.0, 23.2)], 1)
    parapet(m, corner, (0, 1, 2), MAIN, .7, TRIM)
    for x, y in ((10.5, 27.3), (-9.5, 28.6), (10.4, -29.7), (-9.2, -28.3)):
        ball(m, x, y, MAIN+.4, 1.05)
    crown(m)
    for x, y in ((7.6, 25.0), (-6.0, 25.6), (7.6, -26.6), (-6.2, -26.0)):
        ball(m, x, y, 80.5, .72)
    for x, y in ((3.9, 21.2), (-1.5, 21.2), (4.0, -22.8), (-2.3, -22.2)):
        ball(m, x, y, 96.7 if y > 0 else 99.5, .55)
    rooftop(m)
