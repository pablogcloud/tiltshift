"""Canarsie Pier, a level fishing pier in Jamaica Bay with a parking field,
a brick border under small trees and a granite and steel parapet.

Local x runs along the seaward end toward the northeast, y toward the Belt
Parkway. The map's terrain falls toward the water while the real deck is
level, so the deck is one solid and every height goes through Z().
"""
from math import atan2, cos, hypot, pi, sin
from art import brick, glass, lit, metal, pavement, pavers, room_window, standing_seam, warm
from details import flag

GROUND = 1.16                       # map terrain under the origin


def Z(level):
    """Metres above the map's water to model height."""
    return level-GROUND


DECK, LOT = Z(2.65), Z(2.5)

PROMENADE = pavers("ddd9d0")
BRICK = pavers("d6a488")
STAGE = pavers("dcac90")
PANEL = pavers("b67d70")
ASPHALT = pavement("98a1a9")
CURB = "d8d2c6"
FASCIA = "c9c5bb"
SHADE = "77807f"
GRANITE = "cbc8c3"
CAPSTONE = "dedbd6"
TEAL = metal("4d8f8b")
BLACK = metal("39434a")
WOOD = "6f7d70"
GRASS = "a3b878"
ROOF = standing_seam("8fbfb0")
TRIM = "5f9a90"
WALL = brick("a9765f")
WHITE = "f2eee3"
LINE = "e4e6e4"

LONG = [4.55*i for i in range(-19, 20)]             # parapet piers, long sides
END = [29.7+4.7625*i for i in range(-18, 6)]        # and across the end
OUTLINE = [(-62.2, 90.5), (-62.2, -88.6), (-60.7, -91.8), (-57.6, -93.2), (57.6, -93.2),
           (60.7, -91.8), (62.2, -88.6), (62.2, 90.5)]
PARKING = [(-33.5, -67.5), (39.5, -67.5), (39.5, 84), (7, 84), (4.4, 87), (4.4, 90.5),
           (-3.9, 90.5), (-3.9, 87), (-6.5, 84), (-20, 83), (-32.8, 73), (-33.5, 31.5),
           (-25, 31.5), (-21.8, 28), (-21.8, -13), (-27.5, -22), (-33.5, -22)]
STATION = [(-49.2, 78.7), (-37.6, 78.7), (-37.6, 83), (-32.9, 87.6), (-23.7, 87.6),
           (-23.7, 99.2), (-43.5, 99.2), (-49.2, 93.6)]

# Tree positions and crown heights measured in the 2014 survey, one metre of growth added.
TREES = """-48.6,40.7,6.4 -48.6,56.1,5 -48.3,-48.3,5.6 -48.3,-17.5,5.7 -48.3,48.2,5 -48.3,62.9,5
-48.1,-62.9,4.2 -48,-55.3,4.8 -48,-40.2,4.3 -47.9,-25.2,5.1 -47.9,70.9,4.3 -47.8,-80.4,5 -47.7,-32.8,5.3
-46.8,-70.7,5.2 -37.6,40.1,4.3 -37.5,71.4,3.9 -37.3,33,3.1 -37,-55.3,5.6 -36.9,-71.1,5.3 -36.9,-40.6,5
-36.9,-25.4,5.2 -36.9,-17.5,4.6 -36.8,-48.2,4.9 -36.7,47.9,5.4 -36.5,-80.3,4.8 -36.4,56,5.3 -36.3,-32.9,3.7
-28.6,-80.2,5.4 -28.4,-70.5,5.4 -20.9,-70.5,6 -20.8,-79.5,4.9 -13.8,-70.1,4.6 -5.6,-69.9,6.4 -5,-79.1,6.1
2.8,-79.5,6 2.9,-70.5,5.9 11,-70.6,4.4 11.1,-78.8,6.2 18.8,-69.9,4.8 26.5,-70,4.7 27,-79.1,4.3 33.9,-70.2,4.9
34.8,-79.4,4.9 41.7,5.6,4.8 41.7,28.7,4.4 41.9,-31.9,3.5 41.9,59.3,5 42,-47.3,5.2 42,-17.4,4 42.1,-63.1,4.7
42.2,-54.9,4.5 42.2,13.6,5.1 42.3,-24.3,4.5 42.6,74.3,3.8 42.8,-80,4.3 42.8,-70.1,5.3 50.6,28.5,3.2
50.7,74.7,4.5 50.8,-70.3,4.8 50.8,-39.5,5.2 50.8,36.7,4.2 50.9,-32.1,5 50.9,-2.2,4.9 51,-47,3.5
51,-16.8,4.4 51,-9.9,4.7 51,6.4,4.8 51.3,51.6,3.6 51.6,66.6,3"""

