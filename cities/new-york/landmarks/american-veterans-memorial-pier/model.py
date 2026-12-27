"""American Veterans Memorial Pier, the long concrete pier at the foot of 69th Street.

Local x runs along the pier toward Bay Ridge, y across it toward Owl's Head Park.
The map's ground climbs gently toward the shore. The deck stays level above it.
"""
from math import cos, pi, sin
from art import circle, lit, metal, water

WEST, EAST = -91.05, 88.6      # surveyed ends
SOUTH, NORTH = -8.5, 9.6       # surveyed sides
MID, AXIS = -1.2, .55
G = 1.85                       # level deck, close to its surveyed elevation
FOOT = (1.84,1.63)             # shore at the south and north corners
RAMP = 82                      # the last few metres meet the shore from here

PALE = "c3c5c2"
SAND = "cdbea6"
BAND = "a3a8ad"
BLUE = "a9c2cd"
RED = "ab6a5a"
JOINT = "9a9184"
FACE = "bdb29d"
CAP = "8f8778"
PILE = "776f63"
SHADE = water("2b7391")
POST = metal("6d6353")
TOPRAIL = metal("8f8a7f")
MESH = "8a8578"
POLE = metal("c3c9cb")
PLINTH = "a59f93"
IRON = metal("4a4c4f")
SLAT = "6f6860"
STEEL = metal("a9afb1")
SLATE = "4c5862"

# Even rhythm along the pier, mirrored about the middle.
TABLES = [MID+s*(28+18*i) for s in (-1,1) for i in range(3)]
BENCHES = [MID+s*(19+18*i) for s in (-1,1) for i in range(4)]
LAMPS = [MID+s*(15+30*i) for s in (-1,1) for i in range(3)]
PLAZAS = (WEST+8,MID,EAST-14)
GATE = -47.4                   # surveyed ferry gangway joint

PLACE = dict(name="American Veterans Memorial Pier", at=[-74.03774,40.63936], angle=-22.15,
             group="attraction", order=20, anchor=[0,0,4], view=[-6,0,2,18.35,58,38], detail=90,
             area=[(WEST,SOUTH),(EAST,SOUTH),(EAST,NORTH),(WEST,NORTH)],
             clear=[[(WEST,SOUTH),(EAST-.3,SOUTH),(EAST-.3,NORTH),(WEST,NORTH)]],
             pierCut=[[(WEST-1,SOUTH-1),(EAST+.1,SOUTH-1),(EAST+.1,NORTH+.4),(WEST-1,NORTH+.4)]])


def height(x, y):
    return G+(FOOT[y>0]-G)*max(0,min(1,(x-RAMP)/(EAST-RAMP)))


def diamond(x, y, w, d):
    return [(x-w,y),(x,y-d),(x+w,y),(x,y+d)]


def deck(m):
    """One flush surface. Colored concrete is inlaid, so no two faces overlap."""
    a = [(-16.6,SOUTH),(-14.2,.5),(-16.6,NORTH)]
    b = [(-11.6,SOUTH),(-9.2,.5),(-11.2,NORTH)]
    inlays = [diamond(x,AXIS,4.6,4.3) for x in TABLES]
    inlays += [diamond(x,y,2.5,1.45) for x in BENCHES for y in (NORTH-2.3,SOUTH+2.3)]
    plazas = [diamond(x,AXIS,5.8,5.8) for x in PLAZAS]
    for ring in inlays:
        m.cap(ring,G,BLUE)
    for x,ring in zip(PLAZAS,plazas):
        red = circle(x,AXIS,3.95,8,pi/8)
        m.cap(red,G,RED)
        m.cap(ring,G,BLUE,[red[::-1]])
    holes = inlays+plazas
    west = [h[::-1] for h in holes if h[0][0]<-14]
    east = [h[::-1] for h in holes if h[0][0]>-14]
    m.cap([(WEST,SOUTH),*a,(WEST,NORTH)],G,PALE,west)
    m.cap([*a[:1],b[0],b[1],b[2],a[2],a[1]],G,BAND)
    m.cap([b[0],(RAMP,SOUTH),(RAMP,NORTH),b[2],b[1]],G,SAND,east)
    m.quad((RAMP,SOUTH,G),(EAST,SOUTH,FOOT[0]),(EAST,NORTH,FOOT[1]),(RAMP,NORTH,G),SAND)
    if m.detail:
        # Scored joints run in long diagonals across the slab.
        for i in range(10):
            x = WEST+17.2*i
            m.wire((x,SOUTH+.4,G+.012),(x+17.2,NORTH-.4,G+.012),.022,JOINT)
            m.wire((x,NORTH-.4,G+.012),(x+17.2,SOUTH+.4,G+.012),.022,JOINT)


