"""ICONSIAM. A stepped glass mall with a gilded crest, a wavy glass pavilion on the river and two towers with gold spines.

Metres. The origin is the centroid of the mall's surveyed footprint. The frame is turned 6 degrees to the mall's walls,
so +X faces the Chao Phraya and +Y runs upstream to the towers.
"""
from math import cos, hypot, pi, radians, sin, tau
from art import (along, clear_glass, curtain, edges, glass, glow, lit, metal, pavers, room_window, warm, washed, water)

ROOF, WING, TERRACE, RIM = 75, 66, 20, 24
# Levels of the river front, from the pavilion roof up to the main roof.
LEVELS = [TERRACE, 29, 37, 45, 52, 59, 67, ROOF]
# The river front of the upper mall, south to north. It bows out in the middle.
FRONT = [(54, -104), (66, -93), (75, -74), (80, -52), (82, -30), (81, -10), (78, 6), (72, 18)]
BLOCK = [(-56, -100), *FRONT, (8, 18), (-58, 18)]
REAR = [(-58, 18), (8, 18), (8, 85), (-58, 85)]
FINS = 333
CREST = -44                     # centre line of the crest
# The pavilion's river edge: two flared lobes with a hollow between them.
WAVE = [(62, -106), (92, -109), (116, -103), (128, -89), (129, -73), (121, -57), (111, -42), (106, -26), (107, -10),
        (113, 4), (122, 16), (131, 27), (139, 39), (142, 51)]
TIP = [(126, 56), (112, 44), (98, 30), (80, 22)]
SOUTH = (101.5, 56.7, radians(51))    # Magnolias Waterfront Residences
NORTH = (147.1, 108.2, radians(33))   # The Residences at Mandarin Oriental


def smooth(points, n):
    """Catmull-Rom through every point, n steps to a span."""
    p = [points[0], *points, points[-1]]
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(n):
            t = i/n
            out.append(tuple(.5*(2*q+(r-o)*t+(2*o-5*q+4*r-s)*t*t+(3*q-o-3*r+s)*t**3)
                             for o, q, r, s in zip(a, b, c, d)))
    return out+[points[-1]]


def offset(path, d):
    """Move an open path to its right, away from the building."""
    out = []
    for i, (x, y) in enumerate(path):
        (a, b), (c, e) = path[max(0, i-1)], path[min(len(path)-1, i+1)]
        k = hypot(c-a, e-b)
        out.append((x+d*(e-b)/k, y-d*(c-a)/k))
    return out


def turned(place, ring):
    x, y, a = place
    return [(x+u*cos(a)-v*sin(a), y+u*sin(a)+v*cos(a)) for u, v in ring]


def slab(u, v):
    return [(-u, -v), (u, -v), (u, v), (-u, v)]


PODIUM = [(-36, -25), (36, -21), (36, 19), (-36, 19)]
QUAY = [(171, -104), (171, 62)]
PLACE = dict(name="ICONSIAM", at=[100.5098096, 13.72676659], angle=6, group="attraction",
             view=[78, 0, 112, 16.5, 64, -58], detail=170, anchor=[70, -40, 98],
             replace=[[(-58, -101), (54, -105), *FRONT[1:], (72, 24), (34, 24), (34, 116), (-60, 116)],
                      [*WAVE, *TIP, (72, 18), *FRONT[::-1][1:]],
                      turned(SOUTH, slab(28, 17)), turned(NORTH, PODIUM)],
             lot=dict(ground=[(-61, -102), (62, -111), (171, -111), (171, 68), *turned(NORTH, [(37, -22), (37, 20), (-37, 20)]),
                              (72, 74), (35, 74), (35, 117), (-61, 117)], surface="plaza"))

