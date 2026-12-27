"""Century City Center, 1950 Avenue of the Stars.

A white finned tower with folded corners over a tall glass lobby. +X runs
southeast along Avenue of the Stars, -Y faces that street, zero is the pavement.
Lengths, setbacks and floor levels are stated on the city's published plan.
The folds are judged by eye from photographs.
"""
from art import glass, metal, warm

FT = .3048
L, D = 213.67*FT/2, 123*FT/2                 # half length and half depth
PLACE = dict(
    name="Century City Center", at=[-118.416203605, 34.059606109], angle=-50.45, group="tower",
    view=[0, 0, 85, 16.9, 58, 45], detail=70, frame=420,
    replace=[[(-L, -D), (L, -D), (L, D), (-L, D)]],
    lot=dict(ground=[-L-1.2, -D-1.2, L+1.2, D+1.2], surface="plaza"))

# Stated floor levels in feet: typical floors of 13.5 ft and two tall plant floors.
LEVELS = [z*FT for z in [39+13.5*k for k in range(9)]+[160.5]+[179.5+13.5*k for k in range(15)]
          + [382]+[401+13.5*k for k in range(10)]]
PLANT = (160.5*FT, 382*FT)
DECK, APEX = 522.5*FT, 564*FT
NORTH_TOP, BACK_TOP = 166.0, 163.0
SOFFIT = 39*FT
ARCADE = 24.17*FT                            # open strip under the southeast end
SPLIT = 9.6                                  # the garden slab starts here

WHITE = "f1f2ef"
SHADE = "d9dedb"
GLASS = glass("7d9a94")
FOLD = glass("93ada6")
DEEP = glass("5d7673")
DARK = metal("56605f")
STONE = "cfccc4"
STEEL = metal("9aa09f")
ROOMS = [warm("6f675a"), warm("6a665f"), warm("756c5d")]

# How far the two street corners step back at each height.
S_CORNER = [(0, .8), (26, 2.6), (54, 0), (119, 0), (APEX, 3.6)]
N_CORNER = [(0, 0), (98, 0), (NORTH_TOP, 2.4)]


def noise(*n):
    """A quiet scatter that is the same at both levels of detail."""
    v = 2166136261
    for q in n:
        v = ((v ^ (q+977))*16777619) & 0xffffffff
        v ^= v >> 13
    return (v % 9973)/9973


def ramp(points, t):
    for (a, p), (b, q) in zip(points, points[1:]):
        if t <= b:
            return p+(q-p)*max(0, t-a)/(b-a)
    return points[-1][1]


def top(x):
    return NORTH_TOP+(APEX-NORTH_TOP)*(x+L)/(2*L)


def span(x):
    """Lowest and highest point of the main street plane at x."""
    low = ramp([(-L, 15), (L-7, 26), (L, 54)], x)
    high = top(x)
    if x > L-12:
        high = ramp([(L-12, top(L-12)), (L, 119)], x)
    if x < -L+7:
        high = ramp([(-L, 98), (-L+7, top(-L+7))], x)
    return low, high


def lit(m, quad, key, floor, cells, busy=.05):
    """Light a few neighbouring rooms on one floor."""
    chance = busy+.2*noise(key, floor, 5)**2
    i = 0
    while i < cells:
        k = min(cells-i, 1+int(3*noise(key, floor, i)))
        if noise(key, floor, i, 3) < chance:
            for c in range(i, i+k):
                quad(c, ROOMS[(c+floor) % 3])
        i += k


