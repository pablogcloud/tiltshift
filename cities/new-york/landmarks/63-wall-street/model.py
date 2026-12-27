"""63 Wall Street, the Wall and Hanover Building. X east, Y north, metres.

Outer pier faces stay on the city footprint. Windows sit in shallow recesses.
"""
from math import atan2, cos, pi, sin
from art import ashlar, brick, edges, glass, metal, room_window, standing_seam

PLACE = dict(name="63 Wall Street", at=[-74.00875, 40.70563], angle=0,
             group="tower", view=[-1, 3, 74, 17.75, 52, 128],
             anchor=[2, 0, 141], detail=80, replace=[[-2.24, .97, 6, 6]])

tan = brick("a59277")
pier = brick("b0a087")
spandrel = "684936"
stone = ashlar("c0b49e")
trim = "cfc4ae"
shade = "8f8574"
deck = "a79c8b"
bronze = metal("4b443c")
copper = metal("6f958a")
roof = standing_seam("7d8789")
panes = ["52697a", "465d6e", "5d7483", "3f5463"]
RECESS = .32

PARTY = [(3.92, -9.66), (5.48, -5.92), (9.49, -8.18)]
BASE = [(22.66, 15.25), (-3.13, 31.48), (-6.71, 30.22), (-21.23, -8.5),
        (-19.6, -27.74), (6.17, -24.54), *PARTY]
# From the north face counterclockwise. Values are paired bays per street wall.
# Zero means the single window of the chamfered Wall and Hanover corner.
TIERS = [
    ([(22.66, 15.25), (-3.13, 31.48), (-6.71, 30.22), (-12.7, 14.3), (-4.6, 11.15),
      (-10.6, -6.35), (-21.2, -8.3), (-19.6, -27.74), (6.17, -24.54), *PARTY],
     19.8, 57.4, 11, {0: 6, 1: 0, 2: 3, 3: 2, 4: 4, 5: 2, 6: 4, 7: 5}),
    ([(21.1, 12.35), (-1.9, 27.05), (-5.3, 25.65), (-10.4, 13.25), (-4.6, 11.15),
      (-10.6, -6.35), (-18.6, -7.75), (-16.5, -23.45), (5.6, -20.15), *PARTY],
     57.4, 74.6, 5, {0: 6, 1: 0, 2: 3, 3: 1, 4: 4, 5: 2, 6: 3, 7: 5}),
    ([(18.4, 7.45), (1.1, 17.95), (-2.6, 16.95), (-10.8, -7.05), (-10.3, -16.75),
      (4.9, -14.95), *PARTY],
     74.6, 104.8, 9, {0: 3, 1: 0, 2: 4, 3: 2, 4: 3}),
    ([(17.6, 6.05), (1.4, 16.15), (-1.4, 15.55), (-9.5, -6.75), (-8.9, -15.05),
      (4.6, -13.45), *PARTY],
     104.8, 111.5, 2, {0: 3, 1: 0, 2: 4, 3: 1, 4: 3}),
    ([(16.8, 4.55), (1.7, 13.85), (-.4, 13.25), (-8.1, -8.05), (-7.4, -13.45),
      (4.4, -11.95), *PARTY],
     111.5, 125.1, 4, {0: 3, 2: 4, 3: 1, 4: 3}),
]


def inset(ring, sides):
    """Move only the windowed walls inward, leaving party walls on the lot line."""
    lines = []
    for i, ((x, y), (u, v)) in enumerate(edges(ring)):
        a = atan2(v-y, u-x)
        d = RECESS if i in sides else 0
        lines.append((x-d*sin(a), y+d*cos(a), cos(a), sin(a)))
    out = []
    for i, (x, y, c, s) in enumerate(lines):
        u, v, p, q = lines[i-1]
        t = ((x-u)*s-(y-v)*c)/(p*s-q*c)
        out.append((u+t*p, v+t*q))
    return out


def solid(w, a, b, z, top, paint, proud=0.):
    """Front, returns and top of an engaged pier. Its hidden back is omitted."""
    q = [w.pt(a, z, -RECESS), w.pt(a, z, proud), w.pt(b, z, proud), w.pt(b, z, -RECESS)]
    t = [(x, y, top) for x, y, _ in q]
    for i in range(3):
        w.model.quad(q[i], q[i+1], t[i+1], t[i], paint)
    w.model.quad(*t, paint)


def sash(w, s, z, width, h, out):
    color = panes[round(s*7) % 4]
    w.panel(s, z, width, h, room_window(color, *w.pt(s, z)), out)
    if w.model.detail:
        w.panel(s, z+h*.48, width, .1, bronze, out+.05)


