"""Brooklyn Bridge Park Pier 3. A concrete promenade runs round a raised garden
with a central lawn, groves, a hedge labyrinth and an open plaza. The pale blue
steel frame of the old warehouse still lines the garden.

Local x runs along the pier toward Brooklyn, y toward Pier 2. The outline is
surveyed. Everything inside it is laid out by eye.
"""
from math import atan2, cos, hypot, pi, sin
from random import Random
from art import leaf, lit, metal, scale
from details import shrub

G = 1.5            # promenade and plaza
P = G+.55          # raised garden
LAWN_Z = P+.12
PATH_Z = P+.24

CONCRETE = "c9c2b4"
PLAZA = "d6cfc0"
PATIO = "cfc3ac"
FASCIA = "a39c90"
CURB = "cfc8ba"
PILE = "6f675e"
ASPHALT = "8b8d90"
GRAVEL = "d6c7a5"
LAWN = "8cc063"
BED = "94a45f"
MOUND = ("86a058", "9aa662", "7f9a55")
HEDGE = leaf("5f9148")
BLUE = "8fc3d6"
RAIL = metal("6f797b")
POLE = metal("a8b0b2")
WOOD = "b08a62"
LOG = "a58d70"
RUST = "a5623f"
STONE = "b9b7b0"

DECK = [(-95.5,-51.1),(95.7,-50.5),(110.8,-49.4),(109.5,-40.2),(76.7,-40.9),(76.7,46.4),
        (96.6,46.1),(96.5,55.4),(-95,55.4),(-97.6,52.1),(-99.4,-47.5)]
MAIN = [(-95.5,-51.1),(76.7,-50.6),(76.7,55.4),(-95,55.4),(-97.6,52.1),(-99.4,-47.5)]
# The map's shore is higher at the north bridge than at the south one, so each
# bridge slopes gently to meet it. Corner order: pier south, shore, pier north.
NORTH_BRIDGE = [(76.7,46.4),(96.6,46.1),(96.5,55.4),(76.7,55.4)]
SOUTH_BRIDGE = [(76.7,-50.6),(110.8,-49.4),(109.5,-40.2),(76.7,-40.9)]
NORTH_END, SOUTH_END = 2.28, .55
GARDEN = [(-58,-40),(72,-40),(72,43),(-55,43),(-55,23),(-65,5),(-69,-15)]

WEST = [(-51,-40),(-54,-28),(-60,-14),(-59,0),(-49,14),(-45,27),(-46,43)]
NORTH = [(-45,27),(-30,23),(-8,26),(6,19),(17,11),(31,18),(48,25),(63,36),(68,43)]
EAST = [(31,18),(42,8),(45,-8),(48,-22),(57,-33),(60,-40)]
PATHS = [(WEST,4.2),(NORTH,3.8),(EAST,3.8)]

MEADOW = [(-47,-17),(-40,-25),(-22,-31),(-4,-31),(8,-35),(30,-36),(46,-34),(41,-22),(39,-6),
          (35,6),(20,6),(8,10),(-2,18),(-14,20),(-30,17),(-41,11),(-49,-2)]
SIDE = [(52,-20),(61,-14),(64,4),(60,17),(52,16),(51,0)]
# Planted mounds that push into the lawn.
MOUNDS = [
    [(-46,-20),(-37,-21),(-29,-17),(-27,-23),(-36,-29),(-46,-29)],
    [(-23,22),(-20,12),(-15,10),(-11,14),(-10,21)],
    [(-42,16),(-37,9),(-31,10),(-30,18)],
    [(3,18),(2,9),(9,3),(18,3),(24,8),(17,10)],
    [(12,-17),(16,-10),(22,-6),(30,-8),(31,-14),(23,-18),(21,-27),(14,-28)],
    [(2,-14),(6,-10),(10,-15),(7,-21),(2,-20)],
    [(-9,-36),(-7,-27),(2,-25),(9,-30),(10,-37)],
    [(32,-24),(37,-22),(39,-30),(34,-33)],
]
# Planting islands beside the plaza and among the picnic tables.
ISLANDS = [
    [(-59,41),(-61,33),(-58,24),(-55.6,24),(-55.6,41)],
    [(-86,24),(-81,25),(-80,14),(-82,5),(-87,6)],
    [(-86,2),(-80,3),(-77,-6),(-80,-16),(-86,-15)],
    [(-75,4),(-68,8),(-66.5,2),(-69,-6),(-74,-4)],
    [(-86,-19),(-80,-20),(-79,-26),(-86,-27)],
    [(-75,-17),(-70.5,-15),(-68,-25),(-74,-26)],
    [(-86,-31),(-77,-32),(-66,-34),(-60,-33),(-59.5,-39.5),(-86,-39.5)],
]

