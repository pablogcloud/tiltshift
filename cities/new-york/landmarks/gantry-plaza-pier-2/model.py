"""Gantry Plaza State Park Pier 2, the cafe pier. A timber walk on piles leads to
a round-ended deck where a curved steel trellis stands over a counter and stools.

Local axes are east and north. The deck outline is the city's pier record.
"""
from math import atan2, cos, hypot, pi, sin, radians
from art import lit

G = 1.5                     # deck, level with the map's plaza
BOARDS = ("a59887", "9b8e7d")
JOIST = "6a6155"
PILE = "5f6050"
WOOD = "aa9f90"             # weathered top rail and bench slats
STEEL = "9fa6a7"
POST = "8b9292"
SILVER = "bcc2c2"
MESH = "a9aeac"
GRANITE = "cbb0a3"
CAP = "dcc7bc"
PANEL = "cfdccd"            # blank panel on the entry post

# Round river end, then the walk, then the narrower neck beside the gantry.
ROUND = [(-6.13,.64),(-8.59,-8.46),(-24.57,-4.32),(-26.24,-3.6),(-27.61,-2.42),(-28.56,-.88),
         (-29,.88),(-28.95,2.76),(-28.44,4.72),(-27.39,6.44),(-25.88,7.79),(-24.05,8.63),
         (-22.05,8.9),(-21.37,8.86)]
HEAD = ROUND+[(-4.9,5.1)]
WALK = [(-6.13,.64),(18.9,-5.87),(20.01,-1.93),(20.31,-.63),(-4.9,5.1)]
NECK = [(18.9,-5.87),(22,-6.67),(28.54,-8.38),(29.58,-4.31),(22.39,-2.62),(20.01,-1.93)]
OUTLINE = ROUND+[(20.31,-.63),(20.01,-1.93),(22.39,-2.62),(29.58,-4.31),(28.54,-8.38),(22,-6.67)]

TURN = atan2(-.253,.967)    # direction of the walk toward the plaza
AX, AY = cos(TURN), sin(TURN)

# Trellis and counter curve around a point on the north edge of the round end.
CX, CY = -16.6, 5.9
A0, A1 = radians(177), radians(339)

PLACE = dict(name="Gantry Plaza State Park Pier 2", at=[-73.95912,40.74463], angle=0,
             group="park", order=40, view=[-4,0,2.5,19.25,58,24], anchor=[-16,2,5], detail=60,
             area=OUTLINE,
             clear=[OUTLINE],
             pierCut=[[(-29.6,-4.9),(-8.3,-9.3),(-5.4,1.2),(-4.2,5.6),(-22,9.6),(-29.6,9.2)],
                      [(-6.4,.1),(28.4,-8.95),(30.2,-4.1),(20.9,-.2),(-5,5.6)]])


