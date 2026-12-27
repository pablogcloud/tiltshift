"""Bush Terminal Piers Park. Two stone-banked walks on the old piers, the
esplanade that joins them around the tide ponds, and the detached breakwater.

Local x runs east and y north. Path and shore outlines are survey records.
The ground falls from 3.8 m at the anchor to the water, so helpers below take
heights above sea level and `up` converts them to the model's own zero.
"""
from math import cos, hypot, sin, tau
from art import lit, metal, pavement

# Terrain at the map's 128 m knots, metres above sea level.
STEP, X0, Y0 = 128, -203.39, -266.64
KNOTS = [[0, .5, 2.75, 4.25, 5.25, 5.5], [0, 2.25, 3.5, 2.75, 4.5, 5.5],
         [0, 3.5, 4.5, 1.75, 3, 4.5], [0, 0, 0, 0, 1.5, 3.75], [0, 0, 0, 0, 0, 2.5]]


def land(x, y):
    u, v = (x-X0)/STEP, (y-Y0)/STEP
    i, j = max(0, min(4, int(u))), max(0, min(3, int(v)))
    a, b = u-i, v-j
    p, q, r, s = KNOTS[j][i], KNOTS[j][i+1], KNOTS[j+1][i], KNOTS[j+1][i+1]
    return (1-a-b)*p+a*q+b*r if a+b <= 1 else (a+b-1)*s+(1-a)*r+(1-b)*q


BASE = land(0, 0)
def up(x, y, h): return (x, y, h-BASE)


ASPHALT = pavement("8f8c8a")
FRESH = "6d6c71"
CRACK = "65625f"
BED, WET, TOE = "bab7ae", "94938a", "656b5f"
STONES = ("dcdad3", "cbc9c3", "e6e3da", "b9b8b4", "d8c9b1")
DAMP = ("7d7e74", "8b8b82", "6d7265")
SAGE = metal("aab09f")
CAPRAIL = "dedbcd"
POLE = metal("a9b0b3")
SLAT = ("a58d72", "93795f")
IRON = "3f4543"
WOOD = "a8764f"
REED = ("dcc48f", "b3935f", "c7a86d")

# --- survey outlines -------------------------------------------------------
NORTH_L = [(47.3, 164.5), (114.3, 112.6), (141.9, 90.3), (213.1, 34.6)]
NORTH_R = [(43.5, 159.8), (111.8, 106.1), (139, 84.8), (199.8, 37.1), (212, 26.8)]
SEA_NE = [(53.1, 171.2), (118, 119.5), (146, 97.2), (215.4, 42)]
SEA_TIP = [(53.1, 171.2), (47.6, 172.7), (44.7, 171.8), (32.7, 161), (28.2, 153.8),
           (29.6, 150.6), (39.6, 143.8), (42.5, 143.6), (47, 146.5), (49.1, 146.1)]
COVE = [(49.1, 146.1), (122.8, 89.2)]
POND = [(148.4, 67.7), (202.5, 25.9)]
POND_EAST = [(202.5, 25.9), (179.4, -6), (175.1, -10.5), (165.7, -14.4)]
ISLAND = [(-12.6, 101.7), (-10.4, 97.3), (-8.1, 95.6), (-2.5, 95.6), (5.4, 103.3), (26, 127.7),
          (26.9, 130.9), (25.7, 132.5), (17.9, 137.3), (14.6, 134.9), (8.9, 125.3), (-7.6, 108.2)]
SOUTH = [(-125.9, -40.2), (-103, -58.3), (-72.8, -81.9), (-18.4, -122.1), (51.4, -177), (46.5, -167),
         (-31.6, -105.7), (-33.2, -101.8), (-37.3, -96.9), (-38.4, -98.3), (-39.7, -98.8), (-42.2, -98.1),
         (-52.3, -90.3), (-110.9, -43.8), (-114.6, -38.1), (-117.3, -30), (-118.8, -29.7),
         (-122.3, -32), (-126.5, -37.8)]