PLACE = dict(name="Brooklyn Bridge Park Pier 3", at=[-73.9997,40.69795], angle=-24.56,
             group="park", order=30, anchor=[-12,-5,5], view=[-8,0,2,17.75,56,62], detail=110,
             area=DECK,
             clear=[DECK],
             pierCut=[[(-100.5,-52),(77.2,-52),(77.2,56),(-100.5,56)],
                      [(77,45.4),(98,45.4),(98,56),(77,56)],
                      [(77,-52),(112,-52),(112,-39.4),(77,-39.4)]])


def mix(a, b, t):
    return tuple(p+(q-p)*t for p, q in zip(a, b))


def inside(p, ring):
    x, y = p
    hit = False
    for (a, b), (c, d) in zip(ring, ring[1:]+ring[:1]):
        if (b > y) != (d > y) and x < (c-a)*(y-b)/(d-b)+a:
            hit = not hit
    return hit


def distance(p, path):
    best = 1e9
    for a, b in zip(path, path[1:]):
        u, v = b[0]-a[0], b[1]-a[1]
        t = max(0, min(1, ((p[0]-a[0])*u+(p[1]-a[1])*v)/(u*u+v*v)))
        best = min(best, hypot(p[0]-a[0]-u*t, p[1]-a[1]-v*t))
    return best


def smooth(points, loop=False, n=3):
    """Catmull-Rom curve through hand-placed points."""
    out, k = [], len(points)
    for i in range(k if loop else k-1):
        def at(j):
            return points[j % k] if loop else points[max(0, min(k-1, j))]
        a, b, c, d = at(i-1), at(i), at(i+1), at(i+2)
        for s in range(n):
            t = s/n
            out.append(tuple(.5*(2*q+(r-p)*t+(2*p-5*q+4*r-s2)*t*t+(3*q-p-3*r+s2)*t**3)
                             for p, q, r, s2 in zip(a, b, c, d)))
    return out if loop else out+[points[-1]]


def ccw(ring):
    area = sum(a*d-b*c for (a, b), (c, d) in zip(ring, ring[1:]+ring[:1]))
    return ring if area > 0 else ring[::-1]


def offset(path, w):
    left, right = [], []
    for i, (x, y) in enumerate(path):
        a, b = path[max(0, i-1)], path[min(len(path)-1, i+1)]
        k = hypot(b[0]-a[0], b[1]-a[1])
        u, v = (b[0]-a[0])/k*w/2, (b[1]-a[1])/k*w/2
        left.append((x-v, y+u))
        right.append((x+v, y-u))
    return left, right


def ribbon(m, path, w, z, tint):
    left, right = offset(path, w)
    for i in range(len(path)-1):
        m.quad((*right[i], z), (*right[i+1], z), (*left[i+1], z), (*left[i], z), tint)


def hedge(m, path, z, h, w=.9):
    left, right = offset(path, w)
    m.prism(ccw(right+left[::-1]), z, z+h, HEDGE)


def mound(m, ring, z, h, tint):
    ring = ccw(smooth(ring, True, 3 if m.detail else 1))
    x = sum(p[0] for p in ring)/len(ring)
    y = sum(p[1] for p in ring)/len(ring)
    m.prism(ring, z, z+h, tint, roof=scale(ring, .74, x, y))


def deck_height(x, y):
    if x <= 76.8:
        return G
    if y > 0:
        return G+(NORTH_END-G)*min(1, (x-76.7)/19.8)
    return G+(SOUTH_END-G)*min(1, (x-76.7)/33)


def bridge(m, ring):
    top = [(x, y, deck_height(x, y)) for x, y in ring]
    low = [(x, y, z-.9) for x, y, z in top]
    m.quad(*top, CONCRETE)
    m.quad(*low[::-1], FASCIA)
    for i in range(4):
        j = (i+1) % 4
        m.quad(low[i], low[j], top[j], top[i], FASCIA)


