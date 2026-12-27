"""Gantry Plaza State Park Pier 3, the zigzag timber sunning pier.

Local x runs along the pier toward the Queens shore, y toward Pier 2.
Heights are above the river. The deck is drawn a little below its surveyed
height so that it meets the map's flatter shoreline.
"""
from math import atan2, cos, hypot, pi, sin
from art import glow, metal

G = 1.2                   # level deck
LAND, HINGE = .56, 26     # threshold height, and where the deck starts to ease down
BOARDS = ("b0a290", "a99b89", "ada08f")
JOIST = "75695b"
CAP = "a58a68"            # broad timber handrail
STEEL = metal("a9aea9")
MESH = "b4bab5"
PILE = "77705c"
OLD = "8b8d71"            # weathered piles left from the freight pier
OLD_TOP = "a89a80"
SEAT = metal("a6a9a5")
CHAISE = "d6c9ae"
GRANITE = "cdb9a8"

# Survey outline, counterclockwise from the south corner of the landing.
RING = [(36.05,7.08), (HINGE,6.96), (17.02,6.85), (16.78,1.48), (-4.79,1.12), (-4.85,-1.95),
        (-24.43,-2.07), (-24.63,3.47), (-34.58,3.27), (-34.8,-5.44), (2.74,-6.5),
        (2.8,-1.57), (24,-1.31), (24.02,1.55), (HINGE,1.67), (36.37,2.3)]
# The railing stops at the granite landing, which has its own walls.
RAIL = RING[:-1]+[(30.06,1.92)]
# x range and the two side edges of each straight run, for the pile bents.
RUNS = [(-34.2,-25.2,-5.3,3.2), (-22.6,-6.4,-5.7,-2.2), (-4.2,2.2,-6.2,.9),
        (5,14.6,-1.4,1.2), (17.6,23.4,-1.2,6.7), (26.2,35.4,1.9,6.8)]

PLACE = dict(name="Gantry Plaza State Park Pier 3", at=[-73.95974,40.744335], angle=-15,
             group="park", order=20, anchor=[-6,-2,3], view=[1,-1,1.2,19.4,55,166], detail=70,
             area=[(-35.2,-6.9),(3.2,-6.9),(3.2,-2),(24.4,-1.7),(24.4,1.2),(36.4,1.9),(36.1,7.4),
                   (16.6,7.2),(16.4,1.9),(-5.2,1.5),(-5.2,-1.6),(-24.1,-1.7),(-24.2,3.8),(-35.2,3.7)],
             clear=[[(-35,-6.7),(36.2,-6.7),(36.2,7.2),(-35,7.2)]],
             pierCut=[[(-35.3,-6),(-24,-6.2),(-24.1,4),(-35.1,3.8)],
                      [(-25,-6.2),(-4,-6.8),(-4,-1.5),(-25,-1.6)],
                      [(-5.3,-6.8),(3.3,-7),(3.3,1.7),(-5.3,1.6)],
                      [(2,-2.1),(18,-1.9),(18,2),(2,1.8)],
                      [(16.3,-1.9),(24.5,-1.8),(24.5,7.4),(16.5,7.3)],
                      [(23.5,1),(36.45,1.8),(36.45,7.55),(23.5,7.4)]])


def high(x):
    """Deck height, level over the river and easing down to the landing."""
    return G+(LAND-G)*max(0,min(1,(x-HINGE)/(36.05-HINGE)))