OUTER = [(-37.3, -96.9), (-40.9, -65.5), (-40.4, -51.2), (-37.4, -37), (-31.9, -23.1), (-22.8, -8.2),
         (-11.8, 4), (-5, 9.4), (2.3, 14), (18.9, 21.7), (32.4, 25), (42.8, 25.7), (57, 24.6), (68.9, 22.9),
         (80.8, 19.9), (92.6, 14), (101.7, 7.9), (111.3, -1.2), (119.9, -13.4), (126.8, -21), (134.4, -25.8),
         (139.3, -27.8), (149.5, -29.5), (159.9, -28.8), (167.9, -26.5), (173.8, -23.5), (177.9, -20.6)]
INNER = [(-33.2, -101.8), (-33.9, -88.5), (-36.7, -69.6), (-37.1, -62.3), (-36.1, -47.8), (-31.7, -31.7),
         (-28.9, -25.1), (-24.4, -16.9), (-19.5, -9.7), (-13.8, -3.2), (-7.4, 2.7), (-.3, 8), (11.3, 14.6),
         (19.6, 17.8), (31.6, 20.9), (43.9, 21.9), (56.7, 20.2), (74.7, 16.5), (85.2, 12.3), (97.5, 5),
         (107.4, -4.3), (129.5, -34), (139.7, -48.8)]
ISLE = [(143.5, -44.8), (154.6, -38.5), (161, -35.9), (161.8, -34.8), (160.3, -32.5), (147.3, -33.1),
        (135.3, -30.6), (134.4, -32.7)]
QUAY = [(213.7, 24.9), (218.5, 31), (225.9, 40.5), (229.5, 37.9), (184.6, -19.6), (175, -29), (145.2, -47.4)]
# The survey stops here. The walk continues beside the bulkhead to the north gate.
BULKHEAD = [(231.8, 51.6), (258.6, 85), (280, 113.2)]
REEDS = [(24, 23.5), (32.4, 25.6), (42.8, 26.3), (57, 25.2), (69, 23.5), (81, 20.5), (93, 14.6), (102.1, 8.5),
         (111.8, -.8), (120.4, -13), (127.2, -20.5), (134.7, -25.2), (139.4, -27.2), (149.5, -28.9), (159.9, -28.2),
         (167.7, -26), (173.4, -23), (169.5, -14.5), (165.7, -14.4), (156.5, -15.1), (149.3, -12), (146.4, -9.5),
         (127.2, 23), (111.4, 25.4), (105.7, 28.3), (103.2, 31), (104.5, 34), (111, 44), (108.5, 48.5), (103.6, 44.4), (98.4, 43.1), (74.8, 51.6),
         (66.2, 50.1), (45.1, 54.6), (30, 54.6)]


def noise(*k):
    """A repeatable value between 0 and 1."""
    v = 0
    for n in k:
        v = (v*1000003 ^ round(n*16)*73856093) & 0xffffffff
        v = ((v ^ v >> 15)*0x2c1b3c6d) & 0xffffffff
    return ((v ^ v >> 13) & 0xffff)/65536


def length(path): return sum(hypot(c-a, d-b) for (a, b), (c, d) in zip(path, path[1:]))


def at(path, t):
    """Point a fraction t of the way along a path."""
    left = t*length(path)
    for (a, b), (c, d) in zip(path, path[1:]):
        n = hypot(c-a, d-b)
        if left <= n+1e-6:
            return a+(c-a)*left/n, b+(d-b)*left/n
        left -= n
    return path[-1]


def heading(path, t):
    (a, b), (c, d) = at(path, max(0, t-.004)), at(path, min(1, t+.004))
    n = hypot(c-a, d-b)
    return (c-a)/n, (d-b)/n


GRID = .009               # stored precision, so repeated stones compress well
def snap(v): return round(v/GRID)*GRID


def cut_stone(k):
    turn, foot, head = noise(k, 3)*tau, [], []
    for i in range(4):
        a, r = turn+tau*i/4, 1.27+.5*(noise(k, i)-.4)
        foot.append((snap(r*cos(a)), snap(r*sin(a)), snap(-.35)))
        head.append((snap(.62*r*cos(a+.2)), snap(.62*r*sin(a+.2)), snap(.5+.5*noise(i, k))))
    return foot, head


ROCKS = [cut_stone(k) for k in range(7)]


