"""Louis J. Valentino, Jr. Pier, Red Hook.

A narrow concrete walk with small pointed lookouts, ending in a square head
turned toward the harbor. X runs east, Y north, heights are above the river.
The map's shore is lower than the surveyed one, so the last 13 m ramp down to it.
"""
from math import atan2, cos, hypot, pi, sin
from art import circle, edges, lit, metal, water

Z = 1.94                        # surveyed deck, 6.36 ft
CONCRETE = "c9bfae"
EDGE = "bdb6a8"
UNDER = "7f7a71"
PALE = "e2dccd"
DARK = "5d5e60"
STEEL = metal("a9b0b1")
MESH = "a9b0b1"
BLACK = metal("2d3033")
SLAT = "35383a"
TIMBER = "66594a"
WET = "443f38"
SHADE = water("2f7f9b")         # river in the shadow of the deck
BEND, SHORE, DROP = 62.2, 75.7, 1.0

# Counterclockwise from the north side of the bulkhead.
RING = [(75.7,-6.4),(62.2,-6.7),(59.1,-4.3),(56.3,-7.4),(44,-7.8),(41,-5.4),(37.9,-8.5),
        (26,-8.9),(22.8,-6.3),(19.9,-9.4),(7.9,-10.2),(4.7,-7.6),(2,-10.5),(-10.9,-11.1),
        (-21.3,-2),(-30.7,-12.5),(-20.1,-22),(-14.6,-15.7),(23.5,-13.6),(26.4,-16.4),
        (29.2,-13.2),(53.8,-11.7),(56.8,-14.5),(59.5,-11.4),(62.2,-11.22),(75.7,-10.3)]
TIPS = (2,5,8,11,19,22)
CORNERS = (14,15,16)
HEAD = (-20.8,-12.1)

PLACE = dict(name="Valentino Pier", at=[-74.0193,40.6785], angle=0, group="park", order=20,
             anchor=[-20.8,-12.1,4], view=[14,-10,2,18.35,58,38], detail=90,
             area=RING, clear=[RING],
             pierCut=[[(-32,-23),(75.45,-23),(75.45,-1.4),(-32,-1.4)]])


def middle(x):
    """Center of the walk."""
    return -8.4+(x-76)*.0575


def inset(ring, d):
    """Move every edge of a counterclockwise ring inward by d."""
    out = []
    for i,b in enumerate(ring):
        a,c = ring[i-1],ring[(i+1)%len(ring)]
        u = hypot(b[0]-a[0],b[1]-a[1]); v = hypot(c[0]-b[0],c[1]-b[1])
        n = (-(b[1]-a[1])/u,(b[0]-a[0])/u)
        k = (-(c[1]-b[1])/v,(c[0]-b[0])/v)
        s = d/(1+n[0]*k[0]+n[1]*k[1])
        out.append((b[0]+(n[0]+k[0])*s,b[1]+(n[1]+k[1])*s))
    return out