WHITE = washed("eeebe3")
PLEAT = washed("d5d0c5")
CREAM = "dedbd2"
ROOFING = "e3e2dd"
SOLAR = "3a4a5e"
BRONZE = metal("4b4f50")
GLAZING = curtain("6f8583")
SHOP = warm("b7a37e")
LEAF = washed("d8cbab")
HALL = lit("d08a3e")
PALE = lit("e6cfa2")
DARK = glass("37444b")
GOLD = glow("c08a35")
SPINE = lit("b97322")
GILT = lit("cf7626")
SHEET = clear_glass("9fc3c4")
FIN = metal("b9cfcd")
STONE = pavers("a7a49b")
BAND = "bdb9ae"
LAWN = "5d7f4a"
SLATE = glass("4a5a64")
SILL = washed("b9bbb5")
POOL = water("3f7f91")


def wall_strip(m, path, z0, z1, tint, foot=None):
    """Upright sheet along an open path that faces right. `foot` moves the lower edge."""
    low = foot or path
    for a, b, c, d in zip(low, low[1:], path, path[1:]):
        m.quad((*a, z0), (*b, z0), (*d, z1), (*c, z1), tint)


def ledge(m, inner, outer, z, tint, up=True):
    for a, b, c, d in zip(inner, inner[1:], outer, outer[1:]):
        q = [(*c, z), (*d, z), (*b, z), (*a, z)]
        m.quad(*(q if up else q[::-1]), tint)


def mall(m):
    # Closed rear, loading side and car park levels.
    m.prism(REAR, 0, WING, CREAM, ROOFING)
    m.prism([(8, 18), (34, 18), (34, 114), (-58, 114), (-58, 85), (8, 85)], 0, 24, CREAM, ROOFING)
    m.quad((-58, 18, 0), (-56, -100, 0), (-56, -100, ROOF), (-58, 18, ROOF), CREAM)
    m.wall((-56, -100), (54, -104))
    m.quad((72, 18, TERRACE), (8, 18, TERRACE), (8, 18, ROOF), (72, 18, ROOF), WHITE)
    m.quad((8, 18, WING), (-58, 18, WING), (-58, 18, ROOF), (8, 18, ROOF), CREAM)
    m.wall((-58, 18), (-56, -100))
    m.quad((-58, 18, 0), (-56, -100, 0), (-56, -100, ROOF), (-58, 18, ROOF), CREAM)
    m.cap(BLOCK, ROOF, ROOFING)
    for i in range(3):
        for j in range(3 if m.detail else 1):
            w, d = (16, 17) if m.detail else (16, 57)
            m.box(-45+20*i, 32+20*j if m.detail else 52, WING+.3, w, d, .5, SOLAR, bottom=False)
    for x, y in ((-38, -76), (-38, -20), (-12, 4)):
        m.box(x, y, ROOF, 17, 11, 3.5, CREAM, bottom=False)
    pleats(m)
    terraces(m)


def pleats(m):
    """The white south wall folds in and out by level, with a gold line on every fold."""
    a, b = (-56, -100), (54, -104)
    n = 7 if m.detail else 5
    zs = [6, 20, 34, 48, 62, ROOF]
    wall = m.wall(a, b)
    m.quad(wall.pt(0, 0), wall.pt(wall.length, 0), wall.pt(wall.length, 6), wall.pt(0, 6), PLEAT)
    for z0, z1 in zip(zs, zs[1:]):
        for i in range(n):
            s0, s1 = wall.length*i/n, wall.length*(i+1)/n
            # Each panel is one folded sheet: the upper river corner leans out.
            p, q, r, s = wall.pt(s0, z0), wall.pt(s1, z0), wall.pt(s1, z1, 4), wall.pt(s0, z1)
            m.tri(p, q, r, WHITE)
            m.tri(p, r, s, PLEAT)
            m.tri(s, r, wall.pt(s1, z1), WHITE)
            m.tri(q, wall.pt(s1, z1), r, PLEAT)
            if m.detail:
                m.beam(wall.pt(s0, z0, .1), wall.pt(s1, z1, 4.05), .14, PALE, 3)
    # The folds reach the river front as a lit gold zigzag.
    x, y = b
    for z0, z1 in zip(zs, zs[1:]):
        m.beam((x+.4, y-.2, z0), (x+.8, y-4, z1), .45, GILT, 4 if m.detail else 3)
        m.beam((x+.8, y-4, z1), (x+.4, y-.2, z1), .35, GILT, 3)


