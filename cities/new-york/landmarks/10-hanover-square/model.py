"""10 Hanover Square. Pale precast fins run past dark windows to an open roof storey."""
from math import cos, hypot, sin
from random import Random

from art import edges, glass, leaf, metal, pavers, standing_seam, window

PLACE = dict(name="10 Hanover Square", at=[-74.0088155, 40.7046053], angle=0,
             group="building", view=[-2, -2, 44, 18.15, 55, 95],
             detail=60, replace=[[0, 0, 12, 12]])

# Municipal outline, counterclockwise: west, south, east, north.
SITE = [(-31.67, 1.44), (-6.49, -31.63), (31.24, 1.29), (8.35, 30.26)]
BAYS = (15, 18, 13, 18)          # Hanover Square, Water Street, northeast, Pearl Street
BASE, SHAFT, DECK, HEAD, TOP = 6.6, 8.2, 81.4, 84.75, 85.8
FLOORS = 20
RISE = (DECK-SHAFT)/FLOORS
CORNER, REVEAL = 1.0, .62

STONE = "e2ddd1"
SHADE = "c9c4b8"
PANE = "35424f"
BLIND = "77828b"
BRONZE = metal("2b3036")
STEEL = metal("4b413f")
CLAD = "a9a6a0"
ROOF = standing_seam("8d8b88")
WHITE = "dcdedd"
CEDAR = "9a6541"
GRANITE = "6d6e70"


def inset(ring, d):
    """Move every edge of a convex counterclockwise ring inward."""
    lines = []
    for (ax, ay), (bx, by) in edges(ring):
        n = hypot(bx-ax, by-ay)
        ux, uy = (bx-ax)/n, (by-ay)/n
        lines.append((ax-uy*d, ay+ux*d, ux, uy))
    out = []
    for (px, py, ux, uy), (qx, qy, vx, vy) in zip(lines[-1:]+lines[:-1], lines):
        t = ((qx-px)*vy-(qy-py)*vx)/(ux*vy-uy*vx)
        out.append((px+t*ux, py+t*uy))
    return out


def fin(wall, s, z, top, width, tint, depth=REVEAL, back=False):
    """A precast pier without hidden top, bottom or rear faces."""
    a, b = s-width/2, s+width/2
    m = wall.model
    wall.panel(s, z, width, top-z, tint, 0)
    m.quad(wall.pt(a, z, -depth), wall.pt(a, z), wall.pt(a, top), wall.pt(a, top, -depth), tint)
    m.quad(wall.pt(b, z), wall.pt(b, z, -depth), wall.pt(b, top, -depth), wall.pt(b, top), tint)
    if back:
        m.quad(wall.pt(b, z, -depth), wall.pt(a, z, -depth),
               wall.pt(a, top, -depth), wall.pt(b, top, -depth), tint)