def fence(m, path):
    for a, b in zip(path, path[1:]):
        length = hypot(b[0]-a[0], b[1]-a[1])
        turn = atan2(b[1]-a[1], b[0]-a[0])
        za, zb = deck_height(*a), deck_height(*b)
        m.beam((*a, za+1.1), (*b, zb+1.1), .05 if m.detail else .08, RAIL, 3)
        if m.detail:
            for h in (.3, .57, .84):
                m.wire((*a, za+h), (*b, zb+h), .015, RAIL)
        n = max(1, round(length/(3 if m.detail else 12)))
        for i in range(n):
            m.box(*mix(a, b, i/n), za+(zb-za)*i/n, .1, .1, 1.1, RAIL, turn, top=False, bottom=False)


def frame(m, a, b, n, top=G+6.2):
    """Bare warehouse steel: a row of posts under one long beam."""
    turn = atan2(b[1]-a[1], b[0]-a[0])
    length = hypot(b[0]-a[0], b[1]-a[1])
    for i in range(0, n+1, 1 if m.detail else 2):
        m.box(*mix(a, b, i/n), G, .34, .3, top-G, BLUE, turn, top=False, bottom=False)
    m.box(*mix(a, b, .5), top, length+.34, .42, .42, BLUE, turn)


def lamp(m, x, y, z, turn, h=9):
    """Tall galvanized pole with a short arm and two flat heads."""
    m.column(x, y, z, .11, h, POLE, 6 if m.detail else 3, .08, cap=False)
    u, v = cos(turn), sin(turn)
    m.beam((x, y, z+h-.5), (x+u*1.7, y+v*1.7, z+h-.1), .05, POLE, 3)
    for r in (1.5, 2.2) if m.detail else (1.8,):
        m.box(x+u*r, y+v*r, z+h-.2, .5, .32, .12, lit("ffe7bd"), turn, top=POLE)
    m.light(x+u*1.8, y+v*1.8, z+h-.3, 13, "ffc987", True)


def bench(m, x, y, z, turn, w=2.4):
    m.box(x, y, z+.36, w, .55, .1, WOOD, turn)
    if m.detail:
        for s in (-1, 1):
            m.box(x+s*.36*w*cos(turn), y+s*.36*w*sin(turn), z, .1, .45, .36, RAIL, turn, top=False, bottom=False)


def table(m, x, y, z, turn):
    m.box(x, y, z+.68, 1.9, .8, .08, WOOD, turn)
    if m.detail:
        m.box(x, y, z, .9, .12, .68, WOOD, turn, top=False, bottom=False)
        for s in (-1, 1):
            m.box(x-s*.75*sin(turn), y+s*.75*cos(turn), z+.38, 1.9, .28, .07, WOOD, turn)


def chair(m, x, y, z, turn, tint):
    u, v = cos(turn), sin(turn)
    m.box(x, y, z+.28, .65, .65, .1, tint, turn)
    m.beam((x-u*.3, y-v*.3, z+.3), (x-u*.62, y-v*.62, z+1.05), .2, tint, 4)


def structure(m):
    m.prism(MAIN, .55, G, FASCIA, CONCRETE, bottom=True)
    bridge(m, NORTH_BRIDGE)
    bridge(m, SOUTH_BRIDGE)
    # Pile bents show below the edge of the deck.
    step = 6 if m.detail else 18
    r = .3
    for y in (-50, 54.3):
        for i in range(int(168/step)+1):
            m.column(-94+step*i, y, -1.2, r, 1.85, PILE, 5, cap=False)
    for x in (-97, 75.6):
        for i in range(int(84/step)+1):
            m.column(x, -40+step*i, -1.2, r, 1.85, PILE, 5, cap=False)
    fence(m, [(96.4,55.1),(76.7,55.1),(-94.8,55.1),(-97.3,52),(-99.1,-47.4),(-95.4,-50.8),(76.7,-50.3),(110.6,-49.1)])
    fence(m, [(96.4,46.4),(76.4,46.7),(76.4,-41.1),(109.3,-40.5)])