def terraces(m):
    """Seven glazed floors behind dark balcony bands. Shops are lit in broken runs."""
    path = smooth(FRONT, 3 if m.detail else 1)
    setback = [0, 1.5, 0, 1.5, 3, 2, 4]
    under = path
    for i, (z0, z1) in enumerate(zip(LEVELS, LEVELS[1:])):
        edge = offset(path, -setback[i])
        glassy = offset(edge, -3)
        if i:
            ledge(m, offset(path, -10), under, z0+.02, BAND)
        wall_strip(m, glassy, z0, z1, GLAZING)
        wall_strip(m, edge, z1-1.9, z1, BRONZE)
        ledge(m, glassy, edge, z1-1.9, HALL if i % 2 else SHOP, up=False)
        if m.detail:
            wall_strip(m, offset(edge, .08), z1-2.15, z1-1.85, GILT)
            if i < 6:
                wall_strip(m, offset(edge, -.3), z1, z1+1.1, SHEET)
                m.rail([(*p, z1+1.15) for p in offset(edge, -.3)], .07, FIN, 3)
            for a, b in zip(glassy, glassy[1:]):
                wall = m.wall(a, b)
                n = max(1, round(wall.length/3))
                for k in range(n):
                    wall.panel(wall.length*k/n, z0, .28, z1-z0-1.9, BRONZE, .32)
            if i in (2, 4, 5):
                for k, (x, y) in enumerate(offset(edge, -1.5)[1:-1:3]):
                    if abs(y-CREST) > 20:
                        m.tree(x, y, z1, 2.6+k % 3*.4)
        # The same lit shopfronts at both levels of detail.
        front = offset(FRONT, -setback[i]-2.8)
        for j, (a, b) in enumerate(zip(front, front[1:])):
            wall = m.wall(a, b)
            for k in range(3):
                pick = (i*7+j*5+k*3+i*j) % 9
                if pick < 6:
                    wall.panel(wall.length*(k+.5)/3, z0+.5, wall.length/3-.9, z1-z0-3, (SHOP, HALL, SHOP, PALE, SHOP, HALL)[pick])
        under = edge
    ledge(m, offset(path, -12), offset(path, -4), ROOF+.02, BAND)
    # Tall double-height glass hall that opens on to the roof garden.
    m.box(82, -14, TERRACE, 9, 40, 13.6, SHOP, top=BRONZE, bottom=False)
    m.box(82.3, -14, TERRACE+13.6, 11.5, 43, 1.2, BRONZE)
    if m.detail:
        for i in range(9):
            m.box(86.6, -33+4.75*i, TERRACE, .3, .35, 13.6, BRONZE, top=False, bottom=False)