def street(m):
    """Finned front with folded corners, over a lobby wall that leans in."""
    y = -D
    xs = [-L, -L+7, L-12, L-7, L]
    for a, b in zip(xs, xs[1:]):
        (p, q), (r, s) = span(a), span(b)
        m.quad((a, y, p), (b, y, r), (b, y, s), (a, y, q), GLASS)
    # Folds: two at the southeast corner, one at the northwest.
    c = -D+2.6
    m.tri((L-7, y, 26), (L, c, 26), (L, y, 54), FOLD)
    m.tri((L-7, y, 26), (L, y+.8, 0), (L, c, 26), FOLD)
    m.tri((L, y, 119), (L, y+3.6, APEX), (L-12, y, top(L-12)), FOLD)
    m.tri((-L, y, 98), (-L+7, y, top(-L+7)), (-L, y+2.4, NORTH_TOP), FOLD)
    # Lobby wall. Its foot sits behind the line of the floors above.
    foot = y+4.2
    m.quad((-L, foot, 0), (L-7, foot, 0), (L-7, y, 26), (-L, y, 15), DEEP)
    m.tri((L-7, foot, 0), (L, y+.8, 0), (L-7, y, 26), DEEP)
    for i in range(14):
        x = -L+2.6+i*3.9
        if (i*5) % 14 < 9:
            m.quad((x, foot-.25, .3), (x+3, foot-.25, .3), (x+3, foot-1.6, 6.4), (x, foot-1.6, 6.4), warm("c2ad86"))
    for i in range(6):
        # Columns lean with the glass.
        x = -L+6.5+i*9.6
        z = ramp([(-L, 15), (L-7, 26)], x)
        m.beam((x, foot-.9, 0), (x, y-.05, z), .55, STEEL, 6 if m.detail else 4)
    # Floors, rooms and fins.
    for n, z in enumerate(LEVELS):
        a, b = -L, L
        if z < 54:
            b = L-7+7*(z-26)/28 if z > 26 else -L+(2*L-7)*(z-15)/11
        if z > 119:
            b = L-12*(z-119)/(top(L-12)-119)
        if z > 98:
            a = -L+7*(z-98)/(top(-L+7)-98)
        if b-a < 3:
            continue
        m.quad((a, y-.04, z-.55), (b, y-.04, z-.55), (b, y-.04, z+.45), (a, y-.04, z+.45), DARK if z in PLANT else SHADE)
        width = (b-a)/16
        lit(m, lambda c, t: m.quad((a+c*width+.2, y-.06, z+.7), (a+(c+1)*width-.2, y-.06, z+.7),
                                   (a+(c+1)*width-.2, y-.06, z+3.3), (a+c*width+.2, y-.06, z+3.3), t), 1, n, 16)
    count = 43 if m.detail else 22
    for i in range(count+1):
        x = -L+2*L*i/count
        low, high = span(x)
        w = .11 if m.detail else .2
        m.quad((x-w, y-.5, low), (x+w, y-.5, low), (x+w, y-.5, high+.6), (x-w, y-.5, high+.6), WHITE)
        if m.detail:
            m.quad((x-w, y, low), (x-w, y-.5, low), (x-w, y-.5, high+.6), (x-w, y, high+.6), WHITE)
            m.quad((x+w, y-.5, low), (x+w, y, low), (x+w, y, high+.6), (x+w, y-.5, high+.6), WHITE)
            # The lobby carries the same rhythm in slim mullions.
            if x < L-7:
                m.quad((x-.07, foot-.12, 0), (x+.07, foot-.12, 0), (x+.07, y-.12, low), (x-.07, y-.12, low), WHITE)
    if m.detail:
        # Floor lines carry on across the folds.
        for z in LEVELS:
            if z > 121:
                p = (L-12*(z-119)/(top(L-12)-119), y, z)
                m.beam(p, (L, y+ramp(S_CORNER, z), z), .09, WHITE, 3)
            elif 26 < z < 52:
                m.beam((L-7+7*(z-26)/28, y, z), (L, y+ramp(S_CORNER, z), z), .09, WHITE, 3)
            if z > 100:
                m.beam((-L+7*(z-98)/(top(-L+7)-98), y, z), (-L, y+ramp(N_CORNER, z), z), .09, WHITE, 3)
    # White lines along the folds.
    for a, b in (((L-7, y, 26), (L, y, 54)), ((L, y, 119), (L-12, y, top(L-12))), ((-L, y, 98), (-L+7, y, top(-L+7))),
                 ((-L, y, 15), (L-7, y, 26)), ((L-7, y, 26), (L, y+.8, 0))):
        m.beam(a, b, .22, WHITE, 4)


def end(m, k):
    """Short ends: glass with long white sunshades beside a strip of fins."""
    x = k*L
    corner = S_CORNER if k > 0 else N_CORNER
    crown = APEX if k > 0 else NORTH_TOP
    low = SOFFIT if k > 0 else 0

    def quad(a, b, z0, z1, tint, out=0., za=None):
        p, q = (x+k*out, a), (x+k*out, b)
        if k < 0:
            p, q = q, p
        m.quad((*p, z0), (*q, z0), (*q, z1), (*p, z1), tint)

    stops = [low]+[z for z, _ in corner if low < z < crown]+[crown]
    for z0, z1 in zip(stops, stops[1:]):
        a, b = (x, -D+ramp(corner, z0)), (x, -D+ramp(corner, z1))
        ring = [(*a, z0), (x, SPLIT, z0), (x, SPLIT, z1), (*b, z1)]
        m.quad(*(ring if k > 0 else ring[::-1]), GLASS)
    for n, z in enumerate(LEVELS):
        a = -D+ramp(corner, z)
        quad(a, SPLIT, z-.45, z+.45, DARK if z in PLANT else SHADE, .04)
        width = (SPLIT-a)/8
        lit(m, lambda c, t: quad(a+c*width+.2, a+(c+1)*width-.2, z+.7, z+3.3, t, .06), 3+k, n, 8)
        # A deep blade at each floor and a lighter one between them.
        for up, out in ((.45, .9), (2.4, .6)):
            if m.detail or up < 1:
                p, q = sorted((x, x+k*out))
                m.quad((p, a, z+up), (q, a, z+up), (q, SPLIT, z+up), (p, SPLIT, z+up), WHITE)
                quad(a, SPLIT, z+up-.16, z+up, WHITE, out)
    # Finned strip on the garden slab, a little behind.
    back = L-1.3
    p, q = (k*back, SPLIT), (k*back, D)
    if k < 0:
        p, q = q, p
    wall = m.wall(p, q)
    fins(m, wall, low, BACK_TOP, 7+k, 6 if m.detail else 3)
    # Return where the front slab stands proud.
    p, q = (k*L, SPLIT), (k*back, SPLIT)
    if k < 0:
        p, q = q, p
    m.wall(p, q).panel(.65, low, 1.3, crown-low, SHADE, 0)
    for a, b in zip(corner, corner[1:]):
        if b[0] > low:
            m.beam((x, -D+ramp(corner, max(low, a[0])), max(low, a[0])), (x, -D+b[1], b[0]), .2, WHITE, 4)