def mix(a, b, t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def deck(m):
    inner = inset(RING,.38)
    # No curb across the entrance.
    inner[-1],inner[0] = (SHORE,inner[-1][1]),(SHORE,inner[0][1])
    m.sides(RING,Z-.85,RING,Z+.14,EDGE)
    m.cap(RING[::-1],Z-.85,UNDER)
    m.cap(RING+inner[::-1],Z+.14,EDGE)
    for p,q in zip(inner,inner[1:]):
        m.quad((*q,Z),(*p,Z),(*p,Z+.14),(*q,Z+.14),EDGE)
    # Split at the bend so each part of the deck stays flat.
    m.cap(inner[1:-1],Z,CONCRETE)
    m.cap([inner[-2],inner[-1],inner[0],inner[1]],Z,CONCRETE)
    # Cover the park parcel that the map draws beneath the pier.
    skirt = inset(RING,-.95)
    first = len(m.faces)
    m.cap(skirt[1:-1],0,SHADE)
    m.cap([skirt[-2],(75.2,skirt[-1][1]),(75.2,skirt[0][1]),skirt[1]],0,SHADE)
    m.faces[first:] = [(*((x,y,.17+(x+31)*.0061) for x,y,_ in face[:3]),face[3]) for face in m.faces[first:]]
    # Short apron from the ramp to the park paving.
    low = Z-DROP
    a,b,c,d = (SHORE,-10.3),(77.8,-10.1),(77.8,-6.2),(SHORE,-6.4)
    m.quad((*a,low),(*b,low+.06),(*c,low+.06),(*d,low),CONCRETE)
    for p,q in ((a,b),(c,d)):
        m.quad((*p,.4),(*q,.4),(*q,low+.06*(q[0]>76)),(*p,low+.06*(p[0]>76)),EDGE)
    # Bents of square concrete piles, ending below the river surface.
    n = 13 if m.detail else 7
    for i in range(n):
        x = -7+78*i/(n-1)
        y = middle(x)
        m.box(x,y,Z-1.3,.75,4.3,.46,UNDER,.0575,bottom=m.detail)
        for s in (-1.5,1.5):
            m.box(x,y+s,-1.2,.5,.5,Z-.05,WET,.0575,top=False,bottom=False)
    for u in (-4,0,4):
        for v in (-4,0,4):
            if m.detail or u and v:
                a = .84
                m.box(HEAD[0]+u*cos(a)-v*sin(a),HEAD[1]+u*sin(a)+v*cos(a),-1.2,.55,.55,
                      Z+.36,WET,a,top=False,bottom=False)


def paving(m):
    """Plain curving bands and a round, laid as thin color changes in the deck."""
    m.cap(circle(-23.2,-12.4,2.1,24 if m.detail else 12),Z+.035,DARK)
    n = 9 if m.detail else 5
    for x0,length,tint,flip in ((-18,10,PALE,1),(-9,10,DARK,-1),(6,10,PALE,1),(15,9,DARK,-1),
                                (31,10,PALE,1),(40,9,DARK,-1),(55,7,PALE,1),(65,9,DARK,-1)):
        a,b = [],[]
        for i in range(n+1):
            t = i/n
            x = x0+length*t
            y = middle(x)+flip*.85*cos(pi*t)*-1
            w = .62*sin(pi*t)+.05
            a.append((x,y-w,Z+.035)); b.append((x,y+w,Z+.035))
        for i in range(n):
            m.quad(a[i],a[i+1],b[i+1],b[i],tint)


def railing(m):
    line = inset(RING,.19)
    base = Z+.14
    for i,(a,b) in enumerate(edges(line)):
        if i==len(line)-1:       # open at the shore
            continue
        length = hypot(b[0]-a[0],b[1]-a[1])
        turn = atan2(b[1]-a[1],b[0]-a[0])
        broad = i in TIPS or i+1 in TIPS or i in CORNERS or i+1 in CORNERS
        x,y = mix(a,b,.5)
        if broad:                # wide leaning ledge around the lookouts
            m.box(x,y,base+.98,length+.1,.4,.13,BLACK,turn,bottom=m.detail)
        else:
            m.beam((*a,base+1.04),(*b,base+1.04),.055 if m.detail else .08,STEEL,5 if m.detail else 3)
        n = max(1,round(length/2))
        for j in range(0 if i==0 else 1,n+1,1 if m.detail else 3):
            p = mix(a,b,j/n)
            m.box(*p,base,.08,.16,1,STEEL,turn,top=False,bottom=False)
        if m.detail:
            for h in (.14,.34,.54,.74,.9):
                m.wire((*a,base+h),(*b,base+h),.011,MESH)
            if not broad:        # a dipping steel strip in each bay
                for j in range(n):
                    for k in range(4):
                        p,q = ((j+(k+e)/4)/n for e in (0,1))
                        u,v = (base+.34-.22*sin(pi*(k+e)/4) for e in (0,1))
                        c,d = mix(a,b,p),mix(a,b,q)
                        m.quad((*c,base+.04),(*d,base+.04),(*d,v),(*c,u),STEEL)
                        m.quad((*c,u),(*d,v),(*d,base+.04),(*c,base+.04),STEEL)


def lamp(m, x, y):
    """Round pole, dark collar and a tapered globe under a small cap."""
    n = 8 if m.detail else 5
    m.column(x,y,Z,.2,.14,EDGE,n)
    m.column(x,y,Z+.14,.09,3.7,STEEL,n,.07,cap=False)
    m.lathe(x,y,[(.1,Z+3.8),(.15,Z+4.1)],BLACK,n)
    m.lathe(x,y,[(.15,Z+4.1),(.27,Z+4.62)],lit("ffe6b8"),n)
    m.lathe(x,y,[(.3,Z+4.62),(.2,Z+4.78),(0,Z+4.86)],BLACK,n)
    m.light(x,y,Z+4.3,11,"ffc987",True)


def bench(m, x, y, turn, w=1.9):
    """Dark slatted bench; the back is on its local +y side."""
    def at(u, v):
        return x+u*cos(turn)-v*sin(turn), y+u*sin(turn)+v*cos(turn)
    if not m.detail:
        m.box(x,y,Z+.38,w,.5,.08,SLAT,turn,bottom=False)
        return
    for u in (-.4*w,.4*w):
        m.box(*at(u,0),Z,.07,.45,.4,BLACK,turn,top=False,bottom=False)
    for v in (-.18,0,.18):
        m.box(*at(0,v),Z+.4,w,.14,.05,SLAT,turn)
    for h in (.58,.76):
        m.box(*at(0,.28),Z+h,w,.05,.13,SLAT,turn)


def piles(m, x, y, dx, dy):
    """Two tied timber mooring piles just outside the deck."""
    n = 8 if m.detail else 5
    for s,h in ((-.24,2.15),(.24,1.95)):
        px,py = x+dx*.55-dy*s,y+dy*.55+dx*s
        m.column(px,py,-1.2,.24,2.1,WET,n,cap=False)
        m.column(px,py,.9,.24,Z+h-.9,TIMBER,n,cap="7b6d5b")


def ramp(p):
    """Lower anything standing on the shore end of the deck."""
    x,y,z = p
    return x,y,z-DROP*max(0,min(1,(x-BEND)/(SHORE-BEND)))*(z>1.05)


def build(m):
    deck(m)
    paving(m)
    railing(m)
    for i in TIPS+CORNERS:
        a,b,c = RING[i-1],RING[i],RING[i+1]
        dx,dy = b[0]-(a[0]+c[0])/2,b[1]-(a[1]+c[1])/2
        r = hypot(dx,dy)
        dx,dy = dx/r,dy/r
        if i!=15:
            piles(m,*b,dx,dy)
        if i in TIPS:
            # One bench against the west side of each lookout.
            west,tip = (c,b) if dy>0 else (a,b)
            turn = atan2(tip[1]-west[1],tip[0]-west[0])
            side = 1 if dy>0 else -1
            p = mix(west,tip,.5)
            bench(m,p[0]+side*sin(turn)*.8,p[1]-side*cos(turn)*.8,turn+(0 if side>0 else pi))
    for x,y in ((62.6,-7.4),(44.6,-8.5),(26.6,-9.6),(8.6,-10.9),(-14.2,-14.4),(-21.2,-19.2),(-21.3,-4.2)):
        lamp(m,x,y)
    # Harbor-facing benches on the head.
    for t in (.3,.7):
        for a,b in ((RING[14],RING[15]),(RING[15],RING[16])):
            turn = atan2(b[1]-a[1],b[0]-a[0])
            x,y = mix(a,b,t)
            bench(m,x-sin(turn)*1.5,y+cos(turn)*1.5,turn)
    for x,y in ((52.5,-11),(20.5,-13.1),(-16.6,-16.6)):
        m.column(x,y,Z,.27,.85,BLACK,10 if m.detail else 5)
    m.faces[:] = [(ramp(a),ramp(b),ramp(c),tint) for a,b,c,tint in m.faces]
    m.wires[:] = [(ramp(a),ramp(b),size,tint) for a,b,size,tint in m.wires]