def shaft(m):
    m.sides(inset(SITE, REVEAL), SHAFT, inset(SITE, REVEAL), DECK, glass(PANE))
    for side, wall in enumerate(m.walls(SITE)):
        n = BAYS[side]
        pitch = (wall.length-2*CORNER)/n
        mid, clear = wall.length/2, wall.length-2*REVEAL
        rooms = Random(1000+side)
        for floor in range(FLOORS):
            z = SHAFT+RISE*floor
            wall.panel(mid, z+2.42, clear, RISE-2.42, BRONZE, .04-REVEAL)
            for bay in range(n):
                s = CORNER+pitch*(bay+.5)
                pick = rooms.randrange(100)
                narrow = -1 if rooms.randrange(3) else 1
                if pick < 16:
                    wall.panel(s, z+.05, pitch-.74, 2.32,
                               window("5b5d5a" if pick < 9 else "47545f"), .05-REVEAL)
                elif pick < 27:
                    wall.panel(s-narrow*.33, z+.05, pitch-1.42, 2.32, glass(BLIND), .05-REVEAL)
                if m.detail:
                    wall.panel(s+narrow*.34, z, .09, 2.42, BRONZE, .08-REVEAL)
        # Fins carry through the roof storey into the head beam.
        for j in range(1, n):
            fin(wall, CORNER+pitch*j, SHAFT, HEAD, .74, STONE, back=m.detail)
        for end in (CORNER-.25, wall.length-CORNER+.25):
            wall.panel(end/2 if end < mid else (end+wall.length)/2, SHAFT,
                       CORNER-.25, HEAD-SHAFT, STONE, 0)
        a, b = CORNER-.25, wall.length-CORNER+.25
        m.quad(wall.pt(a, SHAFT), wall.pt(a, SHAFT, -REVEAL), wall.pt(a, HEAD, -REVEAL),
               wall.pt(a, HEAD), SHADE)
        m.quad(wall.pt(b, SHAFT, -REVEAL), wall.pt(b, SHAFT), wall.pt(b, HEAD),
               wall.pt(b, HEAD, -REVEAL), SHADE)
        if m.detail:
            # Splayed sills under the first row of windows.
            for bay in range(n):
                s = CORNER+pitch*(bay+.5)
                w = (pitch-.74)/2
                m.quad(wall.pt(s-w-.2, SHAFT-.5, .01), wall.pt(s+w+.2, SHAFT-.5, .01),
                       wall.pt(s+w, SHAFT+.12, .06-REVEAL), wall.pt(s-w, SHAFT+.12, .06-REVEAL),
                       "f0ece2")
            for z in range(3, FLOORS, 4):
                for j in range(1, n):
                    wall.panel(CORNER+pitch*j, SHAFT+RISE*z, .74, .06, SHADE, .02)

        # Glass and dark panels screen the terrace. A few bays are open to the sky.
        openings = {0: range(10, 14), 2: range(0, 4)}.get(side, ())
        for bay in range(n):
            if bay in openings:
                wall.panel(CORNER+pitch*(bay+.5), DECK, pitch-.74, .75, BRONZE, -REVEAL)
                continue
            s, w = CORNER+pitch*(bay+.5), pitch-.7
            tint = BRONZE if (bay+side) % 3 else glass("475663")
            wall.panel(s, DECK, w, HEAD-DECK, tint, -REVEAL)
            m.quad(wall.pt(s+w/2, DECK, -REVEAL-.02), wall.pt(s-w/2, DECK, -REVEAL-.02),
                   wall.pt(s-w/2, HEAD, -REVEAL-.02), wall.pt(s+w/2, HEAD, -REVEAL-.02), tint)

    inner = inset(SITE, 1.05)
    m.sides(SITE, HEAD, SITE, TOP, STONE)
    m.cap(SITE, TOP, STONE, [inner])
    m.sides(inner[::-1], HEAD, inner[::-1], TOP, SHADE)
    m.cap(SITE[::-1], HEAD, SHADE, [inner[::-1]])