def crest(m):
    """A leaf-shaped roof that rises to the river, over white ribs and a glazed triangle."""
    n, k = (18, 20) if m.detail else (6, 6)
    base = 64

    def station(t):
        """Half width and height of the leaf, from the back tip to the open river end."""
        return -20+103*t, 27*sin(pi*min(1, .1+.68*t))**.8, 24*t**1.15

    def section(t, lift=0):
        x, w, h = station(t)
        # The crown reaches further out than the feet.
        return [(x+11*t*t*sin(pi*j/k), CREST-w*cos(pi*j/k), ROOF+(h+lift)*sin(pi*j/k)**.85 if 0 < j < k else ROOF)
                for j in range(k+1)]

    rows = [section(.03+.97*i/n) for i in range(n+1)]
    for a, b in zip(rows, rows[1:]):
        for j in range(k):
            edge = min(j, k-1-j)/k
            skin = WHITE if edge < .1 else GOLD if edge < .2 else LEAF
            m.quad(a[j], b[j], b[j+1], a[j+1], skin)
    rim = rows[-1]
    m.rail(rim, 1.15, GILT, 5 if m.detail else 3)
    if m.detail:
        for row in rows[2:-1:2]:
            m.rail([(x, y, z+.12) for x, y, z in row], .13, PLEAT, 3)
    # White ribs run from the rim in to the triangle.
    apex, left, right = (90, CREST, ROOF+17), (84, CREST-17, base), (84, CREST+17, base)
    half = k//2
    for j in range(k):
        a, b = rim[j], rim[j+1]
        foot = left if j < half else right
        t0, t1 = (j/half, (j+1)/half) if j < half else ((k-j)/half, (k-j-1)/half)
        p = tuple(u+(v-u)*t0 for u, v in zip(foot, apex))
        q = tuple(u+(v-u)*t1 for u, v in zip(foot, apex))
        m.quad(p, q, b, a, WHITE if j % 2 else PLEAT)
        if m.detail:
            m.beam(tuple(v+(.3 if i == 0 else 0) for i, v in enumerate(p)), a, .24, WHITE, 3)
    for foot, end, flip in ((left, rim[0], False), (right, rim[-1], True)):
        t = [(foot[0]-8, foot[1], base), foot, end]
        m.tri(*(t[::-1] if flip else t), WHITE)
    m.tri(left, right, apex, warm("7a6a52"))
    if m.detail:
        for i in range(1, 7):
            t = i/7
            m.beam((84.3, CREST-17+34*t, base), (84.3+6*(1-abs(2*t-1)), CREST-17+34*t, base+28*(1-abs(2*t-1))), .16, BRONZE, 3)
    m.rail([left, apex, right], .4, PALE, 4 if m.detail else 3, True)
    m.box(77, CREST, base-1.4, 17, 38, 1.4, WHITE)


def pavilion(m):
    """The river pavilion: shops behind a tall sheet of flared glass, under a roof garden."""
    river = smooth(WAVE, 4 if m.detail else 2)
    back = [WAVE[-1], *TIP[:2]]
    skin = river+back[1:]
    top, foot, shops = offset(skin, 2.4), offset(skin, -1.2), offset(skin, -4)
    # The published wall is 24 m high. The last 4 m stand above the garden as a balustrade.
    m.cap(skin+[*TIP[2:], (72, 18), *FRONT[::-1][1:]], TERRACE, STONE)
    wall_strip(m, offset(skin, 1.7), TERRACE-1.4, TERRACE-.2, BRONZE)
    wall_strip(m, shops, 0, TERRACE-.2, GLAZING)
    # Broken runs of shopfront. The dark joints keep it from reading as one strip.
    steps = 4 if m.detail else 2
    ends = [shops[i] for i in range(0, len(shops), steps)]
    for i, (a, b) in enumerate(zip(ends, ends[1:])):
        wall = m.wall(a, b)
        if wall.length < 5:
            continue
        wall.panel(wall.length/2, 7.2, wall.length-1.2, 11, (HALL, SHOP, PALE, SHOP, HALL, DARK, SHOP)[i % 7], 1.1)
        wall.panel(wall.length/2, .3, wall.length-2.4, 5, (SHOP, DARK, HALL)[i % 3], 1.1)
        if m.detail:
            for s in (1/3, 2/3):
                wall.box(wall.length*s, 7.2, .35, .3, 11, BRONZE, 1.3)
    wall_strip(m, top, 0, RIM, SHEET, foot)
    if m.detail:
        # The published count of fins, evenly spaced, with a transom at each shop floor.
        run = [0]
        for a, b in zip(top, top[1:]):
            run.append(run[-1]+hypot(b[0]-a[0], b[1]-a[1]))
        j = 0
        for i in range(FINS):
            want = run[-1]*i/(FINS-1)
            while j < len(run)-2 and run[j+1] < want:
                j += 1
            t = (want-run[j])/(run[j+1]-run[j])
            m.beam((*along(foot[j], foot[j+1], t), 0), (*along(top[j], top[j+1], t), RIM), .11, FIN, 3)
        for z in (6.6, 13):
            path = [along(p, q, z/RIM) for p, q in zip(foot, top)]
            m.rail([(*p, z) for p in path], .1, FIN, 3)
        interiors(m, shops)
    m.rail([(*p, RIM) for p in top], .22, GILT, 3)
    garden(m)


