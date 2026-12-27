"""Pier 45, the Christopher Street Pier in Hudson River Park.

Local x runs along the pier toward Manhattan and y points north across it.
Heights are above the river. The survey outline sets the deck; the lawn, groves
and three fabric canopies are laid out inside it by eye.
"""
from math import atan2, cos, hypot, pi, radians, sin
from art import leaf, lit, metal, pavers, spray, water
from details import shrub

G = 1.6                         # deck, about .55 m under its surveyed height
SOUTH, NORTH, WEST = -15, 14.6, -130
EAST = ((129.9, SOUTH), (131.5, NORTH))
GROVE = -98.5                   # paving begins here, boardwalk lies west of it
WOOD_END = 80
SILL, SHORE = 126, 1.02         # the deck slopes down to the esplanade from here
RING = (111, 1.6)               # middle of the horseshoe canopy

WOOD = ("a4988b", "978b7f", "aea294")
FRESH = ("b98f76", "ad846c")
PAVE = pavers("cbc8c0")
BAND = pavers("a5a5a2")
CONCRETE = "d8d3c7"
FASCIA = "a39d91"
PILE = "5d564d"
SHADE = water("2c6f87")
LAWN = "7fae58"
BED = "7f9258"
FABRIC = "f7f4ea"
UNDER = "d9d8cf"
STEEL = metal("b3bcbe")
RAIL = metal("a9aca6")
LAMP = metal("9fb8ae")
IRON = "3a3d40"
SEAT = "a59a8c"

PLACE = dict(name="Pier 45", at=[-74.01246, 40.73318], angle=-1.1, group="park", order=20,
             anchor=[0, 0, 5], view=[14, 0, 2, 17.35, 55, 22], detail=100,
             area=[(WEST, SOUTH), EAST[0], EAST[1], (WEST, NORTH)],
             clear=[[(WEST-.5, SOUTH-.5), (129.6, SOUTH-.5), (131, NORTH+.4), (WEST-.5, NORTH+.4)]],
             pierCut=[[(WEST-1, SOUTH-.8), (130.2, SOUTH-.8), (131.9, NORTH+.7), (WEST-1, NORTH+.7)],
                      [(79, -38), (91, -38), (91, -15.7), (79, -15.7)]])


def spline(points, n):
    """Smooth curve through a few control points."""
    out = []
    for i in range(len(points)-1):
        p, q = points[i], points[i+1]
        o, r = points[max(i-1, 0)], points[min(i+2, len(points)-1)]
        for j in range(n):
            t = j/n
            out.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)
                             for a, b, c, d in zip(o, p, q, r)))
    return out+[points[-1]]


CREST = [(-65, -6.5), (-62, -1), (-55, 5.5), (-46, 8), (-42, 6), (-36, 4), (-30, 6), (-26, 8.5),
         (-15, 8.4), (-4, 7), (8, 7.6), (20, 5.6), (32, 3.6), (43, 5.4), (53, 8), (63, 7.4),
         (73, 3), (79, -3), (81, -7)]


def cove(x):
    """The boardwalk swells into the lawn under the middle canopy."""
    t = abs(x+11)/20
    return -8.2+(5.4*(1-t*t)**1.0 if t < 1 else 0)


def split(x):
    """Where the timber deck meets paving or lawn at this station."""
    if x < GROVE:
        return NORTH
    if x < -78:
        t = (x-GROVE)/(-78-GROVE)
        return -8.2+16*(1-t)**2.4
    return cove(x)+(.3 if x > -64 else 0)


def strip(m, x0, x1, tint, wood):
    lo0, lo1 = (SOUTH, SOUTH) if wood else (split(x0+.001), split(x1-.001))
    hi0, hi1 = (split(x0+.001), split(x1-.001)) if wood else (NORTH, NORTH)
    m.quad((x0, lo0, G), (x1, lo1, G), (x1, hi1, G), (x0, hi0, G), tint)


