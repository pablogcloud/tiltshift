"""Transmitter Park Pier, Greenpoint. Concrete platforms joined by sloping
footbridges zigzag into the East River from the end of Kent Street.

+X is east and +Y is north. Heights are metres above the river. The deck climbs
from the shore to the outer platforms, as recorded by the lidar survey. Only the
shore edge sits .2 m low, to meet the map's slightly flatter park walk.
"""
from math import atan2, cos, hypot, pi, sin

from art import lit, metal, pavement, water

# City survey outline, reduced to its corners, with deck heights from lidar.
NE, SE, SW = (56.89,29.54,1.6), (58.11,18.52,1.6), (41.73,18.49,2.0)
ROOT_S, ROOT_N = (41.59,23.8,2.0), (41.6,27.66,2.0)
BEND_S, BEND_N = (17.19,20.75,2.46), (16.06,24.51,2.46)
MID_IN, MID_N = (-1.0,7.45,3.03), (-4.36,9.48,3.03)
MID_E, MID_SE, MID_SW, MID_W = (.98,6.33,3.03), (-5.47,-4.01,3.03), (-10.36,-.96,3.03), (-6.39,5.68,3.03)
KNEE_S, KNEE_N = (-26.55,2.44,3.47), (-25.68,6.31,3.47)
NOOK_E, NOOK_N, NOOK_W = (-25.16,8.39,3.47), (-29.61,9.35,3.47), (-31.16,3.39,3.47)
TIP_IN, TIP_OUT = (-43.41,-10.26,3.5), (-46.94,-8.22,3.5)
TIP_E, TIP_SW, TIP_N = (-49.87,-20.72,3.5), (-54.71,-17.66,3.5), (-48.51,-7.22,3.5)

# Counterclockwise from the shore, out along the north side and back.
EDGE = [NE,ROOT_N,BEND_N,MID_N,KNEE_N,NOOK_E,NOOK_N,NOOK_W,TIP_OUT,TIP_N,TIP_SW,TIP_E,
        TIP_IN,KNEE_S,MID_W,MID_SW,MID_SE,MID_E,MID_IN,BEND_S,ROOT_S,SW,SE]
SPANS = [(ROOT_S,ROOT_N,BEND_N,BEND_S), (BEND_S,BEND_N,MID_N,MID_IN),
         (MID_W,MID_N,KNEE_N,KNEE_S), (KNEE_S,NOOK_W,TIP_OUT,TIP_IN)]
MID = [MID_E,MID_IN,MID_N,MID_W,MID_SW,MID_SE]
NOOK = [KNEE_S,KNEE_N,NOOK_E,NOOK_N,NOOK_W]
TIP = [TIP_IN,TIP_OUT,TIP_N,TIP_SW,TIP_E]
SLAB = .3

DECK = (pavement("cdc6ba"), pavement("c5beb2"))
CURB = "d9d4c9"
BLOCK = "aaa69d"
CAP = "bab6ac"
GIRDER = "62676a"
PILE = "3b3c3e"
STEEL = metal("c0c4c2")
BLADE = metal("a9aca7")
MESH = "b6bab7"
WOOD = "a9775a"
SHADE = water("2f7f9b")     # river in the shadow of the deck


def offset(path, d):
    """Move an open counterclockwise path inward by d metres, mitred."""
    out = []
    for i,p in enumerate(path):
        n = []
        for a,b in ((path[i-1],p) if i else (p,path[1]),
                    (p,path[i+1]) if i+1 < len(path) else (path[-2],p)):
            l = hypot(b[0]-a[0],b[1]-a[1])
            n.append((-(b[1]-a[1])/l,(b[0]-a[0])/l))
        k = d/(1+n[0][0]*n[1][0]+n[0][1]*n[1][1])
        out.append((p[0]+k*(n[0][0]+n[1][0]),p[1]+k*(n[0][1]+n[1][1]),p[2]))
    return out


