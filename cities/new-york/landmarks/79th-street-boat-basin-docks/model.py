"""79th Street Boat Basin, closed and empty before reconstruction.

Two fixed timber piers and the worn floating docks between them. Local x is
east and y north. Heights are above the river. The
floats follow the map's ground, which rises slightly toward the shore. Outlines follow the city pier
survey, without the finger docks that are gone in the 2024 aerial photo.
"""
from math import atan2, cos, hypot, pi, sin
from shapely import MultiPoint, Polygon, union_all
from art import lit, metal, water

FIX = 1.5            # fixed piers, level with the promenade on the map
ROOT = .35           # C pier where it meets the promenade, above local ground
FLOAT = .55          # main floating docks
FINGER = .46         # finger docks and loose floats

NEW = ("b5aa9b", "a99d8e", "aea293")            # A pier, rebuilt in 2016
OLD = ("9d948a", "8d847a", "968c80", "857c73")  # weathered timber
WET = ("8e877e", "7e776f", "888076", "757069")  # floating docks
GAP = "5a534c"
BEAM = "6a6057"
PILE = "5c534b"
CAP = "d9d8d2"
RIVER_BLUE, SHALLOW = water("2b87be"), water("3096c7")
STEEL = metal("4a5054")
ALLOY = metal("aab1b2")

# Fixed pier decks as (left start, left end, right end, right start).
A_PIER = [((18,42.05),(-12.9,42.1),(-12.9,38),(18,37.3)),
          ((-12.9,42.1),(-47.7,44.5),(-45.3,40),(-12.9,38)),
          ((-47.7,44.5),(-68,46.1),(-62.7,41.1),(-45.3,40)),
          ((-68,46.1),(-79.3,31.8),(-75.2,25.2),(-62.7,41.1))]
C_PIER = [((-36.8,-89),(-92.5,-15.7),(-98.8,-14.6),(-39.1,-93.5)),
          ((-92.5,-15.7),(-86.6,3.2),(-94.1,4.1),(-98.2,-8.7)),
          ((-98.2,-8.7),(-126.2,-28.4),(-122.9,-31.4),(-98.8,-14.6)),
          ((-126.2,-28.4),(-178.6,-109.9),(-174.7,-112.2),(-122.9,-31.4))]

# Floating docks: start, end, width.
MAIN = [((-7.3,-12.6),(15.25,31),2.4), ((-17.9,-18),(-55.4,2.7),2.8),
        ((-62.5,-1.6),(-55.6,11.1),4.5), ((-15.8,-29.7),(-33.2,-62.7),2.1),
        ((-33,-64.5),(-43.8,-59.2),2.4), ((-48,-72.4),(-44,-56),1.7),
        ((-51.3,-92.2),(-76.8,-129.2),2.2), ((-77.2,-129),(-84.5,-140.2),2.4),
        ((-82.2,-139.4),(-100,-168),2.2), ((-78.4,-127.8),(-141.3,-85.7),2.8),
        ((-101.8,-167),(-167.1,-130.2),2.4)]
FINGERS = [((3.1,8.7),(-3.3,12),1.3), ((-1.7,1.1),(-7.2,4.2),1.3), ((-6,-7),(-11.5,-4.2),2.4),
           ((-20.7,-36.7),(-27.9,-32.8),1.6), ((-27,-48.3),(-36.9,-43),1.2),
           ((-19.7,-19.5),(-21.5,-24.3),1.9),
           ((-83.8,-25.6),(-82.1,-16.9),1.5), ((-60.3,-55.8),(-56.6,-40.5),1.7),
           ((-86.4,-32.4),(-92.8,-37.3),1.9), ((-76.2,-45),(-83,-50.3),1.7),
           ((-66.4,-57.7),(-72.9,-63.1),1.7), ((-57.2,-69.5),(-64.4,-75.5),1.9),
           ((-48.8,-80.6),(-55.6,-85.7),1.9),
           ((-129.2,-91.9),(-121.1,-79.4),1.6), ((-131.9,-93.4),(-138.5,-103.5),1.3),
           ((-163.6,-131.2),(-158.2,-121),1.9), ((-164.8,-132.9),(-170.8,-144),1.8),
           ((-126.6,-151.7),(-120.8,-141.7),1.4), ((-105,-164),(-98.8,-153.6),1.4),
           ((-111.2,-163.3),(-116,-171.6),1.5), ((-90.6,-155.4),(-83,-160.4),2.1),
           ((-83.4,-163.6),(-80.6,-159.9),1.9)]
