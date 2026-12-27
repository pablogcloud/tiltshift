"""Pier 4, the fishing pier at the south end of Gantry Plaza State Park.

Local x runs along the pier toward Center Boulevard, y toward the other piers.
Heights are above the river. The deck is a stepped timber platform on piles,
with a gated gangway down to a low boat dock on its south side.
"""
from math import cos, hypot, pi, sin, atan2, tau
from art import lit, metal

G = 1.5                  # deck, from the surveyed elevation
LOW = .55                # boat dock

BOARDS = ("a39789", "978b7e", "9d9184")
DOCK = ("b0a593", "a59a88")
JOIST = "5f554b"
PILE = "4d473d"
MOSS = "59603f"          # weathered green posts beside the dock
CAP = "8c7b6b"           # heavy timber handrail
SLAT = "7a5f4b"
STEEL = metal("9ba2a1")
POST = metal("7f8685")
MESH = "aab0af"
TABLE = "a3abad"

# Surveyed outline, simplified to its corners. Counterclockwise.
RECTS = [(-46.2, -32.75, -4.7, 4.45), (-32.75, 0, -1.7, 4.45), (0, 16, -1.7, 8.05),
         (16, 33.4, -1.7, 4.4), (33.4, 42.3, -5.0, 4.2)]
RING = [(-46.2,-4.7),(-32.75,-4.7),(-32.75,-1.7),(33.4,-1.7),(33.4,-5),(42.3,-5),(42.3,4.2),
        (33.4,4.2),(33.4,4.4),(16,4.4),(16,8.05),(0,8.05),(0,4.45),(-46.2,4.45)]
FINGERS = [[(-3.0,-4.7),(10.95,-18.3),(12.4,-16.9),(-.85,-4.7)],
           [(6.0,-4.7),(20.25,-17.9),(21.5,-16.45),(8.85,-4.7)]]
# Small corner braces where the fingers meet the walkway.
BRACES = [[(-.85,-4.7),(1.58,-6.94),(1.75,-4.7)], [(8.85,-4.7),(10.92,-6.61),(10.85,-4.7)]]

PLACE = dict(name="Gantry Plaza State Park Pier 4", at=[-73.96013, 40.74399], angle=-14.1,
             group="park", order=60, anchor=[-8,1,5], view=[-3,-2,1,18.75,58,42], detail=80,
             area=RING,
             clear=[[(-47,-5.6),(42.2,-5.2),(42.2,4.8),(16.4,4.8),(16.4,8.5),(-.4,8.5),(-.4,5),(-47,5)]],
             pierCut=[[(-47,-5.3),(-32.6,-5.3),(-32.6,5),(-47,5)],
                      [(-32.6,-5.05),(16.2,-5.05),(16.2,8.6),(-32.6,8.6)],
                      [(16.2,-5.2),(42.45,-5.2),(42.45,4.7),(16.2,4.7)],
                      [(-3.6,-5.05),(10.9,-19.1),(13.2,-16.9),(.4,-5.05)],
                      [(5.4,-5.05),(20.2,-18.7),(22.3,-16.4),(10.1,-5.05)],
                      [(-.9,-4.9),(1.6,-7.4),(2.1,-4.9)], [(8.6,-4.9),(10.9,-7.1),(11.2,-4.9)]])


def mix(a, b, t):
    return tuple(p+(q-p)*t for p, q in zip(a, b))


def decking(m):
    for x0, x1, y0, y1 in RECTS:
        n = max(1, round((x1-x0)/1.1)) if m.detail else 1
        for i in range(n):
            p, q = x0+(x1-x0)*i/n, x0+(x1-x0)*(i+1)/n
            m.quad((p,y0,G),(q,y0,G),(q,y1,G),(p,y1,G),BOARDS[i*7%3 if m.detail else 0])
    m.sides(RING, G-.42, RING, G, JOIST)
    m.cap(RING[::-1], G-.42, JOIST)


def bents(m):
    """Pile rows with cap beams, and cross braces on the visible south face."""
    xs = [-45.2+4.35*i for i in range(20)]
    for i, x in enumerate(xs):
        if not m.detail and i % 2:
            continue
        _, _, y0, y1 = next(r for r in RECTS if x <= r[1])
        m.box(x, (y0+y1)/2, G-.72, .34, y1-y0-.1, .32, JOIST, top=False)
        n = max(3, round((y1-y0)/2.6)) if m.detail else 2
        for j in range(n):
            y = y0+.3+(y1-y0-.6)*j/(n-1)
            m.column(x, y, -1.4, .2, G+.75, PILE, 6 if m.detail else 4, cap=False)
        if m.detail:
            m.beam((x,y0+.3,.1), (x,y1-.3,G-.7), .07, PILE, 4)
            m.beam((x,y1-.3,.1), (x,y0+.3,G-.7), .07, PILE, 4)


