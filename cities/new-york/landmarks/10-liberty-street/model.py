"""10 Liberty Street, a rose brick apartment tower with chamfered corner bays."""
from math import cos, hypot, pi, sin
from art import brick, edges, glass, lit, metal, room_window, warm

PLACE = dict(name="10 Liberty Street", at=[-74.0081539, 40.7074004], angle=-40.17,
             group="tower", order=100, detail=84, view=[0, 0, 86, 17.95, 52, -165],
             anchor=[-1, -2, 155], replace=[[-.6, .6, 8, 8]])

# City survey outlines, counterclockwise. +X follows Liberty Street southeast.
SITE = [(-4.23, 10.77), (-7.65, 10.77), (-8.64, 11.5), (-18.9, 11.5), (-19.8, 10.7),
        (-18.21, -12.06), (-17.42, -12.77), (-13.96, -12.39), (-13.96, -13.05),
        (-11.65, -13.04), (-10.97, -13.39), (-3.21, -13.39), (-2.63, -13.04), (1.85, -13.04),
        (1.85, -12.33), (3.4, -12.33), (3.4, -13.04), (7.88, -13.04), (8.85, -12.33),
        (8.85, -11.4), (9.9, -13.04), (12.24, -13.04), (12.83, -12.33), (12.83, -9.04),
        (14.7, -9.04), (15.46, -8.58), (15.46, -6.81), (16.02, -6.14), (16.02, -2.69),
        (15.46, -1.98), (13.87, -1.98), (13.87, .69), (23.42, .69), (23.42, 11.5),
        (7.72, 11.5), (6.94, 10.77), (2.9, 10.77), (2.9, 11.27), (-4.23, 11.27)]
# The survey gives the outer Liberty wing the shoulder height. Lidar returns and
# five years of aerial photos put it level with the William Street podium.
EAST = [(13.87, .69), (13.87, 8.1), (13.2, 8.75), (11.4, 8.75), (10.6, 7.9), (9.35, 7.7), (8.98, 8.8)]
TOWER = SITE[8:31] + EAST + [(3.52, 8.8), (2.32, 7.71), (1.16, 8.8),
                 (-15.9, 8.8), (-16.43, 8.4), (-16.26, -2.74),
                 (-15.25, -3.45), (-14.87, -12.04), (-14.5, -12.39), (-13.96, -12.39)]
MAIN = [(-11.97, -12.37), (-10.97, -13.39)] + SITE[11:19] + [(8.85, -9.04)] + SITE[24:31] + [
        (13.87, -1.65), (9.38, -1.65), (9.35, 7.7), (8.98, 8.8), (3.52, 8.8), (2.32, 7.71),
        (1.16, 8.8), (-10.58, 8.8), (-11.6, 8.04), (-11.6, .62), (-15.0, .62), (-16.31, -.13),
        (-16.26, -2.74), (-15.25, -3.45), (-15.14, -5.98), (-14.09, -6.96), (-11.97, -6.96)]
CROWN = [(1.64, 3.29), (-3.95, 3.31), (-4.59, 2.61), (-5.39, 3.57), (-9.39, 3.55), (-10.16, 2.73),
         (-10.06, .86), (-9.65, .47), (-10.08, .02), (-10.06, -4.38), (-9.6, -4.72),
         (-10.16, -5.12), (-10.13, -7.87), (-5.65, -7.85), (-4.87, -7.03), (-4.34, -7.65),
         (1.29, -7.64), (2.05, -7.0), (2.91, -7.82), (7.08, -7.82), (7.63, -7.11), (7.68, 2.42),
         (7.09, 3.31), (3.46, 3.35), (2.6, 2.63), (2.11, 2.62)]
WELL = [(-5.65, 2.61), (-8.41, 2.49), (-9.13, 1.31), (-9.18, -5.6), (-8.29, -7.05), (-5.84, -7.04),
        (-5.2, -6.25), (-4.31, -6.24), (-3.64, -7.22), (1.19, -7.23), (1.8, -6.31), (2.55, -6.33),
        (3.5, -7.25), (6.16, -7.21), (7.1, -6.58), (6.83, 1.21), (5.71, 2.72), (3.27, 2.7),
        (2.42, 1.58), (1.11, 2.84), (-3.81, 2.86), (-4.65, 1.82)]