def garden(m):
    m.prism(GARDEN, G, P, CURB, BED)
    m.cap(smooth(MEADOW, True, 3 if m.detail else 2), LAWN_Z, LAWN)
    m.cap(smooth(SIDE, True, 3 if m.detail else 1), LAWN_Z, LAWN)
    # Gravel floor of the labyrinth, between the north path and the steel frame.
    m.cap(ccw(smooth([(-32,40),(-31,31),(-10,32),(8,27),(18,20),(30,24),(44,30),(54,36),(55,41),(20,41.5)], True, 2)),
          LAWN_Z, GRAVEL)
    for i, (path, w) in enumerate(PATHS):
        ribbon(m, smooth(path, False, 4 if m.detail else 2), w, PATH_Z+.02*i, ASPHALT)
    for i, ring in enumerate(MOUNDS):
        mound(m, ring, LAWN_Z-.05, .75, MOUND[i % 3])
    # Broad steps and ramps down to the promenade and the plaza.
    for x, y, w, turn in ((-46,43,4.6,pi/2),(-51,-40,4.6,-pi/2),(60,-40,4.2,-pi/2),(68,43,4,pi/2),
                          (-59.8,13.2,5,2.62)):
        u, v = cos(turn), sin(turn)
        for i in range(4 if m.detail else 2):
            k = i if m.detail else 2*i
            top = PATH_Z-.19*(k+.5)
            m.box(x+u*.55*(k+.3), y+v*.55*(k+.3), G, .56 if m.detail else 1.1, w, top-G, CURB, turn, bottom=False)
    ribbon(m, [(-52,9.5),(-59.6,13.1)], 4, PATH_Z+.05, ASPHALT)


def plaza(m):
    m.cap([(-87.5,-39.7),(-59,-39.7),(-70,-15),(-66,5),(-56,23),(-56,42.8),(-87.5,42.8)], G+.07, PLAZA)
    m.cap(ccw(smooth([(-79,2),(-71,-6),(-73,-15),(-76,-30),(-68,-31),(-72,-27),(-79,-19),(-79,-8)], True, 1)), G+.14, PATIO)
    for i, ring in enumerate(ISLANDS):
        mound(m, ring, G+.05, .65, MOUND[(i+1) % 3])
    if m.detail:
        # Score lines in the slab.
        for x in (-80,-72,-64):
            m.box(x, 33.5, G+.07, .12, 16, .05, "c4bbab", bottom=False)
        for y in (27,34):
            m.box(-73, y, G+.07, 17, .12, .05, "c4bbab", bottom=False)


def arc(x, y, r, a, b, n):
    return [(x+r*cos(a+(b-a)*i/n), y+r*sin(a+(b-a)*i/n)) for i in range(n+1)]


def labyrinth(m):
    n = 9 if m.detail else 4
    z = LAWN_Z-.03
    for x, y, r, a, b, h in ((-22,35.5,3.4,.5,5.4,1.2),(-8,36.5,3.6,2.4,7.6,1.5),(3,33.5,3.4,-.6,4,1.1),
                             (12,37,3.2,3.4,8.4,1.6),(20,30.5,4.4,1,5.6,1.3),(20,30.5,2.4,-2,2.2,1),
                             (30,36.6,3.7,2,7.2,1.7),(31.5,28.6,3,-1,3.4,1.2),(40.5,35,4.1,.7,5.3,1.4),
                             (40.5,35,2.1,-2.2,1.8,1),(49.5,37.6,2.8,2.3,7.3,1.6)):
        hedge(m, arc(x, y, r, a, b, n), z, h)
    for x, y in ((-1.5,38.4),(.3,39.3),(1.9,38.2),(25,34),(26.2,32.7),(35.8,31.8)):
        # Salvaged mooring bollards.
        m.lathe(x, y, [(.34,z),(.24,z+.6),(.42,z+.85),(0,z+.98)], RUST, 7 if m.detail else 4)
    for x, y, t in ((-15,37.5,.2),(-13.5,33.4,1.1),(6.8,38.8,.5),(16,33.5,2),(45.5,33,.4)):
        table(m, x, y, z, t)
    if m.detail:
        # A plain curved seat of stone blocks.
        for i in range(7):
            t = .3+.42*i
            m.box(-22+2*cos(t), 35.5+2*sin(t), z, .8, .5, .5, STONE, t+pi/2, bottom=False)
        for s in (-.45,.45):
            m.beam((5,30+s,z+.05),(14,26.6+s,z+.05),.05,RUST,3)