def rock(m, x, y, h, tint):
    """One of a few angular blocks: four leaning sides and a tilted top."""
    foot, head = ROCKS[int(noise(x, y, 3)*7)]
    x, y, z = snap(x), snap(y), snap(h-BASE)
    foot, head = [[(x+a, y+b, z+c) for a, b, c in ring] for ring in (foot, head)]
    for i in range(4):
        j = (i+1) % 4
        m.quad(foot[i], foot[j], head[j], head[i], tint)
    m.quad(*head, tint)


def bank(m, crest, shore, top, drop=1.7, lip=.35, rise=.2, seed=0):
    """Stone slope from a walk down past the shoreline. `top` gives crest height."""
    n = max(2, round(length(shore)/(6 if m.detail else 16)))
    rows = []
    for i in range(n+1):
        t = i/n
        (a, b), (c, d) = at(crest, t), at(shore, t)
        w = hypot(c-a, d-b) or 1
        e, f = c+(c-a)/w*drop, d+(d-b)/w*drop
        j = (noise(i, seed)-.5)*.35
        edge = max(land(c, d)+lip, .62)+j
        g = .5
        p, q = a+(c-a)*g, b+(d-b)*g
        z = top(a, b)
        rows.append([(a, b, z), (p, q, max(z*.6+edge*.4+rise-j, land(p, q)+lip+rise-.2)), (c, d, edge), (e, f, -.35)])
    lift = 0 if m.detail else .3
    for r, s in zip(rows, rows[1:]):
        for k, tint in enumerate((BED, BED, TOE)):
            quad = [up(x, y, h+(lift if 0 < i < 3 else 0)) for (x, y, h), i in
                    ((r[k], k), (s[k], k), (s[k+1], k+1), (r[k+1], k+1))]
            (a, b, _), (c, d, _), (e, f, _) = quad[:3]
            if (c-a)*(f-b)-(d-b)*(e-a) < 0:
                quad.reverse()
            if not m.detail and k < 2:
                tint = STONES[(int(r[0][0])+k) % 3]
            m.quad(*quad, tint)
    if not m.detail:
        return
    span = length(shore)
    for lane, off in enumerate((.2, .55, .92)):
        count = int(span/3.1)
        for i in range(count):
            u = min(.999, (i+.5*(lane % 2)+.55*noise(i, lane, seed))/count)
            s = off+.12*(noise(lane, i, seed)-.5)
            k = u*n
            r, q = rows[int(k)], rows[min(n, int(k)+1)]
            f = k-int(k)
            g = min(1.999, s*2)
            a = [r[int(g)][c]+(q[int(g)][c]-r[int(g)][c])*f for c in range(3)]
            b = [r[int(g)+1][c]+(q[int(g)+1][c]-r[int(g)+1][c])*f for c in range(3)]
            x, y, h = [v+(w-v)*(g-int(g)) for v, w in zip(a, b)]
            pick = noise(x, y)
            tint = DAMP[int(pick*3)] if lane == 2 else STONES[int(pick**1.3*5)]
            rock(m, x, y, h, tint)


def lamp(m, x, y):
    """Straight pole with a shallow disc over the lens."""
    z = up(x, y, land(x, y))[2]
    n = 7 if m.detail else 3
    m.column(x, y, z, .11, 4.3, POLE, n, .08, cap=False)
    m.column(x, y, z+4.3, .2, .24, lit("ffe6ae"), n, .2, cap=False)
    m.column(x, y, z+4.54, .55, .13, POLE, 9 if m.detail else 4, .2)
    if m.detail:
        m.column(x, y, z, .2, .3, POLE, 7)
    m.light(x, y, z+4.35, 8.2, "ffc173", True)


def railing(m, path, gap=1.0):
    """Balustrade with a broad pale cap."""
    for (a, b), (c, d) in zip(path, path[1:]):
        n = hypot(c-a, d-b)
        parts = max(1, round(n/(6 if m.detail else 40)))
        ux, uy = (c-a)/n, (d-b)/n
        def p(s, h, o=0):
            x, y = a+ux*s-uy*o, b+uy*s+ux*o
            return up(x, y, land(x, y)+h)
        for i in range(parts):
            s, e = n*i/parts, n*(i+1)/parts
            for o, q in ((.14, 1), (-.14, -1)):
                m.quad(*[p(s, .98, o), p(e, .98, o), p(e, 1.1, o), p(s, 1.1, o)][::-q], CAPRAIL)
            m.quad(p(s, 1.1, -.14), p(e, 1.1, -.14), p(e, 1.1, .14), p(s, 1.1, .14), CAPRAIL)
            if not m.detail:
                continue
            x, y, z = p(s, 0)
            m.box(x, y, z, .09, .09, 1, SAGE, bottom=False, top=False)
            k = round((e-s)/gap)
            for j in range(1, k):
                t = s+(e-s)*j/k
                bar = [p(t-.035, .12), p(t+.035, .12), p(t+.035, .98), p(t-.035, .98)]
                m.quad(*bar, SAGE)
                m.quad(*bar[::-1], SAGE)