def openings(w, n):
    """Center and width of every window, plus the solid piers between them."""
    if n == 0:
        half = min(.85, w.length*.24)
        c = w.length/2
        return [(c, 2*half)], [(0, c-half), (c+half, w.length)]
    margin = .85 if w.length/n > 4.7 else .35
    pitch = (w.length-2*margin)/n
    width = min(1.52, pitch*.31)
    narrow = min(.58, pitch*.13)
    slots = [(margin+(i+.5)*pitch+d*(width+narrow)/2, width)
             for i in range(n) for d in (-1, 1)]
    stops = [0, *[v for s, k in slots for v in (s-k/2, s+k/2)], w.length]
    return slots, list(zip(stops[::2], stops[1::2]))


def facade(w, n, z, top, floors, crown, court=False):
    slots, piers = openings(w, n)
    head = top-(.25 if crown else 1.45)
    rise = (head-z)/floors
    # The overview keeps every bay and room, with recesses drawn flat.
    sunk = RECESS if w.model.detail else 0
    for i, (a, b) in enumerate(piers if w.model.detail else []):
        solid(w, a, b, z, head, pier if i % 2 == 0 else tan)
    # Far away, dark panes in the enclosed court merge but lit rooms remain.
    merged = court and not w.model.detail
    for s, width in slots:
        w.panel(s, z, width, head-z, "50514f" if merged else spandrel, .05-sunk)
        if w.model.detail:
            # Mullions run on as the vertical ribs between storeys.
            for d in (-.17, .17):
                w.panel(s+d*width, z, width*.06, head-z, "49382f", .21-RECESS)
        for k in range(floors):
            color = room_window(panes[0], *w.pt(s, z+k*rise+.42))
            if merged and color.kind == 66:
                continue
            sash(w, s, z+k*rise+.42, width, rise*.6, .16-sunk)
    if crown:
        return
    # A solid parapet closes every recess and shields the terrace.
    if w.model.detail:
        w.box(w.length/2, head, w.length, .38, top+.75-head, pier, -.19, trim)
    else:
        w.panel(w.length/2, top, w.length, .75, pier, 0)
        w.model.quad(w.pt(0, top+.75), w.pt(w.length, top+.75),
                     w.pt(w.length, top, -.6), w.pt(0, top, -.6), trim)
    if w.model.detail and n:
        for s, width in slots:
            w.panel(s, head+.35, .36, 1, "3f342d", .04)


def base(m):
    walls = list(m.walls(BASE))
    sunk = RECESS if m.detail else 0
    m.prism(inset(BASE, range(5)) if m.detail else BASE, -1.2, 19.8, stone, deck)
    for j, n in ((0, 6), (2, 8), (3, 4), (4, 5)):
        w = walls[j]
        margin = 1.1
        pitch = (w.length-2*margin)/n
        opening = pitch*.5
        centres = [margin+(i+.5)*pitch for i in range(n)]
        stops = [0, *[v for s in centres for v in (s-opening/2, s+opening/2)], w.length]
        for a, b in zip(stops[::2], stops[1::2]) if m.detail else ():
            solid(w, a, b, -1.2, 14.4, stone)
            if m.detail and b-a > 1.3:
                k = 4
                for i in range(k):
                    w.panel(a+(i+.5)*(b-a)/k, 4.7, .12, 9.2, shade, .035)
        for i, s in enumerate(centres):
            entry = j == 0 and i == 3
            w.panel(s, .1 if entry else .8, opening, 3.4 if entry else 2.7,
                    glass("4a5b63"), .05-sunk)
            if entry:
                w.box(s, 3.55, opening+.7, 1.7, .32, bronze, .8)
            w.panel(s, 4.7, opening, 9.7, bronze, .05-sunk)
            for z, h in ((4.95, 2.4), (8.25, 2.35), (11.55, 2.65)):
                pair = [(x, room_window(panes[(i+round(z)) % 4], *w.pt(x, z)))
                        for x in (s-opening*.235, s+opening*.235)]
                if not m.detail and pair[0][1] == pair[1][1]:
                    w.panel(s, z, opening*.9, h, pair[0][1], .11)
                    continue
                for x, color in pair:
                    w.panel(x, z, opening*.43, h, color, .11-sunk)
                if m.detail:
                    w.panel(s, z+h*.5, opening, .09, bronze, .16-RECESS)
            if m.detail:
                for z in (7.5, 10.75):
                    for d in (-.3, 0, .3):
                        w.panel(s+d*opening, z, .3, .6, shade, .1-RECESS)
            # The fifth floor alternates broad windows with blank medallions.
            for d in (-1, 1):
                x = s+d*opening*.27
                w.panel(x, 15.95, opening*.5, 2.25,
                        room_window(panes[(i+d) % 4], *w.pt(x, 16)), .06)
            if m.detail:
                w.panel(s, 15.95, .1, 2.25, bronze, .1)
                w.panel(s, 17, opening, .09, bronze, .1)
        if m.detail:
            solid(w, 0, w.length, 14.4, 19.1, stone, .005)
        for i in range(n+1):
            s = min(max(margin+i*pitch, 1.15), w.length-1.15)
            medal(w, s, 17.05)
        ledge(w)
    corner(walls[1])