def mix(a, b, t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def slab(ring, x0, x1):
    """The part of a ring between two x values."""
    for x, side in ((x0,1),(x1,-1)):
        out = []
        for a,b in zip(ring, ring[1:]+ring[:1]):
            p, q = side*(a[0]-x), side*(b[0]-x)
            if p >= 0:
                out.append(a)
            if p*q < 0:
                out.append((x, a[1]+(b[1]-a[1])*p/(p-q)))
        ring = out
        if not ring:
            break
    return ring


def deck(m):
    # Cross planks in courses, closed at the joists beneath.
    step = .6 if m.detail else 80
    for x0,x1 in ((-34.8,HINGE),(HINGE,36.4)):
        n = max(1, round((x1-x0)/step))
        for i in range(n):
            part = slab(RING, x0+(x1-x0)*i/n, x0+(x1-x0)*(i+1)/n)
            if len(part) > 2:
                surface(m, part, 0, BOARDS[i%2 if m.detail else 2])
        surface(m, slab(RING,x0,x1)[::-1], -.42, JOIST)
    for a,b in zip(RING, RING[1:]+RING[:1]):
        p,q = high(a[0]),high(b[0])
        m.quad((*a,p-.42),(*b,q-.42),(*b,q),(*a,p),JOIST)
    # Flush granite threshold at the landing.
    m.quad(*[(x,y,high(x)+.025) for x,y in ((35.75,2.32),(36.34,2.35),(36.02,7.03),(35.5,7.02))],GRANITE)


def surface(m, ring, lift, tint):
    """Fill a ring at deck height plus a constant."""
    clean = [p for p,q in zip(ring, ring[1:]+ring[:1]) if hypot(p[0]-q[0],p[1]-q[1]) > .001]
    k = len(m.faces)
    m.cap(clean, 0, tint)
    m.faces[k:] = [(*[(x,y,high(x)+lift) for x,y,_ in f[:3]],f[3]) for f in m.faces[k:]]


def supports(m):
    for x0,x1,y0,y1 in RUNS:
        n = max(2, round((x1-x0)/(3 if m.detail else 6))+1)
        for i in range(n):
            x = x0+(x1-x0)*i/(n-1)
            if x > 32.5:          # bents stop at the shore
                continue
            z = high(x)
            if m.detail:
                m.box(x,(y0+y1)/2,z-.8,.32,y1-y0,.38,JOIST)
            k = 3 if m.detail and y1-y0 > 5 else 2
            for j in range(k):
                m.column(x, y0+.15+(y1-y0-.3)*j/(k-1), -1.2, .19, z+.8, PILE, 6 if m.detail else 3, cap=False)


def railing(m):
    """Tapered steel posts, mesh panels and a broad timber cap."""
    for a,b in zip(RAIL, RAIL[1:]):
        length, turn = hypot(b[0]-a[0],b[1]-a[1]), atan2(b[1]-a[1],b[0]-a[0])
        nx, ny = -sin(turn), cos(turn)      # inward on a counterclockwise ring
        a, b = [(p[0]+nx*.12,p[1]+ny*.12) for p in (a,b)]
        za, zb = high(a[0]), high(b[0])
        w = .12 if m.detail else .135
        side = [(p[0]+s*nx*w,p[1]+s*ny*w,z) for p,z in ((a,za),(b,zb)) for s in (-1,1)]
        up = [[(x,y,z+h) for x,y,z in side] for h in (1.02,1.12)]
        (e,f,g,h),(e1,f1,g1,h1) = up
        m.quad(e1,g1,h1,f1,CAP)
        m.quad(e,g,g1,e1,CAP)
        m.quad(h,f,f1,h1,CAP)
        if m.detail:
            m.quad(f,h,g,e,CAP)
            m.quad(f,e,e1,f1,CAP)
            m.quad(g,h,h1,g1,CAP)
        n = max(1, round(length/(2.35 if m.detail else 7)))
        last = b[0] > 29        # closing post beside the granite wall
        for i in range(n+1 if last else n):
            x,y = mix(a,b,i/n)
            m.box(x,y,high(x),.1 if m.detail else .16,.2,1.02,STEEL,turn,top=False,bottom=False)
        if m.detail:
            for h in (.12,.88):
                m.beam((*a,za+h),(*b,zb+h),.026,STEEL,3)
            for h in (.31,.5,.69):
                m.wire((*a,za+h),(*b,zb+h),.011,MESH)
            k = max(2, round(length/.6))
            for i in range(1,k):
                x,y = mix(a,b,i/k)
                m.wire((x,y,high(x)+.12),(x,y,high(x)+.88),.011,MESH)


def bench(m, x, y, turn, w=2.3):
    """Backed slat bench. It faces local -y before the turn."""
    def at(u,v):
        return x+u*cos(turn)-v*sin(turn), y+u*sin(turn)+v*cos(turn)
    if not m.detail:
        m.box(*at(0,0),G+.38,w,.55,.08,SEAT,turn,bottom=False)
        m.box(*at(0,.3),G+.46,w,.07,.42,SEAT,turn,bottom=False)
        return
    for u in (-.8,.8):
        m.box(*at(u,.02),G,.09,.5,.42,SEAT,turn,top=False,bottom=False)
        m.beam((*at(u,.24),G+.4),(*at(u,.4),G+.9),.035,SEAT,4)
    for v in (-.24,-.08,.08,.24):
        m.box(*at(0,v),G+.42,w,.12,.05,SEAT,turn)
    for v,h in ((.31,.54),(.35,.68),(.39,.82)):
        m.box(*at(0,v),G+h,w,.05,.1,SEAT,turn)


# Side profile of a lounge chair: distance from the feet, height.
CURVE = [(-1,.3),(-.62,.4),(-.2,.36),(.18,.3),(.5,.46),(.78,.74),(1,.98)]


def chaise(m, x, y, turn, w=.78):
    """Contoured timber lounge chair. The feet point along local -x."""
    def at(u,v,h):
        return x+u*cos(turn)-v*sin(turn), y+u*sin(turn)+v*cos(turn), G+h
    path = CURVE if m.detail else [CURVE[0],CURVE[3],CURVE[-1]]
    for (u,h),(p,k) in zip(path,path[1:]):
        a,b,c,d = at(u,-w/2,h),at(p,-w/2,k),at(p,w/2,k),at(u,w/2,h)
        low = [(*q[:2],q[2]-.09) for q in (a,b,c,d)]
        m.quad(a,b,c,d,CHAISE)
        m.quad(low[3],low[2],low[1],low[0],CHAISE)
        m.quad(low[0],low[1],b,a,CHAISE)
        m.quad(low[2],low[3],d,c,CHAISE)
    for u,h in ((-.72,.28),(.42,.32)):
        m.box(*at(u,0,0)[:2],G,.12,w*.86,h,CHAISE,turn,top=False,bottom=False)


def old_piles(m):
    # Three rows left standing from the earlier pier, on the Pier 2 side.
    for row,(y,first,count) in enumerate(((.7,-22.4,6),(3.5,-21.6,12),(6.3,-22.8,12))):
        for i in range(count):
            if not m.detail and i%2:
                continue
            x = first+2.85*i+.12*((i*7+row*3)%3-1)
            m.column(x, y+.1*((i*5+row)%3-1), -1.2, .17 if m.detail else .22,
                     1.2+G-.25+.12*((i*3+row)%4), OLD, 7 if m.detail else 4, cap=OLD_TOP)


def build(m):
    deck(m)
    supports(m)
    railing(m)
    old_piles(m)
    bench(m,17.75,4.2,pi/2)        # first bay, back to the west rail
    bench(m,23.2,.25,-pi/2,1.9)    # first bay, back to the notch
    bench(m,2.0,-4,-pi/2)          # second bay
    for y,turn in ((1.45,.32),(-.35,.32)):
        chaise(m,-30.6,y,turn)
    # Small blue markers low on the rail posts.
    for x,y in ((-34.4,3),(-34.5,-5.2),(-24.8,3.1),(-14.6,-2.35),(-4.5,.8),(2.4,-6.2),(9.8,1.05),(17.3,6.5),(23.7,-1),(30,6.7)):
        m.box(x,y,high(x)+1.12,.14,.14,.1,glow("8fb8ff"),bottom=False)
        m.light(x,y,high(x)+1.2,3.2,"86aef5")