def railing(m, path):
    """Broad timber handrail over steel posts and wire-mesh panels."""
    for a, b in zip(path, path[1:]):
        length, turn = hypot(b[0]-a[0], b[1]-a[1]), atan2(b[1]-a[1], b[0]-a[0])
        x, y = mix(a, b, .5)
        m.box(x, y, G+1.03, length+.2, .24, .12, CAP, turn, bottom=m.detail)
        n = max(1, round(length/2.3))
        if m.detail:
            for h in (.14, .36, .58, .8):
                m.wire((*a,G+h), (*b,G+h), .013, MESH)
            m.beam((*a,G+.93), (*b,G+.93), .03, STEEL, 3)
            for i in range(2*n):
                p = mix(a, b, (i+.5)/(2*n))
                m.wire((*p,G+.12), (*p,G+.93), .01, MESH)
        for i in range(0, n+1, 1 if m.detail else 3):
            m.box(*mix(a, b, i/n), G, .08, .16, 1.03, POST, turn, top=False, bottom=False)


def lamp(m, x, y, h=4.9):
    """Slim mast carrying a shallow dish that opens upward."""
    m.column(x, y, G, .08, h-.3, STEEL, 6 if m.detail else 3, .06, cap=False)
    z = G+h
    if m.detail:
        m.column(x, y, G, .16, .12, STEEL, 8)
        m.column(x, y, z-.42, .1, .2, lit("fff0cf"), 6)
        m.lathe(x, y, [(.1,z-.22),(.55,z-.04),(.55,z)], STEEL, 12)
        m.cap([(x+.55*cos(tau*i/12), y+.55*sin(tau*i/12)) for i in range(12)], z, "e9e8e2")
    else:
        m.column(x, y, z-.25, .12, .25, STEEL, 6, .55, cap="e9e8e2")
    m.light(x, y, z-.35, 11, "ffcd92", True)


def bench(m, x, y, w, turn=0):
    if not m.detail:
        m.box(x, y, G+.34, w, .52, .12, SLAT, turn, bottom=False)
        return
    c, s = cos(turn), sin(turn)
    n = max(2, round(w/2.2)+1)
    for i in range(n):
        u = (i/(n-1)-.5)*(w-.5)
        m.box(x+u*c, y+u*s, G, .1, .42, .4, STEEL, turn, top=False, bottom=False)
    for v in (-.18, 0, .18):
        m.box(x-v*s, y+v*c, G+.4, w, .15, .06, SLAT, turn)


def cleaning_table(m):
    """Wavy steel counter for cleaning the catch, with round stools."""
    x, y = -35.3, 2.3
    n = 28 if m.detail else 12
    ring = []
    for i in range(n):
        a = tau*i/n
        u, v = 2.7*cos(a), (.72+.17*cos(3*a+.6))*sin(a)+.22*sin(1.35*2.7*cos(a))
        ring.append((x+u, y+v))
    m.prism(ring, G+.86, G+.95, TABLE, bottom=m.detail)
    m.box(x, y, G, 3.5, .5, .86, POST, top=False, bottom=False)
    if m.detail:
        m.box(x-1.1, y+.02, G+.95, .62, .4, .025, metal("727b7d"), bottom=False)
        m.beam((x-1.1,y+.3,G+.95), (x-1.1,y+.3,G+1.25), .025, STEEL, 4)
        m.beam((x-1.1,y+.3,G+1.25), (x-1.1,y+.08,G+1.2), .025, STEEL, 4)
        for u in (-1.6, -.2, 1.2):
            m.column(x+u, y+1.35, G, .05, .5, STEEL, 5, cap=False)
            m.column(x+u, y+1.35, G+.5, .2, .05, TABLE, 9)