PODIUM = [(-8.2, 8.8), (-8.64, 11.5)] + SITE[3:8]
PODIUM_CAP = PODIUM + [(-14.5, -12.39), (-14.87, -12.04), (-15.25, -3.45),
                       (-16.26, -2.74), (-16.43, 8.4), (-15.9, 8.8)]
WING = SITE[31:36] + [(6.5, 10.77), (6.5, 8.8)]
WING_CAP = WING + EAST[:0:-1]
ENTRY_CAP = [(6.5, 8.8), (6.5, 10.77), (2.9, 10.77), (2.9, 11.27), (-4.23, 11.27), (-4.23, 10.77),
             (-7.65, 10.77), (-8.3, 11.25), (-8.2, 8.8), (1.16, 8.8), (2.32, 7.71), (3.52, 8.8)]
# The four lower shoulders. Each path follows the exposed parapet.
SHOULDERS = [
    ([(13.87, -1.65)] + EAST[1:6], [(9.38, -1.65)]),
    ([(8.85, -11.4), (9.9, -13.04), (12.24, -13.04), (12.83, -12.33), (12.83, -9.04)], [(8.85, -9.04)]),
    ([(-10.58, 8.8), (-15.9, 8.8), (-16.43, 8.4), (-16.31, -.13)],
     [(-15.0, .62), (-11.6, .62), (-11.6, 8.04)]),
    ([(-15.14, -5.98), (-14.87, -12.04), (-14.5, -12.39), (-13.96, -12.39), (-13.96, -13.05),
      (-11.65, -13.04), (-10.97, -13.39)], [(-11.97, -12.37), (-11.97, -6.96), (-14.09, -6.96)])]

BASE, PITCH, FLOORS = 9.5, 3.1, 42
ENTRY = 7.9
DECK, SHOULDER, ROOF, TOP = 137.5, 138.3, 142.9, 154.9
ROSE = brick("cf917e")
ROSE_FAR = brick("d49e8d")
STONE = "e2d3b9"
JOINT = "ad9b81"
BELT = "ddd3c6"
BRONZE = metal("40382f")
GILT = metal("a98343")
VERDIGRIS = metal("5d7a6d")
GRANITE = "574541"
GRILLE = "7c4238"
PANES = ("3c4a50", "46545a", "34414a", "4d5750")


def inside(p, ring):
    odd = False
    for (a, b), (c, d) in edges(ring):
        if (b > p[1]) != (d > p[1]) and p[0] < (c-a)*(p[1]-b)/(d-b)+a:
            odd = not odd
    return odd


def openings(m, ring):
    """Window spans on each wall. Glass turns the convex chamfered corners."""
    walls = m.walls(ring)
    n = len(walls)
    turn = [sin(walls[i].angle-walls[i-1].angle) for i in range(n)]
    cut = []
    for i, w in enumerate(walls):
        slant = abs(sin(2*w.angle)) > .42
        x, y = w.xy(w.length/2)
        notch = y > 7 and (1 < x < 3.6 or 9 < x < 11.4)
        cut.append(slant and w.length > .6 and not notch and (turn[i] > .1 or turn[(i+1) % n] > .1))
    found, room = [], 0
    for i, w in enumerate(walls):
        a, b = cut[i-1] and turn[i] > .1, cut[(i+1) % n] and turn[(i+1) % n] > .1
        size = w.length
        if cut[i]:
            found.append((i, w, .06, size-.06, True))
        elif size > 1.7:
            if a and b and size < 4.8:
                found.append((i, w, .06, size-.06, False))
                continue
            left, right = (2.25 if a and size > 3 else 0), (2.25 if b and size > 3 else 0)
            if left:
                found.append((i, w, .06, left, False))
            if right:
                found.append((i, w, size-right, size-.06, False))
            gap = size-left-right
            count = int((gap-.5)/3.1) or int(gap > 1.6)
            width = min(2.15, gap/count-1.05) if count else 0
            for j in range(count):
                s = left+gap*(j+.5)/count
                found.append((i, w, s-width/2, s+width/2, False))
    # A corner room shares its light across the chamfer and both flanking panes.
    group = list(range(len(found)))
    for p, (i, w, a, b, _) in enumerate(found):
        for q, (j, v, c, d, _) in enumerate(found):
            if j == (i+1) % n and w.length-b < .1 and c < .1:
                old, new = group[q], group[p]
                group = [new if g == old else g for g in group]
    return walls, [(*o, found[g][1].xy((found[g][2]+found[g][3])/2)) for o, g in zip(found, group)]