def deck(m):
    fine = m.detail
    # Timber boards west and south, granite-toned pavers east and north.
    n = 150 if fine else 24
    for a, b in ((WEST, -120), (-120, GROVE), (GROVE, -78), (-78, -31), (-31, 9), (9, WOOD_END)):
        k = max(1, round(n*(b-a)/210)) if fine or a in (GROVE, -31) else 1
        for i in range(k):
            x0, x1 = a+(b-a)*i/k, a+(b-a)*(i+1)/k
            tone = FRESH if a == WEST else WOOD
            strip(m, x0, x1, tone[i*7 % len(tone)] if fine else tone[0], True)
    xs = [GROVE+(GROVE+78)*-i/6 for i in range(7)]
    x = -78
    while x < WOOD_END-1:
        xs += [x+.9, min(x+7.9, WOOD_END)] if fine else [min(x+31.6, WOOD_END)]
        x += 7.9 if fine else 31.6
    for i, (a, b) in enumerate(zip(xs, xs[1:])):
        strip(m, a, b, BAND if fine and i > 5 and i % 2 == 0 else PAVE, False)
    x = WOOD_END
    while x < SILL:
        w = 1 if fine else SILL-WOOD_END
        m.quad((x, SOUTH, G), (x+w, SOUTH, G), (x+w, NORTH, G), (x, NORTH, G), BAND if fine else PAVE)
        if fine:
            e = min(x+8, SILL)
            m.quad((x+w, SOUTH, G), (e, SOUTH, G), (e, NORTH, G), (x+w, NORTH, G), PAVE)
        x += 8 if fine else 48
    # A gentle dark sill eases the deck down to the map's esplanade.
    m.quad((SILL, SOUTH, G), (*EAST[0], SHORE), (*EAST[1], SHORE), (SILL, NORTH, G), BAND)
    m.quad((SILL, SOUTH, .3), (*EAST[0], .3), (*EAST[0], SHORE), (SILL, SOUTH, G), FASCIA)
    m.quad((*EAST[1], .3), (SILL, NORTH, .3), (SILL, NORTH, G), (*EAST[1], SHORE), FASCIA)
    m.quad((*EAST[0], .3), (*EAST[1], .3), (*EAST[1], SHORE), (*EAST[0], SHORE), FASCIA)
    # Concrete edge beam on rows of piles, with the river dark beneath.
    ring = [(WEST, SOUTH), (SILL, SOUTH), (SILL, NORTH), (WEST, NORTH)]
    m.sides(ring, G-.62, ring, G, FASCIA)
    m.cap(ring[::-1], G-.62, "6d675f")
    m.quad((WEST-.4, SOUTH-.4, .12), (129.4, SOUTH-.4, .12), (131, NORTH+.6, .12), (WEST-.4, NORTH+.6, .12), SHADE)
    for y in (SOUTH+.28, NORTH-.28):
        m.box((WEST+SILL)/2, y, G, SILL-WEST, .5, .1, CONCRETE, bottom=False)
    m.box(WEST+.28, 0, G, .5, 28.4, .1, CONCRETE, bottom=False)
    step = 3.5 if fine else 14
    for i in range(int(252/step)+1):
        for y in (SOUTH+.5, NORTH-.5):
            m.column(-128.5+step*i, y, -.8, .24 if fine else .4, G+.25, PILE, 5 if fine else 3, cap=False)
    for i in range(9 if fine else 3):
        m.column(WEST+.5, -13+(3.2 if fine else 12.8)*i, -.8, .24, G+.25, PILE, 5 if fine else 3, cap=False)


def railing(m, path, z=G+.1):
    """Tapered posts, a round top rail and four slim lines below."""
    for a, b in zip(path, path[1:]):
        length, turn = hypot(b[0]-a[0], b[1]-a[1]), atan2(b[1]-a[1], b[0]-a[0])
        m.beam((*a, z+1.05), (*b, z+1.05), .055 if m.detail else .09, RAIL, 4 if m.detail else 3)
        if m.detail:
            for h in (.2, .4, .6, .8):
                m.wire((*a, z+h), (*b, z+h), .018, RAIL)
        n = max(1, round(length/(2.6 if m.detail else 15)))
        for i in range(n):
            x, y = (p+(q-p)*(i+.5)/n for p, q in zip(a, b))
            m.box(x, y, z, .13, .2, 1, RAIL, turn, top=False, bottom=False)