# Sitting areas between the tree rows: centre, panels, and whether they run along x.
GROUPS = [(-42.5, 63, 3, 0), (-42.5, 44, 3, 0), (-42.5, -29, 3, 0), (-42.5, -51.5, 3, 0), (-42.5, -73, 2, 0),
          (46.5, 66, 3, 0), (46.5, 43.3, 3, 0), (46.5, 20.5, 3, 0), (46.5, 6, 1, 0), (46.5, -17.4, 1, 0),
          (46.5, -32, 3, 0), (46.5, -54, 3, 0), (46.5, -73, 2, 0),
          (-25, -74.8, 3, 1), (1, -74.8, 6, 1), (30, -74.8, 3, 1)]

PLACE = dict(name="Canarsie Pier", at=[-73.883887, 40.628586], angle=40.2, group="attraction",
             replace=[STATION],
             clear=[[(-62.5, -94), (62.5, -94), (62.5, 90), (52, 97), (-20, 97), (-21, 101), (-62.5, 101)]],
             roadCut=[[0, 83.5, 16, 15]],
             pierCut=[[0, -1.5, 125, 184]],   # survey edge strip under the modeled deck
             view=[-2, -6, 2, 17.55, 54, -78], anchor=[0, 0, 7],
             area=[(-62.2, -93.2), (62.2, -93.2), (62.2, 90.5), (-21, 100.5), (-62.2, 100.5)])


def terrain(x, y):
    """Coarse shore level used only to feather the deck into the map."""
    side = 1.75-.0117*max(0, -x-62) if x < 0 else 1.85-.0165*max(0, x-62)
    return side+.55*max(0, 1-abs(x)/50)+.02*(y-90.5)


def lamp(m, x, y, z, dx, dy, h):
    """Gooseneck lantern leaning toward the deck."""
    top = z+h
    pts = [(0, z), (0, top-.62), (.12, top-.2), (.45, top), (.8, top-.2), (.9, top-.62)]
    if not m.detail:
        pts = [(0, z), (0, top), (.9, top)]
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        m.beam((x+a[0]*dx, y+a[0]*dy, a[1]), (x+b[0]*dx, y+b[0]*dy, b[1]),
               .085 if i == 0 else .05, BLACK, 4 if i == 0 else 3)
    hx, hy = x+.9*dx, y+.9*dy
    m.column(hx, hy, top-1.02, .36, .42, BLACK, 6 if m.detail else 4, .09, cap=False)
    m.light(hx, hy, top-1.06, 8.5, "ffcb8c", True)


def pier(m, x, y, z, a=0):
    """Granite block with a low pyramid cap."""
    m.box(x, y, z, .92, .92, 1.0, GRANITE, a, top=False, bottom=False)
    c = [(x+u*cos(a)-v*sin(a), y+u*sin(a)+v*cos(a)) for u, v in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))]
    for p, q in zip(c, c[1:]+c[:1]):
        m.tri((*p, z+1.0), (*q, z+1.0), (x, y, z+1.2), CAPSTONE)