# Broken or drifting floats, placed by eye: center, length, width, turn in degrees.
LOOSE = [(-69.5,12.8,25,2.8,-25), (-72,3.6,23,2.7,-17), (-73,-.1,24,2.6,-17),
         (-68,7.6,12,3.1,-20), (-39,-4.4,7,1.4,-37), (-43.7,1,6,2,-9), (-21,-11,12,1.4,52),
         (9.8,26,7,3.1,32), (6.6,20.2,11,1.7,75), (-9.2,-7.8,5.4,2.3,-30),
         (-76.5,-32.5,7.5,1.7,-38), (-98.8,-38.5,7.5,2,66), (-77,-65.5,8,2,62),
         (-57.8,-94,8.5,2,72), (-39.3,-76.7,9.4,1.2,-54), (-37.8,-77.2,3.2,2.2,35),
         (-176.7,-128.4,31,2.3,-82), (-152.6,-144.8,13,3.3,-27), (-153,-133.2,8,2.2,-29),
         (-139.4,-142.6,12,1.1,-29), (-113.8,-154.4,5,1.5,-29), (-143.2,-149.7,4,2.4,68),
         (-139.4,-90.6,12,1,-35), (-121,-94.7,9,1.1,-35), (-109,-102.9,11,1.1,-35),
         (-94,-113,13,1.2,-35), (-83,-120.6,12,1.1,-35), (-119.8,-104,12,1.4,-35),
         (-104.8,-113.7,11,1.2,-35), (-87.4,-125.4,13,1.3,-35), (-83.6,-134.7,8,1.7,57)]
# Rows of guide piles standing in the empty slips, spaced by eye: start, end, count.
ROWS = [((-50,29),(-10,31),7), ((-47,10),(-27,-2.5),7), ((-52,-8),(-23,-24.5),8),
        ((-83,-9),(-66,-40),4), ((-54,-29),(-37,-60),4), ((-113,-39),(-72,-90),8),
        ((-134,-65),(-124,-79),3), ((-112,-78),(-75,-107),8), ((-148,-95),(-152,-103),2),
        ((-134,-107),(-94,-134),8), ((-141,-124),(-108,-142),6), ((-160,-155),(-120,-177),4)]


def mix(a, b, t):
    return tuple(p+(q-p)*t for p, q in zip(a, b))


def ccw(ring):
    turn = sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(ring, ring[1:]+ring[:1]))
    return ring if turn > 0 else ring[::-1]