def lawn(m):
    top = spline(CREST, 4 if m.detail else 1)
    k = 14 if m.detail else 5
    south = [(-64.5, -8.2), (-31, -8.2)]+[(x, cove(x)) for x in (-31+40*i/k for i in range(1, k))]
    south += [(9, -8.2), (80.5, -8.2)]
    ring = south+top[::-1]
    m.prism(ring, G-.05, G+.2, CONCRETE, cap=LAWN)
    if m.detail:
        # The narrow curb between the grass and the promenade.
        for a, b in zip(ring, ring[1:]+ring[:1]):
            length = hypot(b[0]-a[0], b[1]-a[1])
            if length > .05:
                nx, ny = -(b[1]-a[1])/length*.28, (b[0]-a[0])/length*.28
                m.quad((*a, G+.23), (*b, G+.23), (b[0]+nx, b[1]+ny, G+.23), (a[0]+nx, a[1]+ny, G+.23), CONCRETE)
    # Curved concrete seat walls with timber tops.
    whole = spline(CREST, 4 if m.detail else 1)
    runs = [[p for p in whole if a <= p[0] <= b] for a, b in ((-56, -45.5), (-42.5, -29.5), (-26.5, 9), (42.5, 73.5))]
    runs.append([(21+4*i, 9.4-.045*(4*i-9)**2*.35) for i in range(5)])
    for run in runs:
        side = [], []
        for i, p in enumerate(run):
            a, b = run[max(i-1, 0)], run[min(i+1, len(run)-1)]
            d = hypot(b[0]-a[0], b[1]-a[1])
            for s, line in zip((-.38, .38), side):
                line.append((p[0]-(b[1]-a[1])/d*s, p[1]+(b[0]-a[0])/d*s))
        m.prism(side[0]+side[1][::-1], G, G+.62, "bcb6a9", cap=SEAT)


def mast(m, x, y, h, lean=(0, 0)):
    m.beam((x, y, G), (x+lean[0], y+lean[1], G+h), .15 if m.detail else .2, STEEL, 7 if m.detail else 3, .11)


def sail(m, a, b, sag=.5):
    """Taut fabric between two ribs. A rib runs inner, middle, outer; edges scallop."""
    mid = []
    for i, (p, q) in enumerate(zip(a, b)):
        c = [(u+v)/2 for u, v in zip(p, q)]
        o = [(u+v)/2 for u, v in zip(a[1], b[1])]
        pull = 0 if i == 1 else .2
        mid.append((c[0]+(o[0]-c[0])*pull, c[1]+(o[1]-c[1])*pull, c[2]-(sag if i == 1 else .15)))
    for r, s in ((a, mid), (mid, b)):
        for i in (0, 1):
            f = (r[i], s[i], s[i+1], r[i+1])
            cross = (f[1][0]-f[0][0])*(f[2][1]-f[0][1])-(f[1][1]-f[0][1])*(f[2][0]-f[0][0])
            f = f if cross > 0 else f[::-1]
            m.quad(*f, FABRIC)
            if m.detail:
                m.quad(*[(x, y, z-.05) for x, y, z in (f[0], f[3], f[2], f[1])], UNDER)


def canopy(m, ribs):
    """Row of masts with stays holding fabric bays at half height."""
    for i, (x, y, dx, dy, inner, outer) in enumerate(ribs):
        mast(m, x, y, 7.6)
        ends = [(x-dx*inner, y-dy*inner, G+3.55), (x+dx*outer, y+dy*outer, G+3.3)]
        if m.detail:
            m.beam(ends[0], (x, y, G+3.75), .06, STEEL, 4)
            m.beam((x, y, G+3.75), ends[1], .06, STEEL, 4)
            for e in ends:
                m.wire((x, y, G+7.4), e, .025, STEEL)
        if i % 3 == 1:
            m.light(x, y, G+3.1, 9, "ffe0b4", False)
    lines = [[(x-dx*a, y-dy*a, G+3.6), (x, y, G+4.05), (x+dx*b, y+dy*b, G+3.35)] for x, y, dx, dy, a, b in ribs]
    for a, b in zip(lines, lines[1:]):
        sail(m, a, b)