def mix(a, b, t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def down(p, d):
    return p[0],p[1],p[2]-d


def outline(m):
    for a,b in zip(EDGE,EDGE[1:]):
        m.quad(down(a,SLAB),down(b,SLAB),b,a,CURB)


def soffit(m, ring, d=SLAB):
    pts = [down(p,d) for p in ring[::-1]]
    for a,b in zip(pts[1:],pts[2:]):
        m.tri(pts[0],a,b,BLOCK)


def span(m, ring):
    """Bridge between platforms: cast slabs over a shallow dark girder."""
    a,b,c,d = ring
    long = hypot(d[0]-a[0],d[1]-a[1])
    n = max(1,round(long/3.1)) if m.detail else 1
    for i in range(n):
        p,q = i/n,(i+1)/n
        m.quad(mix(a,d,p),mix(b,c,p),mix(b,c,q),mix(a,d,q),DECK[i%2])
    soffit(m,ring)
    a,b,c,d = mix(a,b,.16),mix(a,b,.84),mix(d,c,.84),mix(d,c,.16)
    top,low = SLAB,SLAB+.5
    for p,q in ((b,c),(d,a)):
        m.quad(down(p,low),down(q,low),down(q,top),down(p,top),GIRDER)
    m.quad(*[down(p,low) for p in (a,d,c,b)],GIRDER)


def support(m, x, y, turn, w, d, top, depth, piles):
    """Concrete cap on a cluster of dark steel piles."""
    m.box(x,y,top-depth,w,d,depth,CAP,turn)
    for u,v in piles if m.detail else piles[::max(1,len(piles)-1)]:
        m.column(x+u*cos(turn)-v*sin(turn),y+u*sin(turn)+v*cos(turn),-1.5,.3,
                 top-depth+1.6,PILE,8 if m.detail else 4,cap=False)


def platform(m, ring, turn, core, caps):
    """Widened stop: slab, inset block, then one or two pile caps."""
    z = ring[0][2]
    m.cap([p[:2] for p in ring],z,DECK[0])
    soffit(m,ring)
    x,y,w,d = core
    m.box(x,y,z-SLAB-.75,w,d,.75,BLOCK,turn,top=False)
    for s in caps:
        support(m,x+s*cos(turn),y+s*sin(turn),turn,3,d+.9,z-SLAB-.75,.7,
                [(-.8,-1.7),(.8,-1.7),(-.8,1.7),(.8,1.7)])


def railing(m):
    """Bowed flat posts, a tube handrail and a welded grid between them."""
    # Distance inward from the slab edge at each height on the bow.
    lines = {h:offset(EDGE,d) for h,d in ((0,.32),(.22,.21),(.45,.17),(.68,.2),(.9,.28),(1.08,.4))}
    up = lambda h,i,t: (lambda p:(p[0],p[1],p[2]+h))(mix(lines[h][i],lines[h][i+1],t))
    for i in range(len(EDGE)-1):
        long = hypot(EDGE[i+1][0]-EDGE[i][0],EDGE[i+1][1]-EDGE[i][1])
        m.beam(up(1.08,i,0),up(1.08,i,1),.055 if m.detail else .075,STEEL,5 if m.detail else 3)
        n = max(1,round(long/(1.95 if m.detail else 7.8)))
        for j in range(n):
            foot,belly,head = (up(h,i,j/n) for h in (0,.45,1.08))
            if m.detail:
                m.beam(foot,belly,.075,BLADE,4)
                m.beam(belly,head,.075,BLADE,4,.05)
            else:
                m.beam(foot,head,.09,BLADE,3)
        if m.detail:
            for h in (.22,.45,.68,.9):
                m.wire(up(h,i,0),up(h,i,1),.012,MESH)
            k = max(1,round(long/.65))
            for j in range(k):
                m.wire(up(.22,i,(j+.5)/k),up(.9,i,(j+.5)/k),.01,MESH)
        else:
            m.wire(up(.45,i,0),up(.45,i,1),.03,MESH)


def lamp(m, x, y, z, hx, hy):
    """Curved street lamp. hx, hy is the horizontal reach of its arm."""
    n = 7 if m.detail else 4
    m.column(x,y,z,.1,3.35,STEEL,n,.075,cap=False)
    arc = [(x,y,z+3.35),(x+.1*hx,y+.1*hy,z+3.95),(x+.34*hx,y+.34*hy,z+4.38),(x+.75*hx,y+.75*hy,z+4.55)]
    if not m.detail:
        arc = arc[::2]+arc[3:]
    for a,b in zip(arc,arc[1:]):
        m.beam(a,b,.065,STEEL,n-2)
    turn = atan2(hy,hx)
    x,y = x+.98*hx,y+.98*hy
    m.ellipsoid(x,y,z+4.55,.42,.17,.11,metal("858b8b"),8 if m.detail else 5,4 if m.detail else 2,turn)
    m.box(x,y,z+4.4,.44,.2,.05,lit("ffe3b4"),turn)
    m.light(x,y,z+4.36,9,"ffc987",True)


def bench(m, x, y, z, turn, w=2.5):
    """Slatted seat. Its back is on the local +Y side."""
    def at(u,v):
        return x+u*cos(turn)-v*sin(turn), y+u*sin(turn)+v*cos(turn)
    if not m.detail:
        m.box(x,y,z+.38,w,.6,.08,WOOD,turn,bottom=False)
        return
    for u in (-.4,.4):
        m.box(*at(u*w,0),z,.07,.56,.4,STEEL,turn,bottom=False,top=False)
        m.beam((*at(u*w,.27),z+.4),(*at(u*w,.38),z+.86),.035,STEEL,4)
    for v in (-.21,0,.21):
        m.box(*at(0,v),z+.4,w,.18,.06,WOOD,turn)
    for v,h in ((.29,.58),(.33,.76)):
        m.box(*at(0,v),z+h,w,.05,.13,WOOD,turn)


def landing(m):
    n = 4 if m.detail else 1
    for i in range(n):
        p,q = i/n,(i+1)/n
        m.quad(mix(SE,SW,p),mix(NE,ROOT_N,p),mix(NE,ROOT_N,q),mix(SE,SW,q),DECK[i%2])
    soffit(m,[SE,NE,ROOT_N,SW])
    # Threshold slab that tucks under the edge of the park walk.
    out = [(58.2,29.7,1.42),(59.4,18.5,1.42)]
    m.quad(SE,out[1],out[0],NE,DECK[0])
    m.quad(down(SE,.6),down(out[1],.6),out[1],SE,CURB)
    m.quad(down(out[0],.6),down(NE,.6),NE,out[0],CURB)
    for x,y,d in ((43.3,23,8.2),(49.6,23.4,8.6)):
        support(m,x,y,0,1.2,d,1.65,.7,[(0,-3.4),(0,0),(0,3.4)])
    if m.detail:
        # Removable bollards and bicycle hoops where the street meets the deck.
        for i in range(5):
            m.column(55.7-.11*i,20.4+1.75*i,1.6,.07,.95,STEEL,7)
        for i in range(3):
            x,y = 52.2+.75*i,27.45+.09*i
            path = [(x,y-.32,1.6),(x,y-.32,2.45),(x,y-.16,2.66),(x,y+.16,2.66),(x,y+.32,2.45),(x,y+.32,1.6)]
            m.rail(path,.028,STEEL,4)


def river(m):
    """Shaded water under the deck. It covers the park ground that the map
    extends along the pier outline."""
    g = [p[:2] for p in offset(EDGE,-.7)]
    g[0],g[-1] = mix(g[1],g[0],.58),mix(g[-2],g[-1],.6)
    with m.drape():
        for fan in ((1,20,21,22,0),(20,1,2,19),(19,2,3,18),(3,14,15,16,17,18),(14,3,4,13),
                    (13,4,5,6,7),(13,7,8,12),(12,8,9,10,11)):
            for b,c in zip(fan[1:],fan[2:]):
                m.tri(*[(*g[i],.12) for i in (fan[0],b,c)],SHADE)


def around(ring, d=.45):
    """Convex piece grown by d, to clear the flat survey deck without slivers."""
    return [p[:2] for p in offset([ring[-1],*ring,ring[0]],-d)[1:-1]]


PIECES = [(SE,NE,ROOT_N,SW), *SPANS, (MID_E,MID_N,MID_SW,MID_SE),
          (KNEE_S,NOOK_E,NOOK_N,NOOK_W), (TIP_IN,TIP_N,TIP_SW,TIP_E)]

PLACE = dict(name="Transmitter Park Pier", at=[-73.9619,40.7299], angle=0, offset=-.52, group="park", order=20,
             anchor=[-5,2,5], view=[1,4,2,18.55,58,28], detail=60, area=[p[:2] for p in EDGE],
             clear=[[p[:2] for p in EDGE]],
             pierCut=[around(p) for p in PIECES])


def build(m):
    river(m)
    outline(m)
    landing(m)
    for ring in SPANS:
        span(m,ring)
    # Pile cap where the first two bridges meet at an angle.
    support(m,16.7,22.5,21.6*pi/180,2.2,4,2.46-SLAB,.95,[(0,-1.2),(0,1.2)])
    run = atan2(MID_E[1]-MID_SE[1],MID_E[0]-MID_SE[0])
    platform(m,MID,run,(-5.2,1.8,9.8,4.2),(-3.1,3.1))
    platform(m,NOOK,75*pi/180,(-28.3,5.3,5,3.4),(0,))
    platform(m,TIP,run,(-49.2,-13.9,10,4.2),(-3.1,3.1))
    railing(m)
    lamp(m,41.3,27.2,2.0,.1,-2.2)
    lamp(m,16.5,24.0,2.46,.1,-2.1)
    lamp(m,-6.4,8.6,3.03,.3,-2.5)
    lamp(m,-30.4,4.9,3.47,1.7,-.5)
    lamp(m,-48.3,-7.9,3.5,1.1,-2.0)

    def seat(cx, cy, s, t, z, turn):
        bench(m,cx+s*cos(run)-t*sin(run),cy+s*sin(run)+t*cos(run),z,run+turn)
    # Outer platform: pairs facing along both sides and one across the end.
    for s in (-1.9,1.6):
        seat(-49.2,-13.9,s,1.8,3.5,0)
        seat(-49.2,-13.9,s-.4,-1.5,3.5,pi)
    seat(-49.2,-13.9,-4.5,.1,3.5,pi/2)
    for t in (-1.5,1.6):
        seat(-5.2,1.8,-4.3,t,3.03,pi/2)