def structure(m):
    low = G-1.05
    m.quad((WEST,SOUTH,low),(RAMP,SOUTH,low),(RAMP,SOUTH,G),(WEST,SOUTH,G),FACE)
    m.quad((RAMP,NORTH,low),(WEST,NORTH,low),(WEST,NORTH,G),(RAMP,NORTH,G),FACE)
    m.quad((RAMP,SOUTH,-.4),(EAST,SOUTH,-.4),(EAST,SOUTH,FOOT[0]),(RAMP,SOUTH,G),FACE)
    m.quad((EAST,NORTH,-.4),(RAMP,NORTH,-.4),(RAMP,NORTH,G),(EAST,NORTH,FOOT[1]),FACE)
    m.quad((WEST,NORTH,low),(WEST,SOUTH,low),(WEST,SOUTH,G),(WEST,NORTH,G),FACE)
    m.quad((WEST,NORTH,low),(RAMP,NORTH,low),(RAMP,SOUTH,low),(WEST,SOUTH,low),CAP)
    n = 14 if m.detail else 7      # farther in, the slab meets the water
    for i in range(n):
        x = WEST+1.6+(40-WEST)*i/(n-1)
        m.box(x,AXIS,low-.35,1,16.6,.4,CAP,top=False)
        for j in range(4 if m.detail else 2):
            y = AXIS+(j/(3 if m.detail else 1)-.5)*15.2
            m.box(x,y,-1.2,.75,.75,low+.9,PILE,top=False,bottom=False)


def railing(m):
    lines = [((EAST-.2,SOUTH+.18),(RAMP,SOUTH+.18)),((RAMP,SOUTH+.18),(WEST+.18,SOUTH+.18)),
             ((WEST+.18,SOUTH+.18),(WEST+.18,NORTH-.18)),((WEST+.18,NORTH-.18),(RAMP,NORTH-.18)),
             ((RAMP,NORTH-.18),(EAST-.2,NORTH-.18))]
    for (ax,ay),(bx,by) in lines:
        length = abs(bx-ax)+abs(by-ay)
        turn = 0 if ay==by else pi/2
        ends = [(ax,ay,height(ax,ay)),(bx,by,height(bx,by))]
        at = lambda h:[(x,y,z+h) for x,y,z in ends]
        m.beam(*at(1.12),.05 if m.detail else .08,TOPRAIL,4 if m.detail else 3)
        n = max(1,round(length/2.45))
        if m.detail:
            for h in (.16,.36,.55,.74,.93):
                m.wire(*at(h),.016 if h>.2 else .03,MESH)
        for i in range(0,n+1,1 if m.detail else 5):
            x,y = ax+(bx-ax)*i/n, ay+(by-ay)*i/n
            m.box(x,y,height(x,y),.13,.09,1.1,POST,turn,bottom=False,top=False)


def lamp(m, x, side):
    """Tall pole that leans in a little and bends over the deck."""
    y = (NORTH-.75) if side>0 else (SOUTH+.75)
    n = 6 if m.detail else 3
    m.box(x,y,G,.55,.55,.95,PLINTH,bottom=False)
    path = [(0,.95),(.75,6.6),(1.05,7.7),(1.7,8.5),(2.6,8.9),(4,9.05)]
    if not m.detail:
        path = [path[i] for i in (0,1,3,5)]
    pts = [(x,y-side*u,G+h) for u,h in path]
    for i,(p,q) in enumerate(zip(pts,pts[1:])):
        m.beam(p,q,.115-.012*i,POLE,n,.103-.012*i)
    hx,hy,hz = pts[-1]
    m.box(hx,hy-side*.3,hz-.05,.32,.8,.12,IRON,bottom=False)
    m.box(hx,hy-side*.32,hz-.09,.26,.62,.04,lit("fff0d2"))
    m.light(hx,hy-side*.3,hz-.2,15,"ffd39a",True)