def shades(m):
    # Seven masts beside the middle of the lawn.
    canopy(m, [(-28+5.6*i, -6.2+1.1*sin(i*pi/1.5+.6), .12*(-1)**i, -1, 2.7, 2.7) for i in range(7)])
    # Horseshoe of nine bays around the spray court, trailing out to the west.
    ribs = []
    for i in range(10):
        a = radians(103-30*i)
        r = 9.4+max(0, i-6)*1.45
        ribs.append((RING[0]+r*cos(a), RING[1]+r*sin(a), cos(a), sin(a), 2.7, 2.6))
    canopy(m, ribs)
    # Pointed tent near the river end.
    x, y = -114.5, 0
    corners = [(5.2, 6.6), (-5.2, 6.6), (-6.4, -4.2), (0, -8.6), (6.4, -4.2)]
    rim = []
    for i, c in enumerate(corners):
        d = corners[(i+1) % 5]
        rim += [(*c, 2.9), ((c[0]+d[0])*.455, (c[1]+d[1])*.455, 3.2)]
    loops = [[(x+u*k, y+v*k, G+h+(z-2.9)*k) for u, v, z in rim] for k, h in ((1, 2.9), (.6, 3.8), (.28, 5.4), (.05, 7.9))]
    for low, high in zip(loops, loops[1:]):
        for i in range(10):
            j = (i+1) % 10
            m.quad(low[i], low[j], high[j], high[i], FABRIC)
            if m.detail:
                m.quad(*[(u, v, z-.06) for u, v, z in (low[i], high[i], high[j], low[j])], UNDER)
    m.column(x, y, G+7.7, .36, .5, STEEL, 8 if m.detail else 5, .1)
    m.column(x, y, G, .17, 7.7, STEEL, 7 if m.detail else 3, cap=False)
    for u, v in corners:
        m.beam((x+u*1.1, y+v*1.1, G), (x+u, y+v, G+3.05), .12, STEEL, 6 if m.detail else 3)
        if m.detail:
            m.wire((x+u, y+v, G+2.95), (x+u*1.26, y+v*1.2, G+.1), .025, STEEL)
    m.light(x, y, G+3, 11, "ffe0b4", False)


def lamp(m, x, y, turn=0):
    """Park standard with two bell-shaped lanterns."""
    h = 6.6
    if m.detail:
        m.lathe(x, y, [(.27, G), (.24, G+.75), (.13, G+1), (.085, G+h)], LAMP, 7)
        m.column(x, y, G+h, .09, .75, LAMP, 5, .03)
    else:
        m.column(x, y, G, .15, h+.7, LAMP, 3, .08, cap=False)
    for s in (-1, 1):
        u, v = x+s*1.15*cos(turn), y+s*1.15*sin(turn)
        if m.detail:
            m.beam((x, y, G+h-.3), (u, v, G+h+.1), .055, LAMP, 4)
            m.column(u, v, G+h-.32, .42, .26, LAMP, 8, .1)
            m.column(u, v, G+h-.52, .1, .2, lit("ffe7bd"), 6, .16)
        else:
            m.column(u, v, G+h-.4, .38, .3, lit("ffe7bd"), 4, .15, cap=LAMP)
    m.light(x, y, G+h-.45, 13, "ffcb8c", True)


def furniture(m):
    for x in (-125, -95, -61, -33, 13, 45, 76, 123.5):
        lamp(m, x, -8.7 if x < 100 else -9.5, pi/2)
    for x in (-66, 79, 123.5):
        lamp(m, x, 11.6, pi/2)
    if not m.detail:
        return
    # Long backless timber benches face the water on the south walk.
    for x in (-108, -104, -100, 19, 22.6, 26.2, 29.8, 33.4, 52, 55.6, 59.2, 62.8, 66.4):
        m.box(x, -13, G, 2.7, .55, .45, "8c8276", top=SEAT, bottom=False)
    for x in (-121, -4, -14, 84, 77):
        for d in (0, 2.4):
            # Old-style mooring bollards.
            m.box(x+d, -11.4, G, 1.05, .55, .07, IRON, bottom=False)
            m.lathe(x+d, -11.4, [(.19, G+.07), (.16, G+.45), (.27, G+.62), (.2, G+.8), (0, G+.86)], IRON, 7)
            m.beam((x+d-.4, -11.4, G+.63), (x+d+.4, -11.4, G+.63), .06, IRON, 4)
    # Blank granite marker where the pier meets the esplanade.
    m.box(125.3, 13.4, G, .75, .75, 1.2, "b5a69c", bottom=False)