def railing(m, a, b, za, zb):
    """Teal rail between two parapet piers."""
    m.beam((*a, za+.98), (*b, zb+.98), .085, TEAL, 4)
    if m.detail:
        m.wire((*a, za+.14), (*b, zb+.14), .035, TEAL)
        n = round(hypot(b[0]-a[0], b[1]-a[1])/.42)
        for i in range(1, n):
            t = i/n
            x, y, z = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, za+(zb-za)*t
            m.wire((x, y, z+.14), (x, y, z+.95), .02, TEAL)


def parapet(m):
    west = [(-61.35, y) for y in reversed(LONG)]
    end = [(x, -92.35) for x in END if abs(x) < 57]
    east = [(61.35, y) for y in LONG]
    path = [(-61.35, 90.5)]+west+end+east+[(61.35, 90.5)]
    for x, y in path:
        pier(m, x, y, DECK)
    if m.detail:
        for a, b in zip(path, path[1:]):
            railing(m, a, b, DECK, DECK)
    else:
        for a, b in (((-61.35, 90.5), west[-1]), (west[-1], end[0]), (end[0], end[-1]),
                     (end[-1], east[0]), (east[0], (61.35, 90.5))):
            railing(m, a, b, DECK, DECK)
    for i in range(-9, 10, 2):                       # every fourth pier, 18.2 m apart
        lamp(m, -61.35, 9.1*i, DECK+1.12, 1, 0, 4.85)
        lamp(m, 61.35, 9.1*i, DECK+1.12, -1, 0, 4.85)
    for i in range(6):
        lamp(m, -46.5+19.05*i, -92.35, DECK+1.12, 0, 1, 4.85)
    # The same parapet follows the bulkhead ashore on both sides.
    for s, n, last in ((-1, 14, -125.8), (1, 13, 121.8)):
        pts = [(s*61.35+(last-s*61.35)*i/n, 91.2) for i in range(1, n+1)]
        z = [Z(terrain(x, 91.2))-.05 for x, _ in pts]
        for (x, y), h in list(zip(pts, z))[::1 if m.detail else 2]:
            pier(m, x, y, h)
        if m.detail:
            for a, b, p, q in zip(pts, pts[1:], z, z[1:]):
                railing(m, a, b, p, q)
        else:
            railing(m, pts[0], pts[-1], z[0], z[-1])
        for i in (2, 6, 10):
            lamp(m, *pts[i], z[i]+1.12, 0, 1, 4.85)


def deck(m):
    m.sides(OUTLINE, DECK-1.05, OUTLINE, DECK, FASCIA)
    inner = [(x*.9955, y+.28 if y < 0 else y) for x, y in OUTLINE]
    m.sides(inner, Z(-.7), inner, DECK-1.05, SHADE)
    m.cap(OUTLINE[::-1], DECK-1.05, SHADE)
    if m.detail:                                     # pile heads in the shadow of the deck edge
        for y in LONG:
            for s in (-1, 1):
                m.box(s*62, y+2.2, Z(-.7), .36, .5, 2.3, "a7a69f", top=False, bottom=False)
        for x in END:
            if abs(x) < 56:
                m.box(x+2.3, -93, Z(-.7), .5, .36, 2.3, "a7a69f", top=False, bottom=False)
    # Pale promenade, brick border and asphalt share edges and never overlap.
    m.cap([(-62.2, 100.5), *OUTLINE, (52.5, 90.5), (52.5, -84), (-53, -84), (-53, 100.5)], DECK, PROMENADE)
    m.cap([(-53, -84), (52.5, -84), (52.5, 90.5), *PARKING[5:1:-1], *PARKING[1::-1], *PARKING[:5:-1],
           (-21, 90.5), (-21, 100.5), (-53, 100.5)], DECK, BRICK)
    m.cap(PARKING, LOT, ASPHALT)
    for i, (a, b) in enumerate(zip(PARKING, PARKING[1:]+PARKING[:1])):
        if i != 5:                                   # open at the entry
            m.quad((*b, LOT), (*a, LOT), (*a, DECK), (*b, DECK), CURB)
    # Feather the level deck into the shore.
    def apron(a, b, c, d, paint):
        m.quad(*[(x, y, z if z is not None else Z(terrain(x, y)+.1)) for x, y, z in (a, b, c, d)], paint)
    apron((4.4, 90.5, DECK), (52.5, 90.5, DECK), (52.5, 97, None), (4.4, 97, None), BRICK)
    apron((52.5, 90.5, DECK), (62.2, 90.5, DECK), (62.2, 97, None), (52.5, 97, None), PROMENADE)
    apron((-21, 90.5, DECK), (-3.9, 90.5, DECK), (-3.9, 97, None), (-21, 97, None), BRICK)
    # A slight crown covers the cut edge of the map's road, then sinks beneath it.
    for y0, z0, y1, z1 in ((90.5, 2.5, 92.5, 2.62), (92.5, 2.62, 98, 2.46)):
        m.quad((-3.9, y0, Z(z0)), (4.4, y0, Z(z0)), (4.4, y1, Z(z1)), (-3.9, y1, Z(z1)), ASPHALT)
    apron((-62.2, 100.5, DECK), (-21, 100.5, DECK), (-21, 107, None), (-62.2, 107, None), PROMENADE)
    apron((-70, 90.5, None), (-62.2, 90.5, DECK), (-62.2, 100.5, DECK), (-70, 100.5, None), PROMENADE)