def deck(m, a, b, c, d, z, thick, colors, step=1.1, seed=0, gaps=0, end=None):
    """Planks laid across a tapering run from height z to end. One face owns each plank."""
    end = z if end is None else end
    flip = ccw([a, b, c, d]) != [a, b, c, d]
    # Short edge pieces follow the ground as closely as the planks do.
    k = max(1, round(hypot(b[0]-a[0], b[1]-a[1])/(7 if m.detail else 12))) if m._drape else 1
    path = [(*mix(a, b, i/k), z+(end-z)*i/k) for i in range(k+1)]
    path += [(*mix(c, d, i/k), end+(z-end)*i/k) for i in range(k+1)]
    for u, v in zip(path, path[1:]+path[:1]):
        u, v = (v, u) if flip else (u, v)
        m.quad((*u[:2], u[2]-thick), (*v[:2], v[2]-thick), v, u, BEAM)
    n = max(1, round((hypot(b[0]-a[0], b[1]-a[1])+hypot(c[0]-d[0], c[1]-d[1]))/2/step)) if m.detail else 1
    for i in range(n):
        p, q = i/n, (i+1)/n
        k = (i*7+seed*5+(i*i)//3) % 23
        low = m.detail and gaps and k < gaps and 0 < i < n-1
        y, w = (z+(end-z)*t-(.2 if low else 0) for t in (p, q))
        face = [(*mix(a, b, p), y), (*mix(a, b, q), w), (*mix(d, c, q), w), (*mix(d, c, p), y)]
        if ccw([v[:2] for v in face]) != [v[:2] for v in face]:
            face.reverse()
        m.quad(*face, GAP if low else colors[k % len(colors)])


def strip(m, a, b, w, z, thick, colors, step=1.1, seed=0, gaps=0):
    length = hypot(b[0]-a[0], b[1]-a[1])
    nx, ny = -(b[1]-a[1])/length*w/2, (b[0]-a[0])/length*w/2
    deck(m, (a[0]+nx, a[1]+ny), (b[0]+nx, b[1]+ny), (b[0]-nx, b[1]-ny), (a[0]-nx, a[1]-ny),
         z, thick, colors, step, seed, gaps)


def pile(m, x, y, top, r=.17, white=False):
    m.column(x, y, -1, r if m.detail else r*1.15, top+1, PILE, 5 if m.detail else 3,
             cap=(CAP if white else PILE) if m.detail else False)


def curb(m, a, b, z=FIX, tint=BEAM):
    """Low timber along a pier edge, inset so it stands on the deck."""
    x, y = mix(a, b, .5)
    m.box(x, y, z, hypot(b[0]-a[0], b[1]-a[1])-.3, .22, .24, tint, atan2(b[1]-a[1], b[0]-a[0]), bottom=False)


def inset(a, b, c, d, s=.2):
    """Both long edges of a deck, moved toward its middle."""
    w = hypot(a[0]-d[0], a[1]-d[1])
    v = hypot(b[0]-c[0], b[1]-c[1])
    return (mix(a, d, s/w), mix(b, c, s/v)), (mix(d, a, s/w), mix(c, b, s/v))


def bents(m, a, b, c, d, step=4.6, every=2):
    n = max(1, round(hypot(b[0]-a[0], b[1]-a[1])/step))
    for i in range(0, n, 1 if m.detail else every):
        p, q = mix(a, b, (i+.5)/n), mix(d, c, (i+.5)/n)
        for t in (.04, .96):
            m.column(*mix(p, q, t), -1, .2, FIX+.55, PILE, 5 if m.detail else 3, cap=False)


def railing(m, a, b):
    length, turn = hypot(b[0]-a[0], b[1]-a[1]), atan2(b[1]-a[1], b[0]-a[0])
    m.beam((*a, FIX+1.08), (*b, FIX+1.08), .045 if m.detail else .07, STEEL, 4 if m.detail else 3)
    if m.detail:
        for h in (.3, .55, .8):
            m.wire((*a, FIX+h), (*b, FIX+h), .016, STEEL)
    n = max(1, round(length/2.4))
    for i in range(0, n+1, 1 if m.detail else 4):
        m.box(*mix(a, b, i/n), FIX, .09, .09, 1.08, STEEL, turn, bottom=False)


def lamp(m, x, y):
    m.column(x, y, FIX, .08, 3.7, STEEL, 6 if m.detail else 3, .055, cap=False)
    m.column(x, y, FIX+3.7, .13, .42, lit("ffe2b0"), 6 if m.detail else 4, .24, cap=False)
    m.column(x, y, FIX+4.12, .28, .26, STEEL, 6 if m.detail else 4, .05)
    m.light(x, y, FIX+3.8, 10, "ffc987", True)


def gangway(m, a, b, w=1.3):
    """Aluminium truss ramp from (x, y, z) to (x, y, z)."""
    length = hypot(b[0]-a[0], b[1]-a[1])
    nx, ny = -(b[1]-a[1])/length*w/2, (b[0]-a[0])/length*w/2
    def pt(t, s, h=0):
        x, y, z = mix(a, b, t)
        return x+nx*s, y+ny*s, z+h
    m.quad(pt(0, -1), pt(1, -1), pt(1, 1), pt(0, 1), "a5a6a0")
    for s in (-1, 1):
        for h in (0, 1):
            m.beam(pt(0, s, h), pt(1, s, h), .05, ALLOY, 4 if m.detail else 3)
        if m.detail:
            n = max(2, round(length/1.3))
            for i in range(n):
                m.beam(pt(i/n, s, i % 2), pt((i+1)/n, s, 1-i % 2), .03, ALLOY, 3)


def a_pier(m):
    root = [(24.6,28.6), (31.6,41.9), (18,42.05), (18,37.3)]
    m.sides(root, FIX-.45, root, FIX, BEAM)
    m.cap(root, FIX, NEW[0])
    tip = ccw([(-75.2,25.2), (-79.3,31.8), (-79,28)])
    m.prism(tip, FIX-.45, FIX, BEAM, NEW[1])
    for i, q in enumerate(A_PIER):
        deck(m, *q, FIX, .45, NEW, 1.25, i)
        bents(m, *q)
        curb(m, *inset(*q)[0])
        railing(m, *inset(*q, .25)[1])
    railing(m, (18.1,37.6), (24.4,29.1))
    for x, y in ((14,38.2), (-4,38.5), (-23,38.9), (-42,40.4), (-60,41.6), (-70.5,41.6)):
        lamp(m, x, y)
    for x, y in ((-68.8,46.7), (-80,31.8), (-79.6,27.4)):
        for u, v in ((0,0), (.42,.1), (.12,.44)):
            pile(m, x+u-.2, y+v-.1, FIX+1.3, .2)


def c_root(m):
    """Inner run of C pier. It climbs with the ground to meet the promenade."""
    a, b, c, d = C_PIER[0]
    deck(m, a, b, c, d, ROOT, .5, OLD, 1.25, 3, 1, FIX)
    n = 20 if m.detail else 10
    for i in range(n):
        t = (i+.5)/n
        for s in (.04, .96):
            m.column(*mix(mix(a, b, t), mix(d, c, t), s), -1, .2, level(t)+1.55, PILE, 5 if m.detail else 3, cap=False)
    for p, q in inset(a, b, c, d):
        k = 10 if m.detail else 5
        for i in range(k):
            m.beam((*mix(p, q, i/k), level(i/k)+.12), (*mix(p, q, (i+1)/k), level((i+1)/k)+.12), .14, BEAM, 4 if m.detail else 3)
    # Empty power pedestals along the berths.
    for i in range(11 if m.detail else 0):
        p, q = inset(a, b, c, d, .65)[i % 2]
        t = .1+.076*i
        m.box(*mix(p, q, t), level(t), .32, .32, .95, CAP, .92, bottom=False)


def level(t):
    return ROOT+(FIX-ROOT)*t


def c_pier(m):
    joint = ccw([(-98.8,-14.6), (-92.5,-15.7), (-98.2,-8.7)])
    m.cap(joint, FIX, OLD[0])
    for i, q in enumerate(C_PIER[1:]):
        deck(m, *q, FIX, .5, OLD, 1.25, i+4, 1)
        bents(m, *q)
        for edge in inset(*q):
            curb(m, *edge)
    # Timber wave screen hung below the river side of the outer arm.
    for a, b in (((-98.2,-8.7), (-126.2,-28.4)), ((-126.2,-28.4), (-178.6,-109.9))):
        length = hypot(b[0]-a[0], b[1]-a[1])
        ux, uy = (b[0]-a[0])/length, (b[1]-a[1])/length
        n = round(length/(.8 if m.detail else 4.8))
        for i in range(n):
            if m.detail and (i*5+i*i//4) % 17 == 0:
                continue
            x, y = mix(a, b, (i+.5)/n)
            w = length/n*(.72 if m.detail else .82)
            x, y = x+uy*.12, y-ux*.12
            m.box(x, y, -.6, w, .14, FIX+.5-(.12*(i % 3) if m.detail else .1), PILE if i % 4 else BEAM,
                  atan2(uy, ux), bottom=False)
    for x, y in ((-94.6,4.8), (-86.2,4), (-126.9,-28.2), (-179.2,-109.8), (-174.9,-112.9)):
        for u, v in ((0,0), (.42,.1), (.12,.44)):
            pile(m, x+u-.2, y+v-.1, FIX+1.2, .2)
    # Broken timber stacked on the north head, and stored mooring balls on the arm.
    for i in range(16 if m.detail else 5):
        t, s = .42+.5*((i*7) % 16)/16, .15+.7*((i*5) % 13)/13
        x, y = mix(mix((-92.5,-15.7), (-86.6,3.2), t), mix((-98.2,-8.7), (-94.1,4.1), t), s)
        m.box(x, y, FIX, 1.1+.25*(i % 5), .3+.2*(i % 3), .16+.1*(i % 4),
              ("b9b1a4", "77695c", "8b7d6e", "a5a29b")[i % 4], i*1.1, bottom=False)
    for i in range(28 if m.detail else 12):
        t = .56+.25*((i*13+3) % 28)/28
        x, y = mix(mix((-126.2,-28.4), (-178.6,-109.9), t), mix((-122.9,-31.4), (-174.7,-112.2), t),
                   .22+.56*((i*11) % 19)/19)
        r = .33 if m.detail else .5
        m.ellipsoid(x, y, FIX+r*.85, r, r, r, "e3a94a" if i % 4 == 0 else "ecebe5",
                    6 if m.detail else 4, 4 if m.detail else 2)


def floats(m):
    for i, (a, b, w) in enumerate(MAIN):
        strip(m, a, b, w, FLOAT-(.03 if i % 2 else 0), .55, WET, 1.3, i, 1)
        length = hypot(b[0]-a[0], b[1]-a[1])
        nx, ny = -(b[1]-a[1])/length, (b[0]-a[0])/length
        n = max(1, round(length/9))
        for j in range(n):
            x, y = mix(a, b, (j+.5)/n)
            s = (1 if j % 2 else -1)*(w/2+.2)
            pile(m, x+nx*s, y+ny*s, 2.7+.25*((i+j) % 3), white=True)
    for i, (a, b, w) in enumerate(FINGERS):
        strip(m, a, b, w, FINGER, .5, WET, 1.15, i+4, 1)
        ux, uy = mix((0,0), (b[0]-a[0], b[1]-a[1]), 1/hypot(b[0]-a[0], b[1]-a[1]))
        pile(m, b[0]+ux*.2, b[1]+uy*.2, 2.6+.2*(i % 3), white=i % 2 == 0)
    for i, (x, y, l, w, turn) in enumerate(LOOSE):
        t = turn*pi/180
        dx, dy = cos(t)*l/2, sin(t)*l/2
        strip(m, (x-dx, y-dy), (x+dx, y+dy), w, .3+.022*(i % 4), .4, WET[1:]+OLD[1:2], 1.3, i+9, 2)
    platform = ccw([(-17,-26), (-13.9,-19.9), (-8,-16.3), (-1,-20.1), (-6.9,-31.3), (-14.1,-27.3)])
    m.prism(platform, .1, .95, BEAM, OLD[2])


def ramps(m):
    # C pier to the south docks, the dockhouse to each side, and the shore to E dock.
    gangway(m, (-46.2,-84.7,.62), (-51.8,-92.9,FLOAT+.08))
    gangway(m, (-8.7,-15.7,.97), (-6.8,-11.6,FLOAT+.08))
    gangway(m, (-14.5,-27.6,.97), (-16.2,-30.6,FLOAT+.08))
    gangway(m, (-14.7,-20.2,.97), (-18.7,-17.8,FLOAT+.08))
    gangway(m, (-76.9,-163.6,.4), (-81.6,-161.2,FINGER+.08))


def river(m):
    slips = union_all([Polygon(q) for q in OPEN]).difference(
        union_all([Polygon(band(*d)) for d in MAIN+FINGERS]))
    for shape, tint in ((RIVER.difference(slips), RIVER_BLUE), (slips, SHALLOW)):
        for p in getattr(shape, 'geoms', [shape]):
            if p.area > .3:
                m.cap(ccw(list(p.exterior.coords[:-1])), .05, tint, [list(h.coords[:-1]) for h in p.interiors])


def water_piles(m):
    for k, (a, b, n) in enumerate(ROWS):
        for i in range(n):
            x, y = mix(a, b, i/(n-1))
            j = (i*5+k*3) % 7-3
            pile(m, x+.22*j, y-.16*j, 2.9+.17*((i*3+k) % 5), white=(i+k) % 3 > 0)
    # Icebreakers: raking pile clusters north of A pier.
    for i in range(8):
        x, y = 24-14.6*i, 67+.35*i
        for u, v in ((-1.5,.9), (-.5,1.1), (.5,1.1), (1.5,.9), (-.9,0), (.1,.1), (1,0), (.1,-1.1))[::1 if m.detail else 2]:
            m.beam((x+u*1.25, y+v*1.25, -1), (x+u*.5, y+v*.5, 2.5+.12*((i+int(u*2)) % 3)), .19, PILE, 5 if m.detail else 3)
        if m.detail:
            m.box(x, y+.1, 1.75, 2.5, 2, .22, BEAM)
        if i < 6:
            pile(m, x-9, y-6, 2.3, .28, True)


def band(a, b, w, grow=.5):
    """Convex strip around a surveyed dock, slightly wider than its deck."""
    length = hypot(b[0]-a[0], b[1]-a[1])
    ux, uy = (b[0]-a[0])/length, (b[1]-a[1])/length
    nx, ny, k = -uy*(w/2+grow), ux*(w/2+grow), grow+.3
    a, b = (a[0]-ux*k, a[1]-uy*k), (b[0]+ux*k, b[1]+uy*k)
    return ccw([(a[0]+nx, a[1]+ny), (b[0]+nx, b[1]+ny), (b[0]-nx, b[1]-ny), (a[0]-nx, a[1]-ny)])


def hull(points, grow=.3):
    ring = MultiPoint(points).convex_hull.buffer(grow, join_style='mitre').simplify(.05)
    return [(round(x, 2), round(y, 2)) for x, y in ring.exterior.coords[:-1]]


# Surveyed outline with no dock drawn on it. The first eight are finger docks
# missing from the 2024 aerial. The rest are small jogs beside docks.
GONE = [((-140.6,-87),(-147.8,-97.8),1.6), ((-153,-137),(-148,-127.8),1.8), ((-143.6,-142),(-138.8,-132.3),1.7),
        ((-134.9,-146.5),(-129.7,-136.9),1.5), ((-118.3,-156.5),(-113.6,-148.2),1.4),
        ((-110,-161),(-107.7,-157.2),1.5), ((-154.8,-138.3),(-161.1,-150.1),2.7),
        ((-136.4,-148.6),(-140.7,-156),1.9), ((-38,-73.6),(-37,-80.8),2), ((-42.3,-72.6),(-36.4,-80.7),1.6),
        ((-41.8,-79),(-36.5,-74.8),2.8),
        ((-21,-17.5),(-22,-24.3),2.4), ((-42.4,-82),(-40.6,-77.5),3), ((-82.9,-27.4),(-85.8,-23.7),1.6),
        ((-70.9,-42.5),(-74.5,-38.9),1.6), ((-58.8,-58.4),(-62,-55),1.6), ((-98.5,-168.2),(-103.5,-167.4),3.2),
        ((-94.2,3.6),(-87,3.9),2.4), ((-101.8,-167.2),(-125,-154.4),3.4), ((-98,-9.5),(-97.5,-13.6),3),
        ((-76.6,-127.3),(-111,-104.4),3.2), ((-51.6,-69),(-47.2,-74.6),1.6), ((-15.9,-27),(-14.2,-29.5),2.6),
        ((-17.8,-17.6),(-14,-20.6),3.2), ((-57,4.8),(-55,1.5),2.4), ((-12.9,-18.9),(-9.2,-12.6),4),
        ((-.9,-20.6),(-6.5,-31.3),1), ((-81.7,-137.6),(-80.2,-139.2),1.4), ((-91.8,-156.9),(-82,-163),2.4),
        ((-84,-157.6),(-79.6,-163),2.4), ((-98,-14.9),(-93,-12),3)]
# The park survey runs under the docks as raised lawn. Cut it back to the river.
CUTS = [hull(q) for q in A_PIER[:3]+C_PIER+[
    [(-68,46.1), (-79.3,31.8), (-79,28), (-75.2,25.2), (-62.7,41.1)],
    [(-17,-26), (-13.9,-19.9), (-8,-16.3), (-1.2,-20), (-6.9,-31.2), (-14.1,-27.3)],
    [(24.2,28.6), (31.2,41.6), (18,42.05), (18,37.3)], [(-44.4,-84.6), (-47.6,-82.6), (-53.2,-92.6), (-50.8,-94)]]
    ] + [band(*d) for d in MAIN+FINGERS+GONE]

# The river surface that fills those cuts, just above the survey's water.
RIVER = union_all([Polygon(q) for q in CUTS]).buffer(.1, join_style='mitre').simplify(.06)
OPEN = [band(*d, .6) for d in GONE[:8]]


PLACE = dict(name="79th Street Boat Basin", at=[-73.985,40.7862], angle=0, group="attraction",
             order=60, view=[-72,-72,1,17.3,52,40], anchor=[-60,-45,4], detail=105,
             area=[(-83,-172), (31,41), (-68,48), (-100,8), (-182,-108), (-178,-148), (-118,-176)],
             cut=CUTS,
             pierCut=[[(-81.8,-174.5), (31.3,41.35), (31,42.3), (-62,48.5), (-100,14),
                       (-188,-108), (-182,-150), (-122,-180)]])


def build(m):
    a_pier(m)
    c_pier(m)
    with m.drape():
        ramps(m)
        river(m)
        c_root(m)
        floats(m)
        water_piles(m)