def fence(m, path, slats):
    """Slatted snow fence along the woods, or dark wire beside the ponds."""
    total = length(path)
    n = round(total/3.2)
    pts = [at(path, i/n) for i in range(n+1)]
    for (a, b), (c, d) in zip(pts, pts[1:]):
        m.beam(up(a, b, land(a, b)), up(a, b, land(a, b)+1.25), .045, IRON, 3)
        for h in (.35, 1.05) if slats else (.12, .5, .85, 1.2):
            m.wire(up(a, b, land(a, b)+h), up(c, d, land(c, d)+h), .012, IRON)
        for j in range(7 if slats else 0):
            t = (j+.5)/7
            x, y = a+(c-a)*t, b+(d-b)*t
            ux, uy = (c-a)/3.2*.1, (d-b)/3.2*.1
            h, k = land(x, y), 1.02+.2*noise(x, y)
            pale = [up(x-ux, y-uy, h+.06), up(x+ux, y+uy, h+.06), up(x+ux, y+uy, h+k), up(x-ux, y-uy, h+k)]
            tint = SLAT[j % 2]
            m.quad(*pale, tint)
            m.quad(*pale[::-1], tint)


def tuft(m, x, y, h, r, tint):
    """A few thin dry stems."""
    x, y, h = snap(x), snap(y), snap(h-BASE)+BASE
    for i, (a, k) in enumerate(((.4, 1.5), (2.5, 1.15), (4.6, 1.75))):
        c, d = snap(.45*cos(a)), snap(.45*sin(a))
        u, v = snap(.1*sin(a)), snap(.1*cos(a))
        top = up(x+2*c, y+2*d, h+snap(k*.8))
        for w in (1, -1):
            m.tri(up(x+c*.3-u*w, y+d*.3+v*w, h), up(x+c*.3+u*w, y+d*.3-v*w, h), top, tint)


def seat(m, x, y, ux, uy):
    from math import atan2
    a, z = atan2(uy, ux), up(x, y, land(x, y)+.24)[2]
    for i in (-.8, .8):
        m.box(x+ux*i, y+uy*i, z, .1, .5, .43, IRON, a, bottom=False)
    m.box(x, y, z+.43, 2.1, .52, .09, WOOD, a)
    m.box(x+uy*.24, y-ux*.24, z+.55, 2.1, .08, .42, WOOD, a)


def deck_level(x, y):
    """North walk: 1.9 m at its end, easing to the esplanade."""
    t = max(0, min(1, hypot(x-45, y-162)/212))
    return 1.9-.17*t