def mix(a, b, t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def along(p):
    return p[0]*AX+p[1]*AY


def cut(ring, limit, sign):
    """Keep the part of a ring on one side of a line across the walk."""
    out = []
    for a,b in zip(ring,ring[1:]+ring[:1]):
        da,db = sign*(along(a)-limit),sign*(along(b)-limit)
        if da >= 0:
            out.append(a)
        if da*db < 0:
            out.append(mix(a,b,da/(da-db)))
    return out


def boards(m, ring, step=.75):
    if not m.detail:
        m.cap(ring,G,BOARDS[0])
        return
    first,last = min(map(along,ring)),max(map(along,ring))
    n = round((last-first)/step)
    for i in range(n):
        a,b = first+(last-first)*i/n,first+(last-first)*(i+1)/n
        part = cut(cut(ring,a,1),b,-1)
        if len(part) > 2:
            m.cap(part,G,BOARDS[i%2])


def deck(m):
    for ring in (HEAD,WALK,NECK):
        boards(m,ring)
        m.cap(ring[::-1],G-.42,JOIST)
    m.sides(OUTLINE,G-.42,OUTLINE,G,JOIST)


def span(ring, t):
    """Where a line across the walk enters and leaves the deck."""
    hits = []
    for a,b in zip(ring,ring[1:]+ring[:1]):
        da,db = along(a)-t,along(b)-t
        if da*db < 0:
            hits.append(mix(a,b,da/(da-db)))
    hits.sort(key=lambda p:p[1])
    return hits[0],hits[-1]


def bents(m):
    n = 13
    for i in range(0,n,1 if m.detail else 2):
        a,b = span(OUTLINE,-26.3+4.42*i)
        w = hypot(b[0]-a[0],b[1]-a[1])
        turn = atan2(b[1]-a[1],b[0]-a[0])
        x,y = mix(a,b,.5)
        m.box(x,y,G-.8,w-.25,.36,.4,JOIST,turn)
        k = max(2,round(w/3)) if m.detail else 2
        feet = [mix(a,b,(.45+(w-.9)*j/(k-1))/w) for j in range(k)]
        for p in feet:
            m.column(*p,-1.6,.19,G+.82,PILE,6 if m.detail else 4,cap=False)
        if m.detail:
            for p,q in zip(feet,feet[1:]):
                m.beam((*p,G-.85),(*q,-.15),.08,PILE,4)


def railing(m, path):
    """Steel posts, a mesh screen and a broad timber top rail."""
    for a,b in zip(path,path[1:]):
        length = hypot(b[0]-a[0],b[1]-a[1])
        turn = atan2(b[1]-a[1],b[0]-a[0])
        x,y = mix(a,b,.5)
        m.box(x,y,G+1.02,length+.08,.2 if m.detail else .24,.1,WOOD,turn)
        n = max(1,round(length/2.1))
        if m.detail:
            for h in (.14,.32,.5,.68,.86):
                m.wire((*a,G+h),(*b,G+h),.013,MESH)
            for i in range(n*3):
                p = mix(a,b,(i+.5)/(n*3))
                m.wire((*p,G+.14),(*p,G+.9),.011,MESH)
        for i in range(0,n,1 if m.detail else 3):
            m.box(*mix(a,b,i/n),G,.13,.09,1.02,POST,turn,top=False,bottom=False)


def inset(ring, d):
    """Move an open run of edge points toward the deck on its left."""
    out = []
    for i,p in enumerate(ring):
        a,b = ring[max(0,i-1)],ring[min(len(ring)-1,i+1)]
        l = hypot(b[0]-a[0],b[1]-a[1])
        out.append((p[0]-(b[1]-a[1])/l*d,p[1]+(b[0]-a[0])/l*d))
    return out


def rails(m):
    south = [(28.3,-8.15),(22,-6.5),(-5.98,.82),(-8.72,-8.22)]
    west = inset(ROUND[2:],.17)
    north = [(20.12,-.77),(19.82,-2.06),(22.35,-2.8),(29.3,-4.45)]
    railing(m,south+west+north)


def lamp(m, x, y):
    """Straight pole with a wide shallow dish held on splayed arms."""
    m.column(x,y,G,.2,.07,SILVER,8 if m.detail else 4)
    m.column(x,y,G,.085,4.05,SILVER,7 if m.detail else 4,.065,cap=False)
    m.column(x,y,G+4.05,.12,.28,lit("ffe6b8"),7 if m.detail else 4)
    if m.detail:
        for i in range(3):
            a = 2*pi*i/3+.4
            m.beam((x,y,G+4.2),(x+.5*cos(a),y+.5*sin(a),G+4.68),.022,STEEL,3)
    n = 14 if m.detail else 7
    m.lathe(x,y,[(0,G+4.62),(.72,G+4.7)],lit("fff0d2"),n)
    m.lathe(x,y,[(.72,G+4.7),(.7,G+4.75),(0,G+4.84)],SILVER,n)
    m.light(x,y,G+4.4,10,"ffc987",True)


def ring_at(r, a):
    return CX+r*cos(a),CY+r*sin(a)


def band(m, r0, r1, z, h, a0, a1, n, tint, tilt=0):
    """Curved flat bar. The outer edge can sit higher than the inner edge."""
    for i in range(n):
        p,q = a0+(a1-a0)*i/n,a0+(a1-a0)*(i+1)/n
        a,b,c,d = ring_at(r0,p),ring_at(r1,p),ring_at(r1,q),ring_at(r0,q)
        lo,hi = z,z+tilt
        m.quad((*a,lo+h),(*b,hi+h),(*c,hi+h),(*d,lo+h),tint)
        m.quad((*d,lo),(*c,hi),(*b,hi),(*a,lo),tint)
        m.quad((*b,hi),(*c,hi),(*c,hi+h),(*b,hi+h),tint)
        m.quad((*d,lo),(*a,lo),(*a,lo+h),(*d,lo+h),tint)
        if i == 0:
            m.quad((*a,lo),(*b,hi),(*b,hi+h),(*a,lo+h),tint)
        if i == n-1:
            m.quad((*c,hi),(*d,lo),(*d,lo+h),(*c,hi+h),tint)


def trellis(m):
    count = 8
    n = 28 if m.detail else 12
    # Open roof of slim curved bars on tilted arms.
    for k in range(4 if m.detail else 2):
        if m.detail:
            r,w = 7.3+.62*k,.26
        else:
            r,w = 7.3+1.5*k,.62
        band(m,r,r+w,G+3.28+.13*(r-7.3),.09,A0,A1,n,STEEL,.13*w)
    for i in range(count):
        a = A0+(A1-A0)*(i+.35)/(count-.3)
        for s in ((-.17,.17) if m.detail else (0,)):
            x,y = ring_at(8.3,a)
            x,y = x-sin(a)*s,y+cos(a)*s
            m.box(x,y,G,.26,.13 if m.detail else .4,3.3,POST,a,top=False,bottom=False)
        p,q = ring_at(7.05,a),ring_at(9.75,a)
        m.beam((*p,G+3.14),(*q,G+3.5),.075,STEEL,4)
        if m.detail or i%2 == 0:
            m.beam((*ring_at(9.2,a),G+3.5),(*ring_at(9.2,a),G+4.15),.022,SILVER,3)
    if m.detail:
        # A light cable strung between the short rods.
        for i in range(count-1):
            a,b = (A0+(A1-A0)*(j+.35)/(count-.3) for j in (i,i+1))
            m.wire((*ring_at(9.2,a),G+4.1),(*ring_at(9.2,b),G+4.1),.012,STEEL)


def counter(m):
    # Counter breaks into three lengths with stools along the inner side.
    total = A1-A0
    for k in range(3):
        a0,a1 = A0+total*(k/3+.025),A0+total*((k+1)/3-.025)
        band(m,8.52,9.02,G+1.04,.06,a0,a1,9 if m.detail else 4,SILVER)
        if not m.detail:
            continue
        for t in (.03,.5,.97):
            m.column(*ring_at(8.82,a0+(a1-a0)*t),G,.045,1.04,STEEL,5,cap=False)
        for i in range(6):
            a = a0+(a1-a0)*(i+.5)/6
            x,y = ring_at(7.85,a)
            m.column(x,y,G,.16,.03,STEEL,6)
            m.column(x,y,G,.04,.72,STEEL,5,cap=False)
            m.box(x,y,G+.72,.42,.42,.045,SILVER,a)
            p = ring_at(7.62,a)
            c,s = -sin(a)*.22,cos(a)*.22
            v = [(p[0]-c,p[1]-s,G+.8),(p[0]+c,p[1]+s,G+.8),
                 (p[0]+c-.07*cos(a),p[1]+s-.07*sin(a),G+1.28),(p[0]-c-.07*cos(a),p[1]-s-.07*sin(a),G+1.28)]
            m.quad(*v,SILVER)
            m.quad(*v[::-1],SILVER)


def bench(m, x, y, a):
    def at(u,v):
        return x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a)
    if not m.detail:
        m.box(x,y,G+.4,2.2,.5,.08,WOOD,a)
        return
    for u in (-.75,.75):
        m.box(*at(u,0),G,.1,.44,.42,STEEL,a,bottom=False)
        m.beam((*at(u,.22),G+.4),(*at(u,.36),G+.92),.035,STEEL,4)
    for v in (-.24,-.08,.08,.24):
        m.box(*at(0,v),G+.42,2.2,.12,.06,WOOD,a)
    for h,v in ((.6,.28),(.74,.32),(.9,.36)):
        m.box(*at(0,v),G+h,2.2,.05,.1,WOOD,a)