def ledge(w):
    w.box(w.length/2, 14.45, w.length+.12, .5, .42, trim, 0)
    w.box(w.length/2, 19.1, w.length+.2, .85, .75, trim, 0)
    if w.model.detail:
        n = round(w.length/1.0)
        for i in range(n):
            w.panel((i+.5)*w.length/n, 18.55, .42, .5, shade, .06)


def medal(w, s, z):
    n = 8 if w.model.detail else 5
    for r, out, color in ((.98, .06, shade), (.8, .12, trim)):
        if color == trim and not w.model.detail:
            continue
        def rim(i):
            return w.pt(s+r*cos(2*pi*i/n), z+r*sin(2*pi*i/n), out)
        for i in range(n):
            w.model.tri(w.pt(s, z, out), rim(i), rim(i+1), color)


def corner(w):
    """The bank's pedimented doorway below a small balcony, with no lettering."""
    m, c = w.model, w.length/2
    if m.detail:
        solid(w, 0, w.length, -1.2, 19.1, stone)
    w.panel(c, 0, 1.7, 3.1, glass("4a5b63"), .06)
    for d in (-1, 1):
        w.box(c+d*1.1, 0, .4, .5, 4.1, trim, .1)
    w.box(c, 3.2, 2.6, .5, .95, trim, .1)
    m.tri(w.pt(c-1.65, 4.15, .5), w.pt(c+1.65, 4.15, .5), w.pt(c, 5.2, .5), trim)
    for a, b in ((-1.65, 0), (0, 1.65)):
        za, zb = (4.15, 5.2) if a else (5.2, 4.15)
        m.quad(w.pt(c+a, za, .5), w.pt(c+b, zb, .5), w.pt(c+b, zb), w.pt(c+a, za), shade)
    w.box(c, 9.7, 2.3, .7, 1.3, trim, .2)
    for z, h in ((11.1, 2.7), (15.95, 2.25)):
        sash(w, c, z, 1.75, h, .06)
    m.beam(w.pt(c, 10.5, .5), w.pt(c, 14.2, 3.2), .07, metal("b8b5a6"), 4)
    ledge(w)


def bird(w, s):
    """Copper prow above a stone buttress, simplified to folded planes."""
    m = w.model
    a, b = w.pt(s-.46, 128.7, .3), w.pt(s+.46, 128.7, .3)
    top, tip = w.pt(s, 130.75, .15), w.pt(s, 130.15, 2.15)
    m.tri(a, tip, top, copper)
    m.tri(tip, b, top, copper)
    m.tri(b, tip, a, copper)
    m.tri(b, a, top, copper)
    if m.detail:
        for d in (-1, 1):
            m.beam(w.pt(s+d*.38, 129, .45), w.pt(s+d*.2, 130.85, .2), .13, copper, 4, .04)


def octagon(w, s, z, width, h, paint, out):
    k = .32
    p = [(-.5, k*.9), (-.5+k, 0), (.5-k, 0), (.5, k*.9),
         (.5, 1-k*.9), (.5-k, 1), (-.5+k, 1), (-.5, 1-k*.9)]
    q = [w.pt(s+x*width, z+y*h, out) for x, y in p]
    for i in range(1, 7):
        w.model.tri(q[0], q[i], q[i+1], paint)