def furniture(m):
    tints = ("e8e4d8","c9604a","5f9bb0")
    for i, (x, y, t) in enumerate(((-77.5,-1,.4),(-76.8,-10,1.2),(-77.5,-22,.1),(-77,-28.5,1.7),(-66,-30,.6),(-72.4,-9.5,2.2))):
        table(m, x, y, G+.1, t)
        if m.detail:
            chair(m, x+1.9, y+1.7, G+.1, t+2, tints[i % 3])
            chair(m, x+.3, y+2.5, G+.1, t+4, tints[(i+1) % 3])
    for x, y, t in ((-36,-15.5,.3),(-25,-26.5,-.2),(9,-8,.9),(-2,-22.5,.2),(28,-3.5,-.3),(-6,9,.4)):
        # Locust logs lie round the lawn.
        m.beam((x-2*cos(t),y-2*sin(t),LAWN_Z+.24),(x+2*cos(t),y+2*sin(t),LAWN_Z+.24),.26,LOG,6 if m.detail else 4)
    for i in range(13):
        bench(m, -78+12*i, -43.6, G, 0)
        if i < 12:
            bench(m, -72+12*i, 46.2, G, 0)
    for y in (-28,-14,14,28):
        bench(m, -90, y, G, pi/2)
    for i in range(7):
        lamp(m, -78+24*i, -42.6, G, -pi/2)
        lamp(m, -84+24*i, 45.2, G, pi/2)
    for y in (-30,0,30):
        lamp(m, -89.3, y, G, pi)
    for x, y, t in ((-63,-10,0),(-41,28.5,-.5),(8,15.8,.6),(41.5,-12,0),(35,23,-1)):
        lamp(m, x, y, P, t, 6)


def steel(m):
    frame(m, (-89,44.1), (74.2,44.1), 28)
    frame(m, (-89,-41.2), (74.2,-41.2), 28)
    frame(m, (-89,-41.2), (-89,6), 8)
    for y in (13,20,27,34):
        m.box(-89, y, G, .34, .3, 4.6, BLUE, bottom=False)


def planting(m):
    """Evergreens shelter the west side, looser deciduous groves stand inland."""
    rnd = Random(3)
    evergreen = ("cedar","pine","juniper","spruce")
    broad = ("birch","honeylocust","oak","sweetgum","serviceberry","birch")
    lawns = [smooth(MEADOW, True, 2), smooth(SIDE, True, 2)]
    trees = []
    for i in range(33):
        for j in range(18):
            p = (-88+5*i+rnd.uniform(-1.7,1.7), -39+4.9*j+rnd.uniform(-1.7,1.7))
            low = next((r for r in ISLANDS if inside(p, r)), None)
            bump = next((r for r in MOUNDS if inside(p, r)), None)
            h = rnd.uniform(4.2,7.4)
            pick = rnd.random()
            if low:
                base = G+.45
            elif inside(p, GARDEN) and -38.6 < p[1] < 41.8 and p[0] < 70.5:
                if any(distance(p, path) < w/2+1.3 for path, w in PATHS) or distance(p, [(-50,8.5),(-62,14.4)]) < 3.4:
                    continue
                if not bump and any(inside(p, r) for r in lawns):
                    continue
                if -33 < p[0] < 55 and p[1] > 27 and pick < .5:
                    continue
                base = P+(.45 if bump else 0)
            else:
                continue
            green = pick < (.85 if p[0] < -42 else .3)
            kinds = evergreen if green else broad
            trees.append((*p, base, h, kinds[rnd.randrange(len(kinds))]))
    for t in trees:
        m.tree(*t)
    if m.detail:
        for ring, z in [(r, LAWN_Z+.2) for r in MOUNDS]+[(r, G+.3) for r in ISLANDS]:
            cx, cy = (sum(p[k] for p in ring)/len(ring) for k in (0, 1))
            for i, p in enumerate(ring):
                q = mix(p, ring[(i+1) % len(ring)], .35)
                shrub(m, *mix(q, (cx, cy), .22), z, .55+.12*(i % 3), leaf(("6f9b4c","8aa253","a3a35c")[i % 3]), 5)


def build(m):
    structure(m)
    garden(m)
    plaza(m)
    labyrinth(m)
    furniture(m)
    steel(m)
    planting(m)
