"""Soundview Ferry Landing at Clason Point. A long concrete pier, an aluminum
gangway and a moored barge under a white scalloped canopy.

Local x runs east and y north. Heights are above the river. Plan corners come
from the city's hydrography structure survey.
"""
from math import atan2, cos, hypot, pi, sin
from art import clear_glass, lit, metal

PIER = 2.19             # surveyed deck elevation
BARGE = 1.75            # floating deck

# Pier corners: shore west, shore east, river east, river west.
A, B, C, D = (-14.22,51.03), (-8.18,51.96), (.76,-7.9), (-5.15,-8.78)
# Gangway centreline, then the barge.
HEAD, FOOT, WIDE = (-1.89,-8.96), (10.08,-29.16), 2.9
HULL, TURN, LONG, DEEP = (12.26,-33.9), .5306, 26.3, 10.36

CONCRETE = "dad6cc"
ASPHALT = "b9b5ac"
EDGE = "c9c5bb"
UNDER = "8f8c85"
PILE = "77746e"
BLACK = "24282b"
GALV = metal("aab1b4")
MESH = "a3aaad"
ALU = metal("dfe3e4")
TREAD = "bcb09a"
STEEL = "59646b"
DECK = "8d9396"
FABRIC = "e6e7e3"
LINING = "d6d5cd"
YELLOW = "e0b63c"
BANNER = "66a9d2"
BOARD = "3c464e"


def on(c, a, u, v):
    return c[0]+u*cos(a)-v*sin(a), c[1]+u*sin(a)+v*cos(a)


def barge(u, v):
    return on(HULL,TURN,u,v)


def box_ring(u, v, w, d):
    return [barge(u+a*w/2,v+b*d/2) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]


PLACE = dict(name="Soundview Ferry Landing", at=[-73.848843,40.804497], angle=0,
             group="attraction", anchor=[12.26,-33.9,7], view=[2,-6,2,18.75,58,-38], detail=80,
             area=[A,B,C,barge(13.2,5.2),barge(13.2,-5.2),barge(-13.2,-5.2),barge(-13.2,5.2),D],
             clear=[[(-16.2,63.9),(-10.1,64.8),C,D],box_ring(0,0,27,11)],
             pierCut=[[(-14.6,51.6),(-7.8,52.4),(1.2,-8.2),(-5.6,-9.2)],
                      [(-3.9,-9.6),(-.1,-7.4),(12.2,-28),(8.1,-30.4)],
                      box_ring(0,0,27,11)])