def facade(m, ring, first, last):
    walls, spans = openings(m, ring)
    if not m.detail:
        spans = [o for o in spans if o[3]-o[2] > .8]
    used = {i for i, *_ in spans}

    def hidden(w, s, z):
        p = w.xy(s, .3)
        return z < 20.6 and (inside(p, PODIUM_CAP) or inside(p, WING_CAP))

    if not m.detail:
        for i, w, a, b, _, _ in spans:
            low = 20.6 if hidden(w, (a+b)/2, 12) else BASE+first*PITCH+.8
            w.panel((a+b)/2, low, b-a, BASE+last*PITCH-.5-low, glass(PANES[i % 4]), .04)
    for k in range(first, last):
        z = BASE+k*PITCH
        for i, w in enumerate(walls):
            if hidden(w, w.length/2, z+1):
                continue
            if m.detail:
                w.panel(w.length/2, z+2.62, w.length+.08, .25, BELT, .1)
            elif i in used and k > first:
                w.panel(w.length/2, z-.5, w.length, 1.35, ROSE_FAR, .16)
        for p, (i, w, a, b, corner, home) in enumerate(spans):
            s, width = (a+b)/2, b-a
            if hidden(w, s, z+1):
                continue
            paint = room_window(PANES[(p*3+k*7+k//3) % 4], *home, z)
            if m.detail:
                w.panel(s, z+.85, width, 1.77, paint, .035)
                if width > 1.5:
                    for t in (.38, .69) if width > 2.5 else (.4,):
                        w.panel(a+width*t, z+.85, .09, 1.77, BRONZE, .06)
                elif not corner:
                    w.panel(s, z+.85, .08, 1.77, BRONZE, .06)
                if corner:
                    for t in (a, b):
                        w.panel(t, z+.85, .1, 1.77, BRONZE, .06)
                else:
                    w.panel(s, z+.38, min(.95, width*.7), .3, GRILLE, .04)
            elif paint.kind == 67:
                w.panel(s, z+.87, width, 1.7, paint, .22)


def rim(m, path, low, high, tint, cap, closed=False, depth=.38):
    """An outside parapet face, stone coping and the face seen from the terrace."""
    n = len(path)
    inner = []
    for i, p in enumerate(path):
        before = path[i-1] if i or closed else None
        after = path[(i+1) % n] if i < n-1 or closed else None
        normals = []
        for a, b in ((before, p), (p, after)):
            if a and b:
                d = hypot(b[0]-a[0], b[1]-a[1])
                normals.append(((a[1]-b[1])/d, (b[0]-a[0])/d))
        u, v = normals[0], normals[-1]
        k = depth/max(.45, 1+u[0]*v[0]+u[1]*v[1])
        inner.append((p[0]+(u[0]+v[0])*k, p[1]+(u[1]+v[1])*k))
    for i in range(n if closed else n-1):
        a, b, c, d = path[i], path[(i+1) % n], inner[(i+1) % n], inner[i]
        m.quad((*a, low), (*b, low), (*b, high), (*a, high), tint)
        m.quad((*a, high), (*b, high), (*c, high), (*d, high), cap)
        m.quad((*c, low), (*d, low), (*d, high), (*c, high), tint)
        if m.detail:
            w = m.wall(a, b)
            w.panel(w.length/2, high-.34, w.length+.05, .34, cap, .07)


def street(m):
    """Two limestone storeys, tall shop windows and the arched Liberty entrance."""
    m.prism(SITE, 0, BASE, STONE, cap=False)
    m.cap(ENTRY_CAP, ENTRY, "9b9286")
    for i, w in enumerate(m.walls(SITE)):
        portal = i == len(SITE)-1 or (w.length > 7 and abs(w.xy(w.length/2)[1]-11.27) < .02)
        w.box(w.length/2, 8.72, w.length+.3, .34, .4, STONE, .16)
        if m.detail:
            w.box(w.length/2, 9.12, w.length+.5, .5, .38, STONE, .24)
            w.panel(w.length/2, 0, w.length+.05, .85, GRANITE, .06)
            if w.length > 1.4:
                for z in (1.75, 2.65, 3.55, 4.45, 5.35, 6.25, 7.15, 8.05):
                    w.panel(w.length/2, z, w.length, .07, JOINT, .03)
        if w.length < 1.8 or portal:
            continue
        count = max(1, round(w.length/3.6))
        width = min(2.35, w.length/count*.68)
        for j in range(count):
            s = w.length*(j+.5)/count
            x, y = w.xy(s)
            cedar = y < -12.9 and w.length > 4
            shop = warm("5d564b") if (i*3+j) % 4 == 1 or cedar else glass("35454a")
            w.panel(s, 1.02, width, 6.1, shop, .11)
            if m.detail:
                w.panel(s, .9, width+.24, 6.35, GILT if y > 9 else BRONZE, .08)
                w.panel(s, 5.25, width, .12, BRONZE, .14)
                w.panel(s, 1.02, .1, 6.1, BRONZE, .14)
                if cedar:
                    stripes = 7
                    span = width+.5
                    for q in range(stripes):
                        u, v = s-span/2+span*q/stripes, s-span/2+span*(q+1)/stripes
                        m.quad(w.pt(u, 3.65, 1.5), w.pt(v, 3.65, 1.5), w.pt(v, 4.55, .15),
                               w.pt(u, 4.55, .15), "6d706e" if q % 2 else "ded9cc")
    door = m.wall((2.9, 11.27), (-4.23, 11.27))
    mid = door.length/2
    door.arch(mid, 0, 4.3, 7.75, GILT, .1, 14)
    door.arch(mid, .1, 3.95, 7.45, warm("5b5347"), .14, 14)
    door.box(mid, 8.72, door.length+.5, .6, .95, STONE, .3)
    if not m.detail:
        return
    for s in (-.72, .72):
        door.panel(mid+s, .1, .11, 6.75, GILT, .18)
    for z in (2.9, 5.35):
        door.panel(mid, z, 3.9, .2, GILT, .19)
    for j in range(9):
        t = pi*(j+.5)/9
        a = (mid+2.25*cos(t), 5.6+2.25*sin(t))
        b = (mid+3.1*cos(t), 5.6+3.0*sin(t))
        m.beam(door.pt(a[0], a[1], .03), door.pt(b[0], b[1], .03), .045, JOINT, 3)
    for s in (-1, 1):
        x = -.67+s*3.5
        m.box(x, 12.35, 0, 1.0, 1.0, .85, GRANITE)
        m.box(x, 12.35, .85, .9, .9, 1.95, STONE)
        m.box(x, 12.35, 2.8, 1.08, 1.08, .2, STONE)
        m.column(x, 12.35, 3, .2, .35, VERDIGRIS, 6, .1)
        m.column(x, 12.35, 3.35, .2, .62, lit("ffd59a"), 6, .33)
        m.column(x, 12.35, 3.97, .4, .4, VERDIGRIS, 6, .04)
        m.light(x, 12.35, 3.7, 6, "ffc58a")
        m.box(x+s*2.35, 12.1, 0, 3.6, .8, .55, GRANITE)
        m.box(x+s*2.35, 12.1, .55, 3.4, .6, .5, "5e7650")


def podium(m, path, plan, windows):
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w.panel(w.length/2, BASE, w.length, 20.6-1.0-BASE, ROSE, 0)
        if w.length < 3 or not windows(w.xy(w.length/2)):
            continue
        count = round(w.length/3.25)
        for j in range(count):
            s = w.length*(j+.5)/count
            for z, h in ((10.15, 1.75), (13.35, 4.6)):
                if m.detail:
                    w.panel(s, z-.22, 2.02, h+.5, STONE, .05)
                w.panel(s, z, 1.55, h, room_window(PANES[j % 4], *w.xy(s), z), .1)
                if m.detail:
                    w.panel(s, z, .09, h, BRONZE, .13)
        for z in ((12.45, 18.75) if m.detail else (18.75,)):
            w.box(w.length/2, z, w.length+.2, .26, .4, STONE, .1)
    m.cap(plan, 19.6, "a1968a")
    rim(m, path, 19.6, 20.6, ROSE, STONE)


def terraces(m):
    if m.detail:
        for y in (-8, -4.2, 2.4, 6.4):
            m.box(-17.75-.07*(y+12), y, 19.6, .75, 2.9, .95, "647a50")
        for x in (-16.5, -12.4):
            m.box(x, 10.55, 19.6, 2.9, .75, .95, "647a50")


def rooftop(m):
    tile = "c4a994"
    for path, back in SHOULDERS:
        m.cap(path+back, DECK, "b0a08f")
        rim(m, path, DECK, SHOULDER, ROSE, STONE)
    m.sides(MAIN, DECK, MAIN, ROOF-1, ROSE)
    m.cap(MAIN, ROOF-1, tile)
    rim(m, MAIN, ROOF-1, ROOF, ROSE, STONE, True)
    # Brick screen around the open mechanical well.
    m.sides(CROWN, ROOF-1, CROWN, TOP, ROSE)
    m.sides(WELL[::-1], 150, WELL[::-1], TOP, ROSE)
    m.cap(CROWN, TOP, STONE, [WELL[::-1]])
    m.cap(WELL, 150, "77716b")
    if m.detail:
        for w in m.walls(CROWN):
            w.panel(w.length/2, TOP-.42, w.length+.05, .42, STONE, .07)
            w.panel(w.length/2, 150.2, w.length+.04, .28, BELT, .07)
        for x in (-7.8, -1.6, 4.9):
            m.box(x, -8.55, ROOF-1, 2.5, .85, 1.05, "68784f")
    # Major equipment is retained in both views, below the screen crest.
    n = 20 if m.detail else 10
    m.column(-.7, -2.4, 150, 3.05, 3.3, "7b685a", n, cap=False)
    m.column(-.7, -2.4, 153.3, 3.2, .75, "68605a", n, .15)
    m.box(5.0, -4.2, 150, 2.4, 3.8, 2.6, metal("c9ccc6"))
    m.box(11.3, -6.9, ROOF-1, 1.9, 2.9, 1.9, metal("d2d2c9"))
    m.box(13.4, -4.6, ROOF-1, 2.1, 2.7, 1.5, metal("c5c6bd"))
    m.box(-13.6, 5.8, DECK, 2.5, 3.0, 2.0, metal("adb6b6"))
    if m.detail:
        m.column(5.0, -4.7, 152.6, .95, .22, "555c5d", 12)
        m.box(-6.7, -1.5, 150, 1.7, 1.7, 1.8, "b99b87")
        m.box(5.2, .3, 150, 1.2, 1.5, 1.5, metal("c4c8c4"))
        for y in (1.2, 5.6):
            m.box(11.7, y, DECK, 2.5, 2.9, .5, "5c5d5c")


def build(m):
    street(m)
    podium(m, PODIUM, PODIUM_CAP, lambda p: True)
    # The southeast sides meet a neighboring wall and light court.
    podium(m, WING, WING_CAP, lambda p: p[1] > 11)
    terraces(m)
    m.prism(TOWER, ENTRY, DECK, ROSE, cap=False)
    facade(m, TOWER, 0, FLOORS-1)
    facade(m, MAIN, FLOORS-1, FLOORS)
    rooftop(m)