def bench(m, x, y, a):
    """Seat faces away from its back, which lies on the local +y side."""
    c, s = cos(a), sin(a)
    m.box(x, y, DECK+.3, 1.9, .5, .16, WOOD, a, bottom=False)
    m.box(x-.27*s, y+.27*c, DECK+.46, 1.9, .09, .45, WOOD, a, bottom=False)


def border(m):
    for x, y, n, along in GROUPS:
        def at(u, v):
            return (x+u, y+v) if along else (x-v, y+u)
        for i in range(n):
            px, py = at((i-(n-1)/2)*4.7, 0)
            m.cap([(px-1.95, py-1.95), (px+1.95, py-1.95), (px+1.95, py+1.95), (px-1.95, py+1.95)],
                  DECK+.05, PANEL)
        if n > 1:
            lamp(m, *at(-(n-1)*2.35, 0), DECK, *((0, -1) if along else (1, 0)), 5.6)
        if not m.detail:
            continue
        half, row = n*2.35, 5.5 if x < 0 and not along else 4.4
        for s in (-1, 1):
            # Planting strip on the tree line with benches looking inward.
            w = [at(-half, s*(row-.6)), at(half, s*(row-.6)), at(half, s*(row+.6)), at(-half, s*(row+.6))]
            area = sum(p[0]*q[1]-q[0]*p[1] for p, q in zip(w, w[1:]+w[:1]))
            m.cap(w if area > 0 else w[::-1], DECK+.05, GRASS)
            for i in range(n):
                bx, by = at((i-(n-1)/2)*4.7, s*(row-1.2))
                bench(m, bx, by, (0 if s > 0 else pi)+(0 if along else pi/2))
    for tree in TREES.split():
        x, y, h = map(float, tree.split(","))
        m.tree(x, y, DECK, h+1, "quercus")