def dock(m):
    """Gate, trussed gangway, low walkway and two mooring fingers."""
    n = 14 if m.detail else 1
    for i in range(n):
        p, q = -6.5+27.8*i/n, -6.5+27.8*(i+1)/n
        m.quad((p,-4.7,LOW),(q,-4.7,LOW),(q,-2.4,LOW),(p,-2.4,LOW),DOCK[i % 2])
    walk = [(-6.5,-4.7),(21.3,-4.7),(21.3,-2.4),(-6.5,-2.4)]
    m.sides(walk, .12, walk, LOW, JOIST)
    for a, b, c, d in FINGERS:
        k = 9 if m.detail else 1
        for i in range(k):
            m.quad((*mix(a,b,i/k),LOW-.03),(*mix(a,b,(i+1)/k),LOW-.03),
                   (*mix(d,c,(i+1)/k),LOW-.03),(*mix(d,c,i/k),LOW-.03),DOCK[i % 2])
        m.sides([a,b,c,d], .1, [a,b,c,d], LOW-.03, STEEL)
        # Paired mooring posts at the outer end.
        for p in (mix(b,c,-.12), mix(b,c,1.12)):
            m.column(*p, -1.4, .17, 3.9, MOSS, 7 if m.detail else 4)
    for ring in BRACES:
        m.prism(ring, .1, LOW-.03, STEEL, cap=DOCK[1])
    # Gangway slopes from the gate to the low walkway.
    ya, yb = -4.25, -2.75
    lo, hi = (20.4,LOW+.08), (33.3,G)
    m.quad((lo[0],ya,lo[1]),(hi[0],ya,hi[1]),(hi[0],yb,hi[1]),(lo[0],yb,lo[1]),"c3c6c3")
    m.quad((lo[0],yb,lo[1]-.1),(hi[0],yb,hi[1]-.1),(hi[0],ya,hi[1]-.1),(lo[0],ya,lo[1]-.1),POST)
    for y in (ya, yb):
        def at(t, h):
            return lo[0]+(hi[0]-lo[0])*t, y, lo[1]+(hi[1]-lo[1])*t+h
        for h in (0, 1.1):
            m.beam(at(0,h), at(1,h), .055, STEEL, 4 if m.detail else 3)
        k = 8 if m.detail else 4
        for i in range(k):
            m.beam(at(i/k,0 if i % 2 else 1.1), at((i+1)/k,1.1 if i % 2 else 0), .035, STEEL, 3)
            if m.detail:
                m.beam(at(i/k,0), at(i/k,1.1), .035, STEEL, 3)
    # Mesh gate at the head of the gangway.
    for y in (-4.95, -4.3, -2.65, -1.95):
        m.box(33.5, y, G, .1, .1, 2.35, STEEL, bottom=False)
    m.box(33.5, -3.45, G+2.28, .08, 3.0, .08, STEEL)
    if m.detail:
        for i in range(9):
            m.wire((33.5,-4.95,G+.2+.25*i), (33.5,-1.95,G+.2+.25*i), .012, MESH)
        for i in range(11):
            m.wire((33.5,-4.8+.27*i,G+.1), (33.5,-4.8+.27*i,G+2.3), .012, MESH)


def old_piles(m):
    """Weathered posts standing beside the deck, left from the older pier."""
    for i in range(6):
        m.column(-30+4.3*i, -3.3-.2*(i % 2), -1.4, .17, 2.1+.25*(i*5 % 3), MOSS, 6 if m.detail else 4)
    for i, x in enumerate((-21.3, -17.2, -13.1, 18.5, 22.6, 26.7, 30.8)):
        m.column(x, 6.2+.3*(i % 2), -1.4, .16, 1.9+.2*(i*3 % 4),
                 MOSS, 6 if m.detail else 4)
    for x in (-5.2, 3.4, 9, 14.6, 20.2):
        m.column(x, -4.95, -1.4, .17, 3.5, MOSS, 6 if m.detail else 4)


def build(m):
    decking(m)
    bents(m)
    e = .16
    railing(m, [(33.55,-1.7-e),(-32.75+e,-1.7+e),(-32.75-e,-4.7+e),(-46.2+e,-4.7+e),(-46.2+e,4.45-e),
                (e,4.45-e),(e,8.05-e),(16-e,8.05-e),(16-e,4.4-e),(33.4,4.4-e),(42.2,4.2-e)])
    railing(m, [(33.6,-5+e),(42.2,-5+e)])
    for i in range(8):
        lamp(m, -32+10.35*i, -1.15)
    # Long timber benches line the north rail, with short ones on the platform.
    bench(m, -23.6, 3.35, 14)
    bench(m, -8, 3.35, 12)
    for x in (3.4, 8, 12.6):
        bench(m, x, 6.7, 2.4)
    bench(m, -44.9, 1.9, 2, pi/2)
    cleaning_table(m)
    dock(m)
    old_piles(m)
    if m.detail:
        m.column(35.2, -1.1, G, .28, .85, "2f4a3a", 9, .32, cap="1f2623")