def interiors(m, shops):
    """Floor edges, door frames and display plinths just inside the river glass."""
    for z, tint in ((6.2, PALE), (12.6, BRONZE), (18.4, PALE)):
        wall_strip(m, offset(shops, 1.9), z, z+.5, tint)
        ledge(m, shops, offset(shops, 1.9), z+.5, BAND)
    for i, (a, b) in enumerate(zip(shops, shops[1:])):
        wall = m.wall(a, b)
        if wall.length < 3:
            continue
        wall.box(wall.length/2, 0, 1.6, .5, 3.4, BRONZE, 1.5)
        wall.box(wall.length/4, 6.7, 1.3, .9, 1.6+i % 3*.5, (WHITE, GOLD, DARK)[i % 3], 1.5)
        if i % 2:
            wall.panel(wall.length*.72, 13.6, wall.length*.34, 3.6, (PALE, HALL)[i//2 % 2], 1.25)


def garden(m):
    if m.detail:
        # Round seating wells and a clipped hedge along the balustrade, as on the real roof.
        for x, y in ((104, -64), (99, -47), (97, -20), (103, 12), (92, -78)):
            ring = [(x+3.4*cos(tau*i/12), y+3.4*sin(tau*i/12)) for i in range(12)]
            m.prism(ring, TERRACE, TERRACE+.55, BAND, cap=False)
            m.rail([(*p, TERRACE+.6) for p in ring], .16, GILT, 3, True)
            m.column(x, y, TERRACE, 1, .5, WHITE, 8)
        hedge = offset(smooth(WAVE[2:-1], 2), -2.6)
        inner = offset(hedge, -1.2)
        wall_strip(m, hedge, TERRACE, TERRACE+1, LAWN)
        ledge(m, inner, hedge, TERRACE+1, LAWN)
        wall_strip(m, inner[::-1], TERRACE, TERRACE+1, LAWN)
    for x, y, r in ((104, -84, 11), (92, -62, 6), (93, -34, 5), (99, 2, 5), (110, 26, 7)):
        m.column(x, y, TERRACE, r, .9, BAND, 14 if m.detail else 7, cap=LAWN)
        for i in range(4):
            a = tau*i/4+x
            m.tree(x+r*.6*cos(a), y+r*.6*sin(a), TERRACE+.9, 5.5+i % 3, "")
        if m.detail:
            m.rail([(x+(r+.2)*cos(tau*i/14), y+(r+.2)*sin(tau*i/14), TERRACE+.5) for i in range(14)], .14, GILT, 3, True)
    for x, y in ((112, -88), (98, -50), (96, -8), (118, 24)):
        m.light(x, y, TERRACE+2, 14, "ffc98a")


class Tower:
    """A long slab with rounded glass, a gold slot on the river side and a horn above it."""
    L, W = 27, 15.5

    def __init__(self, m, place, floors, base, eaves, top, slot, deep):
        self.m, self.place, self.floors, self.base, self.eaves, self.top = m, place, floors, base, eaves, top
        self.a, self.b = slot
        self.deep = deep
        self.pitch = (eaves-base)/floors

    def at(self, u, v, z):
        return (*turned(self.place, [(u, v)])[0], z)

    def flat(self, ring):
        return turned(self.place, ring)

    def build(self):
        m, L, W, a, b = self.m, self.L, self.W, self.a, self.b
        # Local v runs inland, so the river front is at -W.
        left = [(-L, W-2), (-L, -W+4), (-L+7, -W+.9), (a-9, -W), (a, -W+.4), (a, W-2)]
        right = [(b, W-2), (b, -W+.4), (L-4, -W+1.4), (L, -W+4), (L, W-2)]
        core = [(a, W-2), (a, -W+self.deep), (b, -W+self.deep), (b, W-2)]
        step = 9
        for ring, top in ((left, self.eaves), (right, self.eaves-step), (core, self.eaves-3)):
            m.prism(self.flat(ring), self.base, top, SLATE, CREAM)
        m.prism(self.flat([(-L+3, W-2), (L-3, W-2), (L-6, W), (-L+6, W)]), self.base, self.eaves-step, SLATE, CREAM)
        self.skin(left, right)
        self.spine()

    def skin(self, left, right):
        m, L, W = self.m, self.L, self.W
        fronts = [(p, q, 0) for p, q in zip(left, left[1:-1])]+[(p, q, 9) for p, q in zip(right[1:], right[2:])]
        fronts.append(((L-6, W), (-L+6, W), 9))
        for p, q, drop in fronts:
            (x0, y0), (x1, y1) = self.flat([p, q])
            wall = m.wall((x0, y0), (x1, y1))
            top = self.eaves-drop
            blank = abs(p[0]-q[0]) < .1
            if blank:
                # Pale end walls with one dark column of windows.
                wall.panel(wall.length/2, self.base, wall.length, top-self.base, WHITE, .1)
                wall.panel(wall.length/2, self.base+4, 2.6, top-self.base-8, SLATE, .22)
            every = 1 if m.detail else 6
            for f in range(every, self.floors, every):
                z = self.base+f*self.pitch
                if z < top-1 and not blank:
                    if m.detail:
                        self.balcony(wall, z)
                    else:
                        wall.panel(wall.length/2, z-.32, wall.length, 1.3, SILL, .12)
            n = max(1, round(wall.length/4.2))
            for f in range(self.floors):
                z = self.base+f*self.pitch
                for i in range(n):
                    s = wall.length*(i+.5)/n
                    if z+self.pitch < top and room_window("6e7f86", *wall.pt(s, z)).kind == 67:
                        wall.panel(s, z+.7, 2.7, self.pitch-1.5, room_window("6e7f86", *wall.pt(s, z)), .3)
            if m.detail and not blank:
                for i in range(1, n, 2):
                    wall.panel(wall.length*i/n, self.base, .55, top-self.base, SILL, 1.14)

    def balcony(self, wall, z):
        """A slab that stands off the glass, with a rail line above it."""
        m, n, out = self.m, wall.length, 1.1
        a, b, c, d = wall.xy(0, 0), wall.xy(n, 0), wall.xy(0, out), wall.xy(n, out)
        m.quad((*c, z-.3), (*d, z-.3), (*d, z+.2), (*c, z+.2), SILL)
        m.quad((*c, z+.2), (*d, z+.2), (*b, z+.2), (*a, z+.2), BAND)
        wall.panel(n/2, z+1.05, n, .16, FIN, out-.05)

    def sheet(self, p, q, z0, z1, tint):
        m = self.m
        m.quad(self.at(*p, z0), self.at(*q, z0), self.at(*q, z1), self.at(*p, z1), tint)

    def spine(self):
        """The gilded slot and cheeks are lit from the podium to the horn, as in the night photographs."""
        m, W, a, b, base, top = self.m, self.W, self.a, self.b, self.base, self.eaves
        out = -W-1.7
        back = -W+self.deep-.1
        self.sheet((a, back), (b, back), base, top-3, SPINE)
        self.sheet((a+.1, -W), (a+.1, back), base, top, GOLD)
        self.sheet((b-.1, back), (b-.1, -W), base, top-9, GOLD)
        # A proud blade on the slot's upstream edge carries the horn.
        ring = [(b-2.2, back), (b-2.2, out), (b, out), (b, back)]
        m.prism(self.flat(ring), base, top-9, GOLD, cap=False)
        for u in (b-2.2, b):
            m.beam(self.at(u, out, base), self.at(u, out, top-9), .3, GILT, 3)
        self.horn(ring, top-9)
        # Bridges cross the slot at the refuge floors.
        for i in range(1, 9):
            z = base+(top-base)*i/9
            m.prism(self.flat([(a, back), (a, -W+.6), (b-2.2, -W+.6), (b-2.2, back)]), z, z+1.5, WHITE, bottom=True)
        # Small horns stand on the corners.
        for u, z in ((-self.L+1, top), (a-1, top), (self.L-1, top-9)):
            x, y, _ = self.at(u, -W+4.6, 0)
            m.column(x, y, z, 1, 8, WHITE, 4, upper=.1, cap=False)

    def horn(self, ring, z):
        """A curved horn, broad at its foot and drawn out to a point above the river edge."""
        m, out, inner = self.m, ring[1][1], ring[1][1]+9
        side = ring[2][0]
        rows = []
        for t in (0, .3, .65, 1):
            u, v = side-.6-6.4*(1-t)**1.7, out+.6+(inner-out)*(1-t)**1.7
            rows.append([self.at(x, y, z+(self.top-z)*t) for x, y in ((u, v), (u, out), (side, out), (side, v))])
        for r, s in zip(rows, rows[1:]):
            for (p, q), (c, d) in zip(edges(r), edges(s)):
                m.quad(p, q, d, c, GOLD)
        m.rail([r[2] for r in rows], .35, GILT, 3)


def towers(m):
    # Heights and floors are published. Rooms start above the podiums.
    m.prism(turned(SOUTH, slab(29, 18)), 0, TERRACE, BAND, STONE)
    Tower(m, SOUTH, 66, TERRACE, 290, 318, (6, 14.5), 7).build()
    m.prism(turned(NORTH, [(u*.95, v*.95) for u, v in PODIUM]), 0, 24, GOLD, LAWN, roof=turned(NORTH, PODIUM))
    m.edge(turned(NORTH, PODIUM), 24, .4, GILT, 4 if m.detail else 3)
    Tower(m, NORTH, 50, 24, 246, 272, (9, 13), 2.5).build()
    for i in range(12):
        x, y = turned(NORTH, [(-33+6*i, -21.5+.3*i)])[0]
        m.tree(x, y, 24, 5+i % 3)
    if m.detail:
        # Pinpricks of light in the perforated gold screen.
        for wall in m.walls(turned(NORTH, PODIUM))[:2]:
            for i in range(int(wall.length/3.4)):
                for j in range(4):
                    wall.panel(1.7+3.4*i+(j % 2)*1.5, 5+4.6*j, .5, .5, PALE, .15-.9*(1-(5+4.6*j)/24))


def park(m):
    """River Park: waves in the paving, a long fountain pool and low lamps."""
    line = offset(smooth(WAVE[2:], 3 if m.detail else 1), 1)
    for i in range(1, 5 if m.detail else 3):
        d = 7.5*i
        path = [(min(x, 168), y) for x, y in offset(line, d)]
        far = [(min(x, 169), y) for x, y in offset(line, d+2)]
        ledge(m, path, far, .08, BAND)
    m.box(158, -28, 0, 7, 112, .7, BAND, top=POOL)
    if m.detail:
        for i in range(3):
            m.box(163.5+2*i, -28, 0, 2, 104, .55-.18*i, STONE, bottom=False)
        for i in range(14):
            x, y = 152.5, -82+8.3*i
            m.beam((x, y, 0), (x, y, 4.6), .11, BRONZE, 4)
            m.box(x, y, 4.6, .7, .7, .9, GILT)
    # The fountain changes color, here from violet to blue and white.
    tints = ("9a4dff", "4f6bff", "2fb0ff", "ff6fb5")
    n = 24 if m.detail else 12
    for i in range(n):
        y = -81+106*i/(n-1)
        m.column(158, y, .7, .75, 5+2.4*sin(i*pi/(n-1)), lit(tints[i*4//n]), 4, upper=.25, cap=False)
    for y, tint in ((-70, "b48cff"), (-28, "8fb8ff"), (14, "9fe4ff")):
        m.light(158, y, 3, 22, tint)
    for i, (x, y) in enumerate(offset(smooth(WAVE[2:], 1), 5)):
        m.tree(x, y, 0, 7+i % 3)
        m.light(x+1, y, 2.5, 11, "ffbf7a", m.detail)


def build(m):
    mall(m)
    crest(m)
    pavilion(m)
    towers(m)
    park(m)