def table(m, x, y):
    if not m.detail:
        m.box(x,y,G+.45,1.9,1.7,.28,SLAT,bottom=False)
        return
    m.box(x,y,G+.7,1.95,.85,.08,SLAT)
    for s in (-1,1):
        m.box(x,y+s*.82,G+.42,1.9,.38,.07,SLAT)
        for t in (-1,1):
            m.beam((x+s*.68,y+t*.36,G),(x+s*.68,y+t*.2,G+.7),.07,IRON,4)
            m.box(x+s*.68,y+t*.82,G,.1,.3,.42,IRON,top=False,bottom=False)


def bench(m, x, y, side):
    """Backed bench along the rail, open to the middle of the pier."""
    if not m.detail:
        m.box(x,y,G+.2,1.9,.5,.28,SLAT,bottom=False)
        return
    for s in (-1,1):
        m.box(x+s*.72,y,G,.08,.5,.42,IRON,top=False,bottom=False)
    for v in (-.17,.05):
        m.box(x,y+v,G+.42,1.95,.18,.06,SLAT)
    for h in (.58,.76):
        m.box(x,y+side*.27,G+h,1.95,.05,.13,SLAT)


def flagpole(m):
    x,y = WEST+3.2,AXIS
    m.box(x,y,G,.7,.7,.3,PLINTH,bottom=False)
    m.column(x,y,G+.3,.085,9.2,POLE,7 if m.detail else 4,.05)
    m.column(x,y,G+9.5,.1,.16,metal("d9bd72"),6 if m.detail else 4)
    z = G+7.75
    n,rows = (6,13) if m.detail else (1,3)
    def at(u,v):
        return x+.07+2.6*u*cos(.35), y+2.6*u*sin(.35)+.13*sin(u*5)*u, z+1.45*(1-v)-.22*u*u
    for i in range(n):
        for j in range(rows):
            u,w,v,t = i/n,(i+1)/n,j/rows,(j+1)/rows
            tint = "d14f48" if j%2==0 else "fff9ea"
            if (m.detail and i<2 and j<7):
                tint = "395480"
            quad = (at(u,t),at(w,t),at(w,v),at(u,v))
            m.quad(*quad,tint)
            m.quad(*quad[::-1],tint)


def gate(m):
    """Closed entrance to the ferry landing with blank panels."""
    y = NORTH-.5
    for s in (-1,1):
        m.box(GATE+s*1.75,y,G,.4,.32,2.7,SLATE,bottom=False)
        m.box(GATE+s*1.3,y,G,.12,.12,2.6,STEEL,bottom=False)
    m.box(GATE,y,G+2.55,2.7,.14,.14,STEEL)
    if m.detail:
        for s in (-1,1):
            m.box(GATE+s*.03,y,G+.1,.05,.06,2.2,STEEL)
        for h in (.12,.6,1.1,1.6,2.25):
            m.beam((GATE-1.25,y,G+h),(GATE+1.25,y,G+h),.03,STEEL,4)


def build(m):
    # Darker water below the open deck.
    with m.drape():
        m.quad((WEST-.7,SOUTH-.7,.1),(RAMP,SOUTH-.7,.1),(RAMP,NORTH+.6,.1),(WEST-.7,NORTH+.6,.1),SHADE)
        # Narrow edge strips carry it to the shore, clear of the sloping deck.
        m.quad((RAMP,NORTH+.02,.1),(EAST-.5,NORTH+.02,.1),(EAST-.5,NORTH+.35,.1),(RAMP,NORTH+.6,.1),SHADE)
        m.quad((RAMP,SOUTH-.7,.1),(EAST-.5,SOUTH-.5,.1),(EAST-.5,SOUTH-.02,.1),(RAMP,SOUTH-.02,.1),SHADE)
    structure(m)
    deck(m)
    railing(m)
    for x in LAMPS:
        for side in (-1,1):
            lamp(m,x,side)
    for x in TABLES:
        for y in (-1.35,2.45):
            table(m,x,y)
    for x in BENCHES:
        bench(m,x,NORTH-2.3,1)
        bench(m,x,SOUTH+2.3,-1)
    if m.detail:
        for x,y in ((-60,NORTH-1),(9,NORTH-1),(-26,SOUTH+1),(62,SOUTH+1)):
            m.box(x,y,G,.6,.6,.85,PLINTH,top=IRON,bottom=False)
    flagpole(m)
    gate(m)