def crown(m):
    ring, _, z, _, sides = TIERS[-1]
    m.prism(ring, z, 130.1, stone, deck)
    for j, w in enumerate(m.walls(ring)):
        if j not in sides:
            if j == 1:
                w.box(w.length/2, 129.6, w.length, .5, 1, trim, -.1)
            continue
        n = sides[j]
        margin = .85 if w.length/n > 4.7 else .35
        pitch = (w.length-2*margin)/n
        for i in range(n):
            s = margin+(i+.5)*pitch
            width = min(2.5, pitch*.55)
            octagon(w, s, 125.85, width+.4, 2.9, trim, .05)
            octagon(w, s, 126.05, width, 2.5,
                    room_window(panes[i % 4], *w.pt(s, 126)), .12)
            if m.detail:
                for d in (-.17, .17):
                    w.panel(s+d*width, 126.05, .08, 2.5, bronze, .17)
                w.panel(s, 127.25, width, .08, bronze, .17)
        w.box(w.length/2, 129.6, w.length, .5, 1, trim, -.1)
        if m.detail:
            k = round(w.length/.9)
            for i in range(k):
                a = w.length/k
                m.tri(w.pt(i*a, 129.62, .19), w.pt((i+1)*a, 129.62, .19),
                      w.pt((i+.5)*a, 130.2, .19), shade)
        for i in range(n+1):
            s = min(max(margin+i*pitch, .45), w.length-.45)
            w.box(s, 124.6, .85, .6, 4.5, trim, .1)
            if j in (0, 2):
                bird(w, s)


def buttresses(m, ring, top, sides):
    """Broad piers climb past the two narrow upper ledges."""
    walls = list(m.walls(ring))
    for j, n in sides.items():
        w = walls[j]
        if not n:
            continue
        margin = .85 if w.length/n > 4.7 else .35
        pitch = (w.length-2*margin)/n
        for i in range(n+1):
            s = min(max(margin+i*pitch, .6), w.length-.6)
            a, b = w.pt(s-.55, top+.7, .03), w.pt(s+.55, top+.7, .03)
            c, d = w.pt(s+.55, top+.7, -1.3), w.pt(s-.55, top+.7, -1.3)
            e, f = w.pt(s, top+2.5, -.35), w.pt(s, top+2.9, -1.3)
            m.tri(a, b, e, pier)
            m.quad(b, c, f, e, pier)
            m.quad(d, a, e, f, pier)


def hip(m):
    a, b, c, d = (14.2, 3.5), (1.6, 11.45), (-6.4, -8.6), (-6.1, -12.2)
    e, f, g = (2.8, -10.6), (5.4, -5.3), (9.6, -7.6)
    S, K, E = (-2.4, -6.85), (4.3, 2.3), (6.7, 1.05)
    ring = [a, b, c, d, e, f, g]
    m.prism(ring, 130.1, 130.65, trim, False)
    def lo(p): return (*p, 130.65)
    s, k, r = (*S, 136.9), (*K, 138.8), (*E, 138.8)
    for face in ((lo(a), lo(b), k, r), (lo(b), lo(c), s, k),
                 (lo(e), lo(f), k, s), (lo(f), lo(g), r, k)):
        m.quad(*face, roof)
    for face in ((lo(c), lo(d), s), (lo(d), lo(e), s), (lo(g), lo(a), r)):
        m.tri(*face, roof)
    # Mechanical well at the meeting of the two roof ridges.
    t = -.55
    m.box(5.4, 1.7, 135.7, 4.7, 3.5, 3.15, metal("66777a"), t, "383e40", False)
    for x, y, w, h in ((4.3, 2.3, 1.4, .8), (6.4, 1.2, 1.7, 1.25)):
        m.box(x, y, 138.85, w, 1.5, h, metal("b4b8b2"), t, bottom=False)
    if m.detail:
        for p, q in ((lo(b), k), (s, k), (lo(c), s), (lo(d), s), (lo(e), s),
                     (lo(a), r), (lo(g), r)):
            m.beam(p, q, .1, metal("8b9c9d"), 4)


def build(m):
    base(m)
    for i, (ring, z, top, floors, sides) in enumerate(TIERS):
        last = i == len(TIERS)-1
        m.prism(inset(ring, sides) if m.detail else ring, z, top, tan, False if last else deck)
        walls = list(m.walls(ring))
        for j, n in sides.items():
            facade(walls[j], n, z, top, floors, last, i < 2 and j in (3, 4, 5))
        if i in (2, 3):
            buttresses(m, ring, top, sides)
        if i > 1:
            # Rooms on the lot-line wall begin above the lower neighbor.
            w = walls[-1]
            first = 0 if i > 2 else 8
            rise = (top-z)/floors
            for k in range(first, floors):
                for q in (.18, .3, .62, .74):
                    sash(w, w.length*q, z+k*rise+.6, 1.35, 1.9, .06)
    crown(m)
    hip(m)
    # Small bulkhead on the south terrace.
    m.box(0, -18, 74.6, 3.2, 1.5, 1.7, metal("a4a59e"), .12, bottom=False)