WEST_TREES = [(-94, 10.5), (-88.5, 11), (-82, 10.8), (-75.5, 11.2), (-94.5, 4.8), (-88.8, 5), (-82.5, 5.4), (-76, 4.8),
              (-91, -.6), (-85, -.8), (-78.5, -.4), (-82, -5.4), (-75, -4.6)]
EAST_TREES = [(84.5, 11), (90.5, 11.3), (96.5, 10.6), (85.5, 4.8), (91.5, 5), (97.8, 4), (91, -1), (97.2, -2.4), (102.2, 8.2)]


def groves(m):
    bed = [(83.5, 2.5), (85, -1.5), (88, -4.6), (92, -6.4), (93.5, -4), (100, -5), (103, -1), (103, 5), (100, 8), (92, 7.5), (85.5, 7)]
    m.prism(bed, G-.05, G+.32, CONCRETE, cap=BED)
    for i, (x, y) in enumerate(WEST_TREES):
        m.tree(x, y, G, 7.2+.45*(i*5 % 4), "honeylocust")
        if m.detail:
            m.box(x, y, G, 1.7, 1.7, .05, "7a6f60", bottom=False)
    for i, (x, y) in enumerate(EAST_TREES):
        m.tree(x, y, G, 8.6+.4*(i*3 % 4), "zelkova")
        if m.detail and not (85 < x < 100 and -4 < y < 7):
            m.box(x, y, G, 1.7, 1.7, .05, "7a6f60", bottom=False)
    # Round spray court in the middle of the horseshoe.
    m.column(*RING, G, 3.8, .05, BAND, 20 if m.detail else 8)
    if m.detail:
        for i in range(12):
            x, y = 86.2+3.9*(i % 4)+.7*(i//4), -2.6+3.5*(i//4)
            shrub(m, x, y, G+.3, .7+.1*(i % 3), leaf(("6f8f4c", "86a05a", "5f8748")[i % 3]), 6)
        for i in range(5):
            a = 2*pi*i/5
            m.column(RING[0]+1.7*cos(a), RING[1]+1.7*sin(a), G+.05, .07, .75, spray("d5f1f7"), 5, .16)
        # Tables and chairs in the shade of the western trees.
        for i, (x, y) in enumerate(((-91.5, 7.7), (-85.5, 8.2), (-79, 8), (-91.8, 2), (-85.6, 2.2), (-79.2, 2.2), (-81.6, -2.8))):
            m.column(x, y, G, .06, .7, IRON, 4, cap=False)
            m.column(x, y, G+.7, .5, .06, "8f9a94", 8)
            for s in (-1, 1):
                m.box(x+s*.95*cos(i), y+s*.95*sin(i), G+.42, .46, .46, .07, "8f9a94", i)


def dock(m):
    """Narrow gangway and small timber platform off the south side."""
    m.quad((84, -25.8, G-.5), (87.4, -25.8, G-.5), (87.4, SOUTH, G), (84, SOUTH, G), WOOD[1])
    for x, flip in ((84, True), (87.4, False)):
        f = ((x, -25.8, G-.75), (x, SOUTH, G-.25), (x, SOUTH, G), (x, -25.8, G-.5))
        m.quad(*(f[::-1] if flip else f), PILE)
        m.beam((x, -25.8, G+.5), (x, SOUTH, G+1.05), .05, RAIL, 4)
    ring = [(79.9, -25.8), (82.9, -37.2), (89.8, -33.9), (87.3, -25.8)]
    m.prism(ring, G-1.15, G-.5, PILE, cap=WOOD[1])
    for x, y in ring+[(81.4, -31.5), (88.6, -29.9)]:
        m.column(x, y, -.8, .3, G+1.9, PILE, 6 if m.detail else 4)


def build(m):
    deck(m)
    lawn(m)
    groves(m)
    shades(m)
    furniture(m)
    dock(m)
    railing(m, [(87.6, SOUTH+.28), (SILL-.1, SOUTH+.28)])
    railing(m, [(83.8, SOUTH+.28), (WEST+.28, SOUTH+.28), (WEST+.28, NORTH-.28), (SILL-.8, NORTH-.28)])