def stage(m):
    """Open brick square with a yardarm mast, a flagpole and long stone seats."""
    m.cap([(-52, -19.5), (-33.8, -19.5), (-28, -19), (-23.2, -11.5), (-23.2, 27), (-26, 30), (-52, 30)], DECK+.05, STAGE)
    for y in (17.5, 11.8, 4.5, -2.8, -8.5):
        m.box(-40.5, y, DECK+.05, 4.1, 4.1, .05, PANEL, bottom=False)
    for x, y in ((-46.5, 14), (-34.5, 14), (-46.5, -5), (-34.5, -5)):
        m.box(x, y, DECK+.05, 1.1, 9.6, .42, CAPSTONE, bottom=False)
    m.box(-52.6, 4, DECK, .35, 25, .75, GRANITE, bottom=False)
    x, y = -49, 20.3
    m.column(x, y, DECK, .5, .5, GRANITE, 8)
    m.column(x, y, DECK+.5, .17, 18.7, WHITE, 6, .08)
    m.beam((x, y-3.1, DECK+13), (x, y+3.1, DECK+13), .08, WHITE, 4)
    if m.detail:
        for s in (-1, 1):
            m.wire((x, y+s*3.05, DECK+13), (x, y, DECK+18.6), .02, "c9ccca")
            m.wire((x, y+s*3.05, DECK+13), (x, y+s*.4, DECK+1), .02, "c9ccca")
    m.column(-48.7, -3.5, DECK, .5, .5, GRANITE, 8)
    flag(m, -48.7, -3.5, DECK+.5, 13.2, 1.5)
    if not m.detail:
        m.quad((-48.7, -3.4, DECK+10.4), (-42.7, -3.4, DECK+9.8), (-42.7, -3.4, DECK+12.8), (-48.7, -3.4, DECK+13.4), "d98f86")


def parking(m):
    for y in (45.2, -37):                            # tall four-headed lot lights
        m.column(-.6, y, LOT, .42, .8, GRANITE, 8)
        m.column(-.6, y, LOT+.8, .17, 14.9, BLACK, 6, .1)
        for i in range(4):
            a = pi/4+i*pi/2
            m.box(-.6+.75*cos(a), y+.75*sin(a), LOT+15.6, 1.1, .42, .22, BLACK, a)
            if m.detail:
                m.box(-.6+.85*cos(a), y+.85*sin(a), LOT+15.55, .7, .32, .05, lit("ffe9c4"), a, top=False)
        m.light(-.6, y, LOT+15.4, 24, "ffdcae", True)
    if not m.detail:
        return
    z = LOT+.04
    def stall(x0, x1, y0, y1, along=False):
        pitch, y = 2.75, y0
        while y <= y1+.01:
            r = (y-.07, x0, y+.07, x1) if along else (x0, y-.07, x1, y+.07)
            m.quad((r[0], r[1], z), (r[2], r[1], z), (r[2], r[3], z), (r[0], r[3], z), LINE)
            y += pitch
    stall(34.6, 39.2, -60, 81)
    stall(-33.2, -28.6, 36, 70)
    stall(-33.2, -28.6, -60, -26)
    stall(-66.9, -62.6, -26, 32, True)
    for x, spans in ((20.5, [(-53, 73)]), (-.6, [(-53, -39), (-34.5, 42.5), (48, 70)]), (-17, [(-53, -26), (36, 66)])):
        for a, b in spans:
            stall(x-4.6, x+4.6, a, b)
            m.quad((x-.07, a, z+.03), (x+.07, a, z+.03), (x+.07, b, z+.03), (x-.07, b, z+.03), LINE)


def playground(m):
    x, y = 44.9, -5.6
    m.box(x, y, DECK, 6.6, 14.2, .07, "76787b", bottom=False)
    ring = [(x-3.3, y-7.1), (x+3.3, y-7.1), (x+3.3, y+7.1), (x-3.3, y+7.1)]
    for a, b in zip(ring, ring[1:]+ring[:1]):
        m.beam((*a, DECK+1.05), (*b, DECK+1.05), .06, TEAL, 4)
        if m.detail:
            n = round(hypot(b[0]-a[0], b[1]-a[1])/.6)
            for i in range(n):
                p = (a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n)
                m.wire((*p, DECK), (*p, DECK+1.05), .028, TEAL)
    # Post and deck climber with a slide, then a low panel cube.
    m.box(x, y+2.6, DECK+1.1, 1.5, 1.5, .12, "49617a")
    m.quad((x-.4, y+1.8, DECK+1.2), (x-.4, y-.9, DECK+.15), (x+.4, y-.9, DECK+.15), (x+.4, y+1.8, DECK+1.2), "e8b04b")
    m.box(x, y-3.9, DECK+.1, 1.3, 1.3, 1.2, "5aa5c8", bottom=False)
    if m.detail:
        for u in (-.75, .75):
            for v in (1.85, 3.35):
                m.column(x+u, y+v, DECK, .07, 2.5, "8e4a4f", 5)
            m.beam((x+u, y+1.85, DECK+2.3), (x+u, y+3.35, DECK+2.3), .045, "e8b04b", 4)
            m.column(x+u, y-3.2, DECK, .07, 1.6, "e2704a", 5)
            m.column(x+u, y-4.6, DECK, .07, 1.6, "e2704a", 5)