def fins(m, wall, low, high, key, count):
    n = wall.length
    wall.panel(n/2, low, n, high-low, GLASS, 0)
    cells = max(2, round(n/4))
    for f, z in enumerate(LEVELS):
        if z < low-.1 or z > high-2:
            continue
        wall.panel(n/2, z-.5, n, 1, DARK if z in PLANT else SHADE, .04)
        lit(m, lambda c, t: wall.panel((c+.5)*n/cells, z+.7, n/cells-.5, 2.6, t, .06), key, f, cells)
    for i in range(count+1):
        s = n*i/count
        wall.panel(s, low, .24, high-low, WHITE, .4)
        if m.detail:
            for a in (-1, 1):
                (s0, o0), (s1, o1) = [(s+a*.12, .4), (s+a*.12, 0)][::a]
                m.quad(wall.pt(s0, low, o0), wall.pt(s1, low, o1), wall.pt(s1, high, o1), wall.pt(s0, high, o0), WHITE)


def base(m):
    """Open strip under the southeast end, with the lobby wall behind it."""
    x = L-ARCADE
    m.quad((x, D, SOFFIT), (L, D, SOFFIT), (L, -D+1.7, SOFFIT), (x, -D+2.6, SOFFIT), STONE)
    wall = m.wall((x, -D+4), (x, D))
    wall.panel(wall.length/2, 0, wall.length, SOFFIT, DEEP, 0)
    for i in range(6):
        wall.panel(3+i*5.2, .3, 4.4, 5.6, warm("c2ad86"), .05)
    for y in (-10.5, -2, 6.5, 15.5):
        m.column(L-1.6, y, 0, .6, SOFFIT, WHITE, 8 if m.detail else 5, cap=False)
    m.light(L-3, 0, 5, 14, "ffdca8")
    m.light(-4, -D-1.5, 4, 16, "ffdca8")


def crown(m):
    # The deck stops inside the folded corners and the set back ends.
    cut = L-12*(DECK-119)/(top(L-12)-119)
    m.cap([(-L+7, -D+.1), (cut, -D+.1), (L-.1, -D+ramp(S_CORNER, DECK)+.1), (L-.1, SPLIT), (L-1.4, SPLIT), (L-1.4, D-.1),
           (-L+1.4, D-.1), (-L+1.4, SPLIT), (-L+.1, SPLIT), (-L+.1, -D+ramp(N_CORNER, DECK)+.1)], DECK, STONE)
    y0, y1 = -D+3.6, SPLIT
    # Inside of the tall screens round the roof.
    m.quad((L-.3, y1, DECK), (L-.3, y0, DECK), (L-.3, y0, APEX), (L-.3, y1, APEX), SHADE)
    m.quad((-L+.3, -D+2.4, DECK), (-L+.3, y1, DECK), (-L+.3, y1, NORTH_TOP), (-L+.3, -D+2.4, NORTH_TOP), SHADE)
    a, b = -L+7, L-12
    m.quad((b, -D+.3, DECK), (a, -D+.3, DECK), (a, -D+.3, top(a)), (b, -D+.3, top(b)), SHADE)
    m.quad((L, y0, DECK), (b, -D+.3, DECK), (b, -D+.3, top(b)), (L, y0, APEX), SHADE)
    m.quad((a, -D+.3, DECK), (-L, -D+2.4, DECK), (-L, -D+2.4, NORTH_TOP), (a, -D+.3, top(a)), SHADE)
    m.quad((L-1.3, D-.3, DECK), (-L+1.3, D-.3, DECK), (-L+1.3, D-.3, BACK_TOP), (L-1.3, D-.3, BACK_TOP), SHADE)
    # Lift overrun and plant with the flat rescue pad on top.
    m.box(0, 1, DECK, 34, 13, 8.6, STEEL, top=STONE, bottom=False)
    m.box(4, 1, DECK+8.6, 17, 15, .5, "b9bbb8")


def build(m):
    street(m)
    end(m, 1)
    end(m, -1)
    fins(m, m.wall((L-1.3, D), (-L+1.3, D)), 0, BACK_TOP, 5, 42 if m.detail else 21)
    base(m)
    crown(m)