def north_walk(m):
    n = 12 if m.detail else 4
    for i in range(n):
        quad = [at(p, t) for p, t in ((NORTH_R, i/n), (NORTH_R, (i+1)/n), (NORTH_L, (i+1)/n), (NORTH_L, i/n))]
        m.quad(*[up(x, y, deck_level(x, y)) for x, y in quad], ASPHALT)
    crest = lambda x, y: deck_level(x, y)-.04
    bank(m, NORTH_L, SEA_NE, crest, seed=1)
    bank(m, [(47.3, 164.5), (46.5, 163.6), (44.2, 160.7), (43.5, 159.8), (46.8, 157.2)], SEA_TIP, crest, seed=2)
    side = [at(NORTH_R, t) for t in (.02, .2, .4, .485)]
    bank(m, side, COVE, crest, seed=3)
    bank(m, [at(NORTH_R, t) for t in (.60, .75, .9, .955)], POND, crest, seed=4)
    # Stone dike dividing the two ponds. It drops to the wetland at its far end.
    ridge = [(133.5, 83), (131, 71), (121, 60), (109, 47)]
    tip = lambda x, y: max(.75, 1.75-.02*hypot(x-133, y-83))
    bank(m, ridge, [(122.8, 89.2), (128.5, 80), (121.9, 64.5), (112.4, 52)][:4], tip, drop=.6, seed=5)
    bank(m, ridge, [(148.4, 67.7), (140.5, 69.2), (121.6, 55.6), (104.3, 34.3)], tip, drop=.6, seed=6)
    # Stones filling both corners where the walk meets the esplanade.
    for ring in ([at(NORTH_R, .955), (202.5, 25.9), (212.6, 25.6)],
                 [(213.1, 34.8), (218.2, 31.4), (226, 41.2), (221.3, 43), (215.4, 42)]):
        m.cap(ring, 1.77-BASE, BED)
    if m.detail:
        for i, (x, y) in enumerate(((205, 28), (208.3, 27.3), (216, 39.5), (219.5, 40.5), (218, 36.5), (222.5, 40.8))):
            rock(m, x, y, 1.75, STONES[i % 5])
    # Fill between the walk and the head of the dike.
    a, b = at(NORTH_R, .485), at(NORTH_R, .60)
    m.quad(up(*a, 1.75), up(122.8, 89.2, .75), up(133.5, 83, 1.75), up(*b, 1.72), BED)
    m.tri(up(*b, 1.72), up(133.5, 83, 1.75), up(148.4, 67.7, .75), BED)
    if m.detail:
        for i in range(15):
            t, k = (i % 5+.3+.5*noise(i, 71))/5, (i//5+.35+.4*noise(i, 9))/3
            (x, y), (u, v) = at([a, b], t), at([(122.8, 89.2), (133.5, 83), (140, 76)], t)
            rock(m, x+(u-x)*k, y+(v-y)*k, 1.72-.35*k*(1-t), STONES[i % 5])
        # Settled joints and a long wandering crack.
        for i in range(1, 11):
            p, q = at(NORTH_L, i/11), at(NORTH_R, i/11)
            ux, uy = heading(NORTH_L, i/11)
            m.quad(*[up(x+ux*o, y+uy*o, deck_level(x, y)+.025) for (x, y), o in
                     ((q, -.06), (q, .06), (p, .06), (p, -.06))], CRACK)
        last = None
        for i in range(43):
            t = .03+.92*i/42
            (a, b), (c, d) = at(NORTH_L, t), at(NORTH_R, t)
            k = .5+.12*(noise(i, 33)-.5)
            here = (a+(c-a)*k, b+(d-b)*k)
            if last and i % 7:
                (x, y), (u, v) = last, here
                w = hypot(u-x, v-y)
                ox, oy = -(v-y)/w*.055, (u-x)/w*.055
                m.quad(*[up(p, q, deck_level(p, q)+.03) for p, q in
                         ((x-ox, y-oy), (u-ox, v-oy), (u+ox, v+oy), (x+ox, y+oy))], CRACK)
            last = here
        for i in range(46):
            path, s = (NORTH_L, .7) if i % 2 else (NORTH_R, -.7)
            t = .03+.9*noise(i, 17)
            x, y = at(path, t)
            ux, uy = heading(path, t)
            tuft(m, x-uy*s, y+ux*s, 1.62, .5+.35*noise(i, 2), REED[i % 3])
    for t, side, h in ((.3, 1, 4.6), (.33, 1, 3.4), (.62, 1, 3), (.38, -1, 3.8), (.7, -1, 3.2)):
        path = NORTH_L if side > 0 else NORTH_R
        x, y = at(path, t)
        ux, uy = heading(path, t)
        m.tree(x-uy*1.3*side, y+ux*1.3*side, 1.5-BASE, h, "Betula")


def breakwater(m):
    ring = ISLAND
    n = len(ring)
    line = [(-4.8, 100.6), (20.7, 131.4)]
    dx, dy = line[1][0]-line[0][0], line[1][1]-line[0][1]
    top = []
    for x, y in ring:
        t = max(0, min(1, ((x-line[0][0])*dx+(y-line[0][1])*dy)/(dx*dx+dy*dy)))
        c, d = line[0][0]+dx*t, line[0][1]+dy*t
        top.append((c+(x-c)*.42, d+(y-d)*.42))
    for i in range(n):
        j = (i+1) % n
        m.quad(up(*ring[i], -.35), up(*ring[j], -.35), up(*top[j], 1.35), up(*top[i], 1.35), WET if m.detail else STONES[i % 3])
    m.cap(top, 1.35-BASE, BED if m.detail else STONES[0])
    if m.detail:
        for i in range(60):
            t, s = noise(i, 41), (noise(i, 42)-.5)*2
            x = line[0][0]+dx*t-dy/40*s*5.1
            y = line[0][1]+dy*t+dx/40*s*5.1
            h = 1.35-max(0, abs(s)-.42)*2.4
            rock(m, x, y, h, DAMP[i % 3] if abs(s) > .82 else STONES[i % 5])


def south_walk(m):
    high = lambda x, y: land(x, y)+.22
    # Sea side of the walk, then around its end.
    bank(m, [(-126.5, -37.8), (-125.9, -40.2), (-103, -58.3), (-72.8, -81.9), (-55, -95)],
         [(-132.1, -38.2), (-130.9, -41.8), (-105, -62.4), (-77.3, -84.7), (-67.4, -94.5)], high, seed=7)
    bank(m, [(-107, -19), (-114.5, -28), (-122.3, -32), (-126.5, -37.8)],
         [(-118.6, -14.4), (-127.6, -28), (-130.6, -34), (-132.1, -38.2)], high, seed=8)
    # Stones climb from the inland edge toward the trees.
    def rise(x, y): return land(x, y)+1.25
    path = [(-117.3, -30), (-114.6, -38.1), (-110.9, -43.8), (-83, -66), (-56, -87.3)]
    back = [(-111.5, -25), (-109, -35), (-106.2, -39.2), (-79.2, -60.6), (-54, -81.5)]
    slope(m, path, back, high, rise)
    # Shore revetment to the northern point.
    bank(m, [(-107, -19), (-78, 13), (-69, 26.5), (-58.5, 48), (-50, 62), (-41, 73), (-35, 74), (-27, 70), (-16, 56), (0, 47.5), (26, 47)],
         [(-118.6, -14.4), (-90.3, 17), (-82.2, 30.3), (-71.6, 52.9), (-62.3, 67.2), (-45, 86.6), (-33.3, 87.3),
          (-19.8, 81), (-7.9, 65.1), (4.4, 57.2), (26, 54.5)], lambda x, y: land(x, y)+.6, lip=.55, rise=.3, seed=9)


def slope(m, low, high, zlow, zhigh):
    n = 22 if m.detail else 8
    pts = [(at(low, i/n), at(high, i/n)) for i in range(n+1)]
    for (a, b), (c, d) in zip(pts, pts[1:]):
        m.quad(up(*a, zlow(*a)), up(*c, zlow(*c)), up(*d, zhigh(*d)), up(*b, zhigh(*b)), BED if m.detail else STONES[0])
    if m.detail:
        for i in range(52):
            t, s = (i+noise(i, 51))/53, .15+.8*noise(i, 52)
            (a, b), (c, d) = at(low, t), at(high, t)
            x, y = a+(c-a)*s, b+(d-b)*s
            rock(m, x, y, zlow(a, b)+(zhigh(c, d)-zlow(a, b))*s, STONES[i % 5])


def paths(m):
    with m.drape():
        m.cap(SOUTH, .24, ASPHALT)
        m.cap(OUTER+QUAY+INNER[::-1], .24, ASPHALT, [ISLE])
        inner = [(236.6, 47.8), (263.4, 81.2), (284.7, 109.5)]
        edge = [(233, 50.7), (259.8, 84), (281.2, 112.3)]
        for i in range(2):
            m.quad((*inner[i], .24), (*inner[i+1], .24), (*edge[i+1], .24), (*edge[i], .24), ASPHALT)
        m.quad((229.5, 37.9, .24), (236.6, 47.8, .24), (233, 50.7, .24), (225.9, 40.5, .24), ASPHALT)
        m.quad((213.1, 34.6, .24), (210.6, 28, .24), (213.7, 24.9, .24), (218.5, 31, .24), ASPHALT)
        m.cap(REEDS, .06, "c9b283")
        if m.detail:
            m.cap([(104, 13), (120, -4), (126, 2), (116, 16), (106, 24), (98, 30), (92, 27)], .09, "dccba4")
            m.cap([(131, -14), (143, -20), (150, -19), (143, -10), (134, -3), (129, -6)], .09, "dccba4")
            # The newer dark strip beside the south rail.
            for p, q in (((-124.6, -39.4), (-72, -80.5)), ((-72, -80.5), (-45, -100.6))):
                n = hypot(q[0]-p[0], q[1]-p[1])
                ox, oy = -(q[1]-p[1])/n*2, (q[0]-p[0])/n*2
                m.quad((*p, .28), (*q, .28), (q[0]+ox, q[1]+oy, .28), (p[0]+ox, p[1]+oy, .28), FRESH)
    if m.detail:
        for i in range(80):
            k = noise(i, 61)
            a, b = at(OUTER[12:26], k), at([(60, 44), (98, 38), (108, 22), (125, 18), (145, -12), (164, -18)], k)
            s = .1+.75*noise(i, 62)
            x, y = a[0]+(b[0]-a[0])*s, a[1]+(b[1]-a[1])*s
            tuft(m, x, y, land(x, y)+.05, .7+.6*noise(i, 63), REED[i % 3])


def settle(m):
    """The map drops any corner within 10 cm of a model's zero to the ground,
    as the foot of a wall. Zero is 3.8 m up here, level with some of the stones,
    so move those corners just clear of that band."""
    def clear(p): return p if abs(p[2]) > .108 else (p[0], p[1], .117 if p[2] >= 0 else -.117)
    m.faces = [f if f[3] & 128 else (*map(clear, f[:3]), f[3]) for f in m.faces]


def build(m):
    paths(m)
    north_walk(m)
    breakwater(m)
    south_walk(m)
    crest = lambda x, y: land(x, y)+.1
    bank(m, [(213, 25.8), (195, 2), (178.6, -19.4), (172, -23)], POND_EAST, crest, seed=10)
    bank(m, [(226.2, 41.2), (233, 50.7), (259.8, 84), (281.2, 112.3)],
         [(221.3, 43), (230.6, 52), (257.4, 85.6), (278.8, 114)], crest, drop=1.4, seed=11)
    railing(m, [(-54.5, -94.9), (-72.6, -81.5), (-102.8, -57.8), (-125.5, -40), (-126, -37.9), (-122, -32.3)])
    railing(m, [(168, -26), (173.9, -23), (178.2, -20), (212, 23.2)])
    railing(m, [(226, 41), (233, 50.7), (259.8, 84), (281.2, 112.3)])
    for i in range(10):
        x, y = at(INNER, .035+.93*i/9.6)
        ux, uy = heading(INNER, .035+.93*i/9.6)
        lamp(m, x+uy*.8, y-ux*.8)
    for x, y in ((-113.4, -36), (-98.5, -52.6), (-79, -68), (-59.5, -83.6)):
        lamp(m, x, y)
    for t in (.12, .4, .68, .95):
        lamp(m, *at([(180, -25.2), (229.8, 38.6), (237.3, 47.2), (285.4, 108.9)], t))
    if m.detail:
        fence(m, [(-41.7, -72), *[(x-.5, y+.5) for x, y in OUTER[1:12]]], True)
        fence(m, [(x+.3, y+.6) for x, y in OUTER[11:24]], False)
        line = [(181.5, -22.6), (228.6, 37.6), (236, 47.9), (284, 109.8)]
        for i in range(9):
            t = .07+.88*i/8
            seat(m, *at(line, t), *heading(line, t))
    settle(m)


PLACE = dict(name="Bush Terminal Piers Park", at=[-74.0205, 40.6537], angle=0, group="attraction",
             view=[76, 48, -2, 16.95, 52, 24], anchor=[132, 95, .5], detail=52,
             pierCut=[[(43.8, 164.6), (212, 32.5), (231, 47), (54, 176)]],
             area=[(47, 173), (28, 153), (49, 146), (122, 88), (116, 62), (66, 50), (4, 57), (-33, 87), (-62, 67),
                   (-90, 17), (-131, -40), (-68, -92), (-32, -108), (-34, -60), (-18, -10), (43, 20), (98, 4),
                   (140, -50), (180, -28), (230, 38), (219, 43)])