def entry(m):
    # Granite posts either side of the threshold. The panel stays blank.
    for x,y in ((28.95,-8.95),(30.05,-4.05)):
        m.box(x,y,G-1.4,.72,.72,2.45,GRANITE,TURN,top=False,bottom=False)
        m.column(x,y,G+1.05,.509,.27,CAP,4,0,phase=TURN+pi/4)
    if m.detail:
        x,y = 28.95+.385*AX,-8.95+.385*AY
        a,b = (x+.2*AY,y-.2*AX),(x-.2*AY,y+.2*AX)
        m.quad((*a,G+.05),(*b,G+.05),(*b,G+.98),(*a,G+.9),PANEL)
    # A stone threshold eases the deck down to the map's plaza.
    a,b = (28.54,-8.38),(29.58,-4.31)
    c,d = (a[0]+2.6*AX,a[1]+2.6*AY),(b[0]+2.6*AX,b[1]+2.6*AY)
    low = G-1.25
    m.quad((*a,G),(*c,low),(*d,low),(*b,G),CAP)
    m.tri((*a,low),(*c,low),(*a,G),GRANITE)
    m.tri((*d,low),(*b,low),(*b,G),GRANITE)


def build(m):
    deck(m)
    bents(m)
    rails(m)
    for t in (.03,.36,.69,.97):
        x,y = mix((-5.9,1.25),(27.6,-7.45),t)
        lamp(m,x,y)
    trellis(m)
    counter(m)
    bench(m,18.3,-1.0,TURN+pi/2+pi)
    if m.detail:
        m.column(19.2,-2.2,G,.27,.85,"3d4543",8)
    entry(m)