def base(m):
    soffit = inset(SITE, .05)
    m.sides(SITE, BASE, SITE, SHAFT, STONE)
    m.cap(soffit[::-1], BASE, "eeeae0")
    walls = m.walls(SITE)
    for side, wall in enumerate(walls):
        n = BAYS[side]
        pitch = (wall.length-2*CORNER)/n
        cols = [CORNER+pitch*j for j in range(3, n-1, 3)]
        front = side == 0
        back = 3.6 if front else 1.15
        for s in cols:
            wall.box(s, -.5, 1.05, 1.15, BASE+.5, STONE, -.6, top=False)
        stops = [.6]+cols+[wall.length-.6]
        wall.panel(wall.length/2, -.5, wall.length-2*(1.15 if front else 1), BASE+.5,
                   glass("26323a"), -back)
        for i, (a, b) in enumerate(zip(stops, stops[1:])):
            s, w = (a+b)/2, b-a-1.25
            if front:
                if i in (1, 2, 3):
                    wall.panel(s, 1.15, w, 4.9, window("6b6153"), .04-back)
                wall.box(s, BASE-.38, w+.12, .5, .38, BRONZE, .2)       # blank canopy edge
            else:
                wall.panel(s, BASE-1.35, w, 1.3, BRONZE, .05-back)        # blank sign band
                if (i+side) % 2 == 0:
                    wall.panel(s, .55, w*.72, 3.9, window("6f6b5e"), .06-back)
            if m.detail:
                for j in range(0, 5):
                    wall.panel(s+w*(j/4-.5), -.3, .1, BASE+.2, BRONZE, .09-back)
        if front and m.detail:
            x, y = wall.xy(wall.length/2, 1.1-back)
            m.column(x, y, 1.15, 1.2, 2.5, glass("6d7f86"), 12, cap=False)
            m.column(x, y, 3.65, 1.32, .4, BRONZE, 12)
            for wing in range(6):
                a = wall.angle+wing*1.0472
                m.box(x+1.2*cos(a), y+1.2*sin(a), 1.15, .1, .1, 2.5, BRONZE, a, top=False)
            for s in cols:
                wall.box(s, 3.2, .16, .12, 1.0, window("ffd9a0"), .04)
    for x, y in inset(SITE, .6):
        m.box(x, y, -.5, 1.25, 1.25, BASE+.5, STONE, angle=-.92, top=False)

    # Raised terrace, bowed stair and sloping planters on Hanover Square.
    wall = walls[0]
    mid, half = wall.length/2, 11.4
    wall.box(mid, -.5, wall.length-2.4, 4.4, 1.65, GRANITE, -1.4, top=pavers("a9a7a1"))
    count = 7 if m.detail else 3
    for i in range(count):
        reach = .8+3.4*(i+1)/count
        z = 1.15*(1-(i+1)/(count+1))
        # Curved front, with straight stringers against the planters.
        ring = [wall.xy(mid-half, .7), wall.xy(mid-half, reach-.7)]
        ring += [wall.xy(mid+half*t, reach-.7*t*t+.35*(1-t*t)) for t in (-.6, -.2, .2, .6)]
        ring += [wall.xy(mid+half, reach-.7), wall.xy(mid+half, .7)]
        m.prism(ring, -.5, z, "77787a", cap="8a8b8c")
    for sign in (-1, 1):
        a, b = mid+sign*half, mid+sign*(wall.length/2-1.3)
        s, w = (a+b)/2, abs(b-a)
        lo, hi = min(a, b), max(a, b)
        near = [wall.pt(lo, 1.2, .82), wall.pt(hi, 1.2, .82)]
        far = [wall.pt(lo, .42, 4.0), wall.pt(hi, .42, 4.0)]
        m.quad(near[0], far[0], far[1], near[1], leaf("5d7446"))
        wall.box(s, -.5, w, .32, 1.0, GRANITE, 4.1)
        for t in (lo, hi):
            for u, v in ((t-.16, 1), (t+.16, -1)):
                p = [wall.pt(u, -.5, .8), wall.pt(u, -.5, 4.2), wall.pt(u, .55, 4.2), wall.pt(u, 1.35, .8)]
                m.quad(*(p if v > 0 else p[::-1]), GRANITE)
            m.quad(wall.pt(t-.16, .55, 4.2), wall.pt(t+.16, .55, 4.2),
                   wall.pt(t+.16, 1.35, .8), wall.pt(t-.16, 1.35, .8), "858687")
        if m.detail:
            r = Random(7+sign)
            for j in range(6):
                q = lo+w*(j+.5)/6
                o = r.uniform(1.5, 3.3)
                m.ellipsoid(*wall.pt(q, 1.2-(o-.8)*.24, o), .75, .6, r.uniform(.45, .8),
                            leaf("6d8650" if j % 2 else "4f6a3f"), 6, 4)
    if m.detail:
        for s in (mid-3.6, mid+3.6):
            m.rail([wall.pt(s, 1.15, .5), wall.pt(s, 2.05, .5), wall.pt(s, .95, 4.4),
                    wall.pt(s, 0, 4.4)], .045, metal("a58a58"), 4)