def mix(a, b, t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def pier(t, s):
    """t from shore (0) to river (1), s metres east of the west edge."""
    p, q = mix(A,D,t), mix(B,C,t)
    return mix(p,q,s/hypot(q[0]-p[0],q[1]-p[1]))


AXIS = atan2(D[1]-A[1],D[0]-A[0])


def railing(m, a, b, step=2.44):
    """Galvanized pipe rail with mesh drawn as a few taut lines."""
    length = hypot(b[0]-a[0],b[1]-a[1])
    top = [(p[0],p[1],p[2]+1.1) for p in (a,b)]
    m.beam(*top,.04 if m.detail else .07,GALV,4 if m.detail else 3)
    if m.detail:
        low = [(p[0],p[1],p[2]+.14) for p in (a,b)]
        m.beam(*low,.028,GALV,3)
        for h in (.38,.62,.86):
            m.wire((*a[:2],a[2]+h),(*b[:2],b[2]+h),.011,MESH)
    n = max(1,round(length/(step if m.detail else step*4)))
    for i in range(n+1):
        x,y,z = mix(a,b,i/n)
        m.column(x,y,z,.035 if m.detail else .06,1.1,GALV,4 if m.detail else 3,cap=False)


def lamp(m, x, y, z):
    """Black park post with one frosted lantern."""
    if m.detail:
        m.lathe(x,y,[(.24,z),(.22,z+.28),(.11,z+.75),(.07,z+1),(.055,z+3.7),(.13,z+3.85),(.1,z+3.95)],BLACK,8)
        m.lathe(x,y,[(.11,z+3.95),(.2,z+4.35)],lit("ffeccb"),8)
        m.lathe(x,y,[(.23,z+4.35),(.14,z+4.5),(0,z+4.62)],BLACK,8)
    else:
        m.column(x,y,z,.09,3.95,BLACK,3,cap=False)
        m.column(x,y,z+3.95,.19,.45,lit("ffeccb"),4,cap=BLACK)
        m.column(x,y,z+4.4,.2,.22,BLACK,4,0)
    m.light(x,y,z+4.15,11,"ffcb8d",True)


def fixed_pier(m):
    ring = [D,C,B,A]
    m.prism(ring,PIER-.45,PIER,EDGE,CONCRETE,bottom=True)
    # Pile bents under the deck.
    n = 9 if m.detail else 5
    for i in range(n):
        t = .1+.87*i/(n-1)
        x,y = pier(t,3.05)
        m.box(x,y,PIER-1.05,.95,5.7,.6,UNDER,AXIS)
        for s in (1.1,5):
            m.column(*pier(t,s),-2,.38,PIER+.95,PILE,8 if m.detail else 5,cap=False)
    if m.detail:
        # Fine pour joints across the walkway.
        for i in range(1,10):
            a,b = pier(i/10,.25),pier(i/10,5.85)
            m.wire((*a,PIER+.012),(*b,PIER+.012),.012,UNDER)
    for s in (.16,5.95):
        railing(m,(*pier(.004,s),PIER),(*pier(.996,s),PIER))
    # Return rails leave the gangway opening clear.
    for p,q in ((.16,1.35),(5.2,5.95)):
        railing(m,(*pier(.996,p),PIER),(*pier(.996,q),PIER))
    for t in (.025,.29,.56,.925):
        lamp(m,*pier(t,.5),PIER)
    gate(m)
    apron(m)


def apron(m):
    """Paved approach. It eases the surveyed deck down to the map's low lawn."""
    run = 13/60.5
    p,q = pier(-run,.0),pier(-run,6.11)
    top = [(*A,PIER),(*B,PIER),(*q,.1),(*p,.1)]
    low = [(x,y,-.6) for x,y,_ in top]
    m.quad(top[0],top[1],top[2],top[3],ASPHALT)
    for i,j in ((0,3),(2,1)):
        m.quad(top[i],top[j],low[j],low[i],EDGE)
    # Solid abutment under the landward end of the deck.
    a,b = pier(.035,.2),pier(.035,5.9)
    m.quad((*a,-.6),(*b,-.6),(*b,PIER-.45),(*a,PIER-.45),UNDER)
    for u,v in ((A,a),(b,B)):
        m.quad((*u,-.6),(*v,-.6),(*v,PIER-.45),(*u,PIER-.45),UNDER)
    for s in (.16,5.95):
        railing(m,(*pier(-run*.6,s),PIER+(.1-PIER)*.6),(*pier(0,s),PIER))


def gate(m):
    t = .945
    west, east = pier(t,1), pier(t,5.1)
    for p in (west,east):
        m.box(*p,PIER,.3,.34,2.75,BOARD,AXIS)
        # Blank banner on its own mast.
        m.column(*p,PIER+2.75,.035 if m.detail else .06,2.75,GALV,4,cap=False)
        m.box(*p,PIER+3.3,.05,.78,1.95,BANNER,AXIS)
        if m.detail:
            for h in (3.22,5.27):
                m.box(*p,PIER+h,.07,.95,.06,GALV,AXIS)
    m.beam((*west,PIER+2.62),(*east,PIER+2.62),.07,GALV,4)
    if m.detail:
        for a,b in ((pier(t,.16),west),(east,pier(t,5.95))):
            for h in (.15,1.2,2.2):
                m.beam((*a,PIER+h),(*b,PIER+h),.028,GALV,3)
        # Two mesh leaves folded back beside the opening.
        for s in (1.3,4.8):
            a,b = pier(t,s),pier(t-.026,s)
            for h in (.12,1.2,2.25):
                m.beam((*a,PIER+h),(*b,PIER+h),.03,GALV,3)
            m.beam((*b,PIER+.12),(*b,PIER+2.25),.03,GALV,3)
            for h in (.5,.85,1.55,1.9):
                m.wire((*a,PIER+h),(*b,PIER+h),.011,MESH)
        # Blank information board by the west rail.
        x,y = pier(.86,.45)
        m.box(x,y,PIER+.95,1.35,.07,1.15,BOARD,AXIS)
        for t2 in (.852,.868):
            m.column(*pier(t2,.45),PIER,.035,.95,GALV,4,cap=False)


def gangway(m):
    dx,dy = FOOT[0]-HEAD[0],FOOT[1]-HEAD[1]
    length = hypot(dx,dy)
    nx,ny = -dy/length,dx/length
    foot = (FOOT[0]+dx/length*.9,FOOT[1]+dy/length*.9)
    hi,lo = PIER+.05,BARGE+.18

    def at(t, s, h=0):
        x,y = mix(HEAD,foot,t)
        return x+nx*s,y+ny*s,hi+(lo-hi)*t+h

    w = WIDE/2
    m.quad(at(0,w-.2),at(0,-w+.2),at(1,-w+.2),at(1,w-.2),TREAD)
    m.quad(at(0,-w,-.16),at(0,w,-.16),at(1,w,-.16),at(1,-w,-.16),UNDER)
    r = .075
    for s in (-w,w):
        m.beam(at(0,s,-.06),at(1,s,-.06),.1,ALU,4)
        m.beam(at(0,s,1.2),at(1,s,1.2),r,ALU,4)
        n = 16 if m.detail else 6
        for i in range(n):
            p,q = i/n,(i+1)/n
            if m.detail:
                m.beam(at(p,s,0),at(p,s,1.2),.045,ALU,4)
            m.beam(at(p,s,0 if i<n/2 else 1.2),at(q,s,1.2 if i<n/2 else 0),.05 if m.detail else .07,ALU,4 if m.detail else 3)
        m.beam(at(1,s,0),at(1,s,1.2),.055,ALU,4)
    # Hinge plates at either end, safety yellow on the nosing.
    if m.detail:
        for t in (.004,.982):
            m.quad(at(t,w-.2,.015),at(t,-w+.2,.015),at(t+.012,-w+.2,.015),at(t+.012,w-.2,.015),YELLOW)
        for i in range(1,24):
            m.wire(at(i/24,-w+.22,.012),at(i/24,w-.22,.012),.01,UNDER)
    for t in (.25,.75):
        m.light(*at(t,0,1.1),4.5,"ffe2b5")


# Canopy: six fabric bays between seven arched ribs.
BAYS, SPAN, HALF = 6, 21.2, 4.65
EAVE, RISE = 2.75, 1.65


def fabric(u, k):
    """Point on the membrane. u runs along the barge, k from -1 to 1 across."""
    bay = (u/SPAN+.5)*BAYS
    dip = sin(pi*(bay-int(min(bay,BAYS-1e-9))))
    v = k*(HALF-.42*dip*abs(k)**3)
    return v, BARGE+EAVE+RISE*(1-abs(k)**2.3)-.24*dip*(1-.3*abs(k))


def canopy(m):
    per, across = (6,12) if m.detail else (2,6)
    us = [SPAN*(i/(BAYS*per)-.5) for i in range(BAYS*per+1)]
    ks = [2*j/across-1 for j in range(across+1)]
    grid = []
    for i,u in enumerate(us):
        # Ribs sit exactly on bay boundaries.
        row = []
        for k in ks:
            if i%per==0:
                v,z = k*HALF,BARGE+EAVE+RISE*(1-abs(k)**2.3)
            else:
                v,z = fabric(u,k)
            row.append((*barge(u,v),z))
        grid.append(row)
    for a,b in zip(grid,grid[1:]):
        for j in range(across):
            m.quad(a[j],b[j],b[j+1],a[j+1],FABRIC)
            under = [(x,y,z-.07) for x,y,z in (a[j+1],b[j+1],b[j],a[j])]
            m.quad(*under,LINING)
    for i in range(BAYS+1):
        u = SPAN*(i/BAYS-.5)
        if m.detail:
            arch = [(p[0],p[1],p[2]-.13) for p in grid[i*per][::2]]
            m.rail(arch,.055,GALV,4)
        if m.detail or i%2==0:
            for s in (-1,1):
                m.column(*barge(u,s*(HALF-.12)),BARGE,.08,EAVE,GALV,6 if m.detail else 3,cap=False)
    for u in (-7.1,0,7.1):
        m.light(*barge(u,0),BARGE+3.7,8.5,"ffe3b4",True)


def guide(m, x, y, top, r=.43, fender=False):
    n = 14 if m.detail else 7
    m.column(x,y,-2,r,top+2,BLACK,n)
    if fender:
        m.lathe(x,y,[(.88,-.6),(.88,1.55),(.55,1.95),(.44,1.95)],"1d2022",n)


def landing(m):
    m.prism(box_ring(0,0,LONG,DEEP),-.7,BARGE,STEEL,DECK)
    if m.detail:
        # Rubbing strips along the hull.
        for v in (-1,1):
            x,y = barge(0,v*(DEEP/2+.07))
            m.box(x,y,BARGE-.42,LONG,.14,.24,BLACK,TURN)
        for s in (-1,1):
            x,y = barge(s*(LONG/2+.07),0)
            m.box(x,y,BARGE-.42,.14,DEEP,.24,BLACK,TURN)
    # River side is closed by a rail and clear wind screens.
    e,f = LONG/2-.2,DEEP/2-.2
    rail = lambda a,b: railing(m,(*barge(*a),BARGE),(*barge(*b),BARGE))
    rail((-e,-f),(e,-f))
    rail((-e,f),(-3.55,f))
    rail((.55,f),(e,f))
    for s in (-1,1):
        rail((s*e,-f),(s*e,-1.55))
        rail((s*e,1.55),(s*e,f))
    if m.detail:
        for i in range(BAYS):
            u = SPAN*((i+.5)/BAYS-.5)
            a,b = barge(u-1.55,-HALF+.05),barge(u+1.55,-HALF+.05)
            m.quad((*a,BARGE+.25),(*b,BARGE+.25),(*b,BARGE+2.2),(*a,BARGE+2.2),clear_glass("b5d3dc"))
            m.beam((*a,BARGE+2.2),(*b,BARGE+2.2),.03,GALV,3)
        # Bench rows under the cover.
        for u in (-7.1,-3.6,3.6,7.1):
            for v in (-2.9,):
                x,y = barge(u,v)
                m.box(x,y,BARGE+.4,2.3,.46,.08,GALV,TURN)
                for d in (-.85,.85):
                    m.box(*barge(u+d,v),BARGE,.08,.4,.4,BOARD,TURN,bottom=False)
        x,y = barge(8.9,3.2)
        m.box(x,y,BARGE,1.1,.6,1.35,BOARD,TURN,bottom=False)
    # A boarding ramp and lifting frame at each short end.
    for s in (-1,1):
        a = [(*barge(s*10.9,v),BARGE+.12) for v in (-.95,.95)]
        b = [(*barge(s*14.5,v),BARGE+.42) for v in (-.95,.95)]
        q = (a[0],b[0],b[1],a[1])
        m.quad(*(q if s>0 else q[::-1]),TREAD)
        w = [(x,y,z-.14) for x,y,z in q]
        m.quad(*(w[::-1] if s>0 else w),UNDER)
        for v in (-1.02,1.02):
            p,o = barge(s*10.9,v),barge(s*14.5,v)
            m.beam((*p,BARGE+.05),(*o,BARGE+.35),.08,ALU,4)
            m.beam((*p,BARGE+1.15),(*o,BARGE+1.45),.045 if m.detail else .07,ALU,4 if m.detail else 3)
            for k in (range(5) if m.detail else (4,)):
                x,y = mix(p,o,k/4)
                m.beam((x,y,BARGE+.05+.075*k),(x,y,BARGE+1.15+.075*k),.035,ALU,3)
        for v in (-1.35,1.35):
            m.box(*barge(s*12.55,v),BARGE,.2,.2,3,GALV,TURN,bottom=False)
        m.box(*barge(s*12.55,0),BARGE+2.85,.2,2.9,.2,GALV,TURN)
    # Four mooring piles in collars, two freestanding fender piles.
    for s in (-1,1):
        for v in (-1,1):
            x,y = barge(s*12.1,v*(DEEP/2+.62))
            guide(m,x,y,7.4)
            m.box(*barge(s*12.1,v*(DEEP/2+.45)),BARGE-.32,1.5,1.3,.3,STEEL,TURN)
        guide(m,*barge(s*28,10),6.8,.45,True)


def build(m):
    fixed_pier(m)
    gangway(m)
    landing(m)
    canopy(m)