def station(m):
    """Brick comfort station with a deep porch under a hipped green roof."""
    base, eave, ridge = DECK, DECK+4.5, DECK+7.15
    def inset(d):
        out = []
        n = len(STATION)
        for i in range(n):
            (ax, ay), (bx, by), (cx, cy) = STATION[i-1], STATION[i], STATION[(i+1) % n]
            ux, uy = (bx-ax)/hypot(bx-ax, by-ay), (by-ay)/hypot(bx-ax, by-ay)
            vx, vy = (cx-bx)/hypot(cx-bx, cy-by), (cy-by)/hypot(cx-bx, cy-by)
            k = d/(1+ux*vx+uy*vy)
            out.append((bx+k*(-uy-vy), by+k*(ux+vx)))
        return out
    m.prism(inset(.25), base, base+.45, GRANITE, cap=pavers("d3cdc2"))
    core = inset(2.5)
    m.prism(core, base+.45, eave, WALL, cap=False)
    for i, w in enumerate(m.walls(core)):
        n = int(w.length//3.2)
        for j in range(n):
            s = w.length*(j+.5)/n
            if (i+j) % 3 == 1:
                w.panel(s, base+.45, 1.2, 2.3, "5f7d77", .05)
            else:
                w.panel(s, base+1.6, 1.5, 1.3, room_window("5f7480", *w.pt(s, 1.6)), .05)
    for w in m.walls(inset(.95)):
        n = max(1, round(w.length/3.9))
        for j in range(n):
            x, y = w.xy(w.length*j/n)
            m.box(x, y, base+.45, .72, .72, 3.6, WALL, w.angle, top=False, bottom=False)
            if m.detail:
                m.box(x, y, base+3.75, .9, .9, .3, WHITE, w.angle, top=False)
    m.sides(STATION, eave-.45, STATION, eave, TRIM)
    m.cap(STATION[::-1], eave-.45, WHITE)
    # Roof planes meet on a bent ridge. The outer corner ends in a gable.
    s = [(*p, eave) for p in STATION]
    a, b, c = (-43.4, 84.6, ridge), (-41.9, 91.8, ridge), (-29.6, 93.4, ridge)
    apex = (-46.35, 96.4, eave+2.05)
    back = (-42.9, 92.9, eave+2.35)
    for face in ([s[0], s[1], a], [s[1], s[2], b, a], [s[2], s[3], b], [s[3], s[4], c, b], [s[4], s[5], c],
                 [s[5], s[6], b, c], [s[6], back, b], [s[6], apex, back], [apex, s[7], back], [s[7], b, back], [s[7], s[0], a, b]):
        for i in range(1, len(face)-1):
            m.tri(face[0], face[i], face[i+1], ROOF)
    # White gable with a dark half-round light over the porch.
    w = m.wall(STATION[6], STATION[7])
    m.tri(s[6], s[7], apex, WHITE)
    centre = w.pt(w.length/2, eave+.32, .06)
    n = 10 if m.detail else 5
    arc = [w.pt(w.length/2-1.25*cos(pi*i/n), eave+.32+1.25*sin(pi*i/n), .06) for i in range(n+1)]
    for p, q in zip(arc, arc[1:]):
        m.tri(centre, q, p, glass("4a5f66"))
    if m.detail:
        for i in (2, 4, 6, 8):
            m.beam(w.pt(w.length/2, eave+.32, .1), w.pt(w.length/2-1.25*cos(pi*i/n), eave+.32+1.25*sin(pi*i/n), .1), .035, WHITE, 3)
        for p, q in ((s[6], apex), (s[7], apex)):
            m.beam(p, q, .13, TRIM, 4)
        for p, q in ((s[0], a), (s[1], a), (a, b), (b, c), (s[4], c), (s[5], c)):
            m.beam(p, q, .09, TRIM, 3)
    m.box(-39.5, 92.1, ridge-.35, 1.3, 1.3, .95, WHITE, bottom=False)
    m.column(-39.5, 92.1, ridge+.6, 1.05, .75, ROOF, 4, 0, phase=pi/4)
    for x, y in ((-46.5, 82), (-45.2, 95.2), (-30, 98)):
        m.light(x, y, eave-.6, 6, "ffc98f")


def entry(m):
    """Brick gateposts carrying plain steel arches, and the tall fence beside them."""
    y, base = 90.6, DECK
    for x, h in ((-5.2, 4.7), (6.2, 4.7), (-8.6, 3.7), (9.6, 3.7)):
        m.box(x, y, base-.2, 1.15, 1.15, .9, GRANITE, top=False, bottom=False)
        m.box(x, y, base+.7, .9, .9, h-.9, WALL, top=False, bottom=False)
        m.box(x, y, base+h-.2, 1.1, 1.1, .2, GRANITE)
        m.column(x, y, base+h, .55, .45, warm("ffd690"), 4, .08, phase=pi/4)
    n = 12 if m.detail else 6
    for x0, x1, z, rise in ((-4.8, 5.8, 3.7, 1.55), (-8.2, -5.6, 2.9, .9), (6.6, 9.2, 2.9, .9)):
        k = n if x1-x0 > 5 else n//2
        for lift in (0, .62) if x1-x0 > 5 else (0, .3):
            pts = [(x0+(x1-x0)*i/k, y, base+z+lift*(1 if x1-x0 > 5 else .8)+rise*(1-(2*i/k-1)**2)-(.45 if lift else 0)) for i in range(k+1)]
            m.rail(pts, .06, BLACK, 4 if m.detail else 3)
    posts = [(-21, y), (-14.8, y), (-8.6, y)], [(9.6, y), (14.6, y), (20.8, y), (27.2, y), (34, y), (40.6, y)], \
            [(14.6, y), (14.6, 85), (20.8, 85), (27.2, 85), (27.2, y)]
    seen = {(-8.6, y), (9.6, y)}
    for run in posts:
        for p in run:
            if p not in seen:
                seen.add(p)
                m.box(*p, base-.3, .75, .75, 3.7, WALL, top=GRANITE, bottom=False)
        for a, b in zip(run, run[1:]):
            for h in (.35, 2.75) if m.detail else (2.75,):
                m.beam((*a, base+h), (*b, base+h), .05, BLACK, 4 if m.detail else 3)
            if m.detail:
                k = round(hypot(b[0]-a[0], b[1]-a[1])/.45)
                for i in range(1, k):
                    p = (a[0]+(b[0]-a[0])*i/k, a[1]+(b[1]-a[1])*i/k)
                    m.wire((*p, base+.1), (*p, base+2.95), .025, BLACK)
    for x, w in ((11.9, 3.4), (30.6, 5)):
        m.box(x, 88.2, DECK, w, 3, .3, CURB, top=GRASS, bottom=False)


def build(m):
    deck(m)
    parapet(m)
    border(m)
    stage(m)
    parking(m)
    playground(m)
    station(m)
    entry(m)