def roof(m):
    m.cap(inset(SITE, .55), DECK, pavers("a7a49d"))
    slab = [(26.0, 2.3), (20.4, 9.6), (8.7, .7), (11.5, -3.2),
            (.1, -11.9), (-4.8, -5.4), (-15.6, -14.9), (-6.7, -26.6)]
    core = [(8.7, .7), (3.3, 7.9), (-6.4, .4), (-3.3, -4.1),
            (-4.8, -5.4), (.1, -11.9), (11.5, -3.2)]
    lounge = [(3.3, 7.9), (-2.5, 15.4), (-12.3, 7.8), (-6.4, .4)]
    tank = [(14.7, 8.8), (10.2, 14.3), (4.4, 9.6), (8.7, 4.1)]
    tall = [(10.2, 14.3), (8.3, 16.8), (2.4, 12.1), (4.4, 9.6)]
    unit = [(-19.4, -5.5), (-25.1, 2.4), (-27.3, .8), (-21.6, -7.1)]
    for ring, top, tint, cap in ((slab, 89.9, CLAD, ROOF), (core, 92.8, CLAD, "918f8b"),
                                 (lounge, 90.4, CLAD, ROOF), (tank, 92.2, WHITE, "8b9093"),
                                 (tall, 95.2, "b3aaa2", WHITE), (unit, 89.9, "c4c6c5", WHITE)):
        m.prism(ring, DECK, top, tint, cap)

    # Twin-fan cooling tower beside the core, on short legs.
    x, y, a = -11.7, -4.0, .717
    c, s = .754, .657
    m.box(x, y, DECK+.7, 6.8, 7.0, 4.2, metal("a4abb0"), a, bottom=False)
    for d in (-1.72, 1.72):
        px, py = x-s*d, y+c*d
        m.column(px, py, DECK+4.9, 1.5, .45, metal("8c9499"), 14 if m.detail else 8, cap="30363a")
        if m.detail:
            for k in range(3):
                m.box(px, py, DECK+5.36, 2.8, .26, .05, "b9bec0", a+k*1.047, bottom=False)
    m.box(17.2, 3.7, 89.9, 9.6, 1.9, 1.7, WHITE, .65, bottom=False)       # long packaged unit
    m.box(-.2, 1.0, 92.8, 2.5, 3.5, 1.2, WHITE, .65, bottom=False)       # four-fan condenser

    # Steel gallery ties the free-standing facade back to the terrace.
    path = inset(SITE, 3.1)
    outer = inset(SITE, 1.0)
    for i, wall in enumerate(m.walls(path)):
        wall.box(wall.length/2, 84.95, wall.length, .28, .4, STEEL)
        if not m.detail:
            continue
        front = m.wall(outer[i], outer[(i+1) % 4])
        n = BAYS[i]//2
        for j in range(n+1):
            p, q = wall.length*j/n, front.length*j/n
            m.beam(wall.pt(p, 85.12), front.pt(q, 85.12), .11, STEEL, 4)
            if j % 2 == 0:
                wall.box(p, DECK, .28, .28, 3.6, STEEL, top=False)
            if j < n and j % 2 == 0:
                q = front.length*(j+1)/n
                m.beam(wall.pt(p, 85.12), front.pt(q, 85.12), .07, STEEL, 4)
    if m.detail:
        for ring, top in ((core, 92.8), (tall, 95.2)):
            for wall in m.walls(ring):
                if wall.length > 4:
                    for k in range(5):
                        wall.panel(wall.length/2, top-2.1+k*.35, wall.length-1.2, .13, "7f7c78", .03)
        for k in range(2):
            for j in range(2):
                u, v = (k-.5)*1.15, (j-.5)*1.5
                m.column(-.2+u*.796-v*.605, 1+u*.605+v*.796, 94.0, .42, .1, "3a4044", 8)
        # Cedar screen and planting around the northern terrace.
        for a, b in ((tank[0], tall[1]), (tall[1], tall[2])):
            wall = m.wall(a, b)
            wall.box(wall.length/2, DECK, wall.length+1.2, .16, 2.9, CEDAR, 1.3)
            wall.panel(wall.length/2, DECK+1.9, wall.length*.7, .28, leaf("6f8c45"), 1.4)
        for i, marks in ((2, (.35, .55, .8)), (3, (.12, .3, .46))):
            wall = m.wall(path[i], path[(i+1) % 4])
            for t in marks:
                s = wall.length*t
                for k in range(6):
                    wall.box(s-1.5+k*.6, 84.6, .12, 2.2, .14, CEDAR, .9)
                m.column(*wall.pt(s-2.4, DECK, -.4), .38, .7, "2d2f31", 7)
                m.ellipsoid(*wall.pt(s-2.4, DECK+1.3, -.4), .75, .75, .75, leaf("8b5b45"), 6, 4)


def build(m):
    base(m)
    shaft(m)
    roof(m)
