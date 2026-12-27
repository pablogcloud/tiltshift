"""South Williamsburg Ferry Landing, beside Schaefer Landing. A double berth
barge under a ribbed white canopy, held by steel piles and reached by one
truss gangway.

Local x runs from the river toward Brooklyn along the gangway, y runs up the
East River along the barge. Heights are above the map's river surface.
"""
from math import cos, hypot, pi, sin
from art import alabaster, clear_glass, lit, metal, pavers

DECK = .85             # barge deck
HEAD = .85              # fixed platform at the bulkhead
SHORE = .14             # map ground just inland of the platform
EAVE = DECK+3.35
CROWN = DECK+4.95
PILETOP = DECK+5.9

HULL = "b9bfbf"
RUBBER = "3a4043"
SLAB = pavers("b5b1a8")
RAMP = "cfcfc6"
STEEL = metal("a9b2b2")
WHITE = metal("e9ecea")
PILE = "2f3436"
FABRIC = "f4f3ec"
RIB = "dcdcd4"
LINER = alabaster("e8dfc4")
FENDER = "2c3133"
WOOD = "4b4743"
YELLOW = "d9b64a"
SCREEN = "34424b"
CABINET = "2c3a55"

BARGE = [(-5.3,-13.75),(5.3,-13.75),(5.3,13.75),(-5.3,13.75)]
# Fixed landing between the gangway and the bulkhead, from the survey outline.
PLATFORM = [(28.45,-1.8),(30.57,-2.29),(34.33,.55),(34.81,.9),(33.27,2.87),(32.02,4.43),
            (31.53,4.08),(28.48,1.63)]
PILES = [(6.45,7.3),(6.45,-8.3),(-.9,-14.95),(-6.45,11.2)]
GATES = (8.4,-8.1)       # two berths on the river side

# Canopy: seven fabric bays, slightly toward the north end of the deck.
CX, CY, CW, CL, BAYS = 0, .9, 8.7, 23.8, 7

PLACE = dict(name="South Williamsburg Ferry Landing", at=[-73.97020998,40.70872747], angle=-35.83,
             group="attraction", order=60, anchor=[0,1,6.6], view=[11,0,2,19.75,57,24], detail=70,
             area=[(-7.5,-15.6),(7.2,-15.6),(7.2,-1.9),(28.4,-1.9),(30.6,-2.4),(34.9,.9),(32,4.5),
                   (28.4,1.8),(7.2,1.8),(7.2,14.6),(-7.5,14.6)],
             pierCut=[[(-5.7,-14.2),(5.7,-14.2),(5.7,14.2),(-5.7,14.2)],
                      [(5.7,-2.6),(28.2,-2.6),(28.2,2.1),(5.7,2.1)],
                      [(28.2,-2.6),(31.2,-2.6),(35.1,.9),(32,4.8),(28.2,2.1)]])


def railing(m, a, b, z, za=None, step=1.6):
    """Galvanized guard rail with slender pickets, simplified at a distance."""
    zb = z if za is None else za
    r = .035 if m.detail else .06
    m.beam((*a,z+1.07),(*b,zb+1.07),r,STEEL,4 if m.detail else 3)
    if not m.detail:
        return
    m.wire((*a,z+.14),(*b,zb+.14),.022,STEEL)
    length = hypot(b[0]-a[0],b[1]-a[1])
    n = max(1,round(length/step))
    for i in range(n+1):
        t = i/n
        x,y,h = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, z+(zb-z)*t
        m.beam((x,y,h),(x,y,h+1.07),.034,STEEL,3)
    k = max(1,round(length/.4))
    for i in range(k):
        t = (i+.5)/k
        x,y,h = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, z+(zb-z)*t
        m.wire((x,y,h+.14),(x,y,h+1.05),.01,STEEL)


def shell(u, v):
    """Fabric surface. u crosses the barge (-1..1), v runs along it (0..BAYS)."""
    end = min(v,BAYS-v)
    roll = (1-(1-min(1,end/.55))**2)**.5          # both ends curl down
    arch = max(0,1-abs(u)**2.6)**.62              # steep shoulders, flat crown
    sag = .3*abs(sin(pi*v))*(1-.45*abs(u))        # fabric dips between ribs
    lift = arch*(1-sag*.8)
    x = CX+u*CW/2*(1-.05*(1-roll))
    y = CY-CL/2+CL*v/BAYS
    return x,y,EAVE+(CROWN-EAVE)*lift*roll


def canopy(m):
    us = (-1,-.93,-.76,-.42,0,.42,.76,.93,1) if m.detail else (-1,-.9,-.5,0,.5,.9,1)
    if m.detail:
        vs = [0,.1,.28]+[i/4 for i in range(2,BAYS*4-1)]+[BAYS-.28,BAYS-.1,BAYS]
    else:
        vs = [0,.12]+[i/2 for i in range(1,BAYS*2)]+[BAYS-.12,BAYS]
    for v0,v1 in zip(vs,vs[1:]):
        for u0,u1 in zip(us,us[1:]):
            a,b,c,d = shell(u0,v0),shell(u1,v0),shell(u1,v1),shell(u0,v1)
            m.quad(a,b,c,d,FABRIC)
    # The fabric is lit from below at night, so only its underside glows.
    x0,x1,y0,y1 = CX-CW/2,CX+CW/2,CY-CL/2,CY+CL/2
    if m.detail:
        # Same sagging surface seen from the deck, a hand's width lower.
        low = [i/2 for i in range(1,BAYS*2)]
        for v0,v1 in zip(low,low[1:]):
            for u0,u1 in zip(us[1:-1],us[2:-1]):
                p = [shell(u,v) for u,v in ((u0,v0),(u0,v1),(u1,v1),(u1,v0))]
                m.quad(*[(x,y,z-.2) for x,y,z in p],LINER)
    else:
        m.quad((x0,y0,EAVE),(x0,y1,EAVE),(x1,y1,EAVE),(x1,y0,EAVE),LINER)
    # Raised ribs between bays, and a tube round the eaves.
    for i in range(1,BAYS):
        path = [shell(u,i) for u in us]
        for p,q in zip(path,path[1:]):
            m.beam((*p[:2],p[2]+.01),(*q[:2],q[2]+.01),.07 if m.detail else .09,RIB,4 if m.detail else 3)
    ring = [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    m.edge(ring,EAVE-.05,.1,STEEL,5 if m.detail else 4)


def frame(m):
    """Columns with branching struts that carry the canopy."""
    bay = CL/BAYS
    for x,side in ((-3.55,-1),(3.55,1)):
        for i in range(BAYS):
            y = CY-CL/2+bay*(i+.5)
            if side>0 and abs(y)<1.6:
                continue           # opening for the gangway
            m.column(x,y,DECK,.12,2.35,STEEL,8 if m.detail else 4,cap=False)
            for s in (-1,1):
                m.beam((x,y,DECK+2.3),(CX+side*CW/2,y+s*bay/2,EAVE-.05),.065,STEEL,5 if m.detail else 3)
                if m.detail and 0<i+(s>0)<BAYS:
                    m.beam((x,y,DECK+2.3),(side*1.7,y+s*bay/2,CROWN-.45),.06,STEEL,4)
            if m.detail:
                m.box(x-side*.14,y,DECK+2.12,.12,.5,.06,lit("ffe3ad"))
    for y in (-8.3,.9,10):
        m.light(0,y,DECK+1.2,5,"ffd98f")


def barge(m):
    # Fender strip, hull and deck are separate bands so no two faces coincide.
    m.prism(BARGE,-.7,DECK-.28,HULL,cap=False)
    lip = [(-5.42,-13.87),(5.42,-13.87),(5.42,13.87),(-5.42,13.87)]
    m.prism(lip,DECK-.28,DECK,RUBBER,cap=SLAB,bottom=True)
    # Vertical timber fenders flank each berth.
    for g in GATES:
        for s in (-1,1):
            c = g+s*2.75
            for k in range(4 if m.detail else 1):
                m.box(-5.66,c+(k-1.5)*.46 if m.detail else c,-.5,.36,.24 if m.detail else 1.6,DECK+.65,
                      FENDER,bottom=False)
    # Short aprons on the shore side beside each pile.
    for y in (7.3,-8.3):
        for s in (-1,1):
            m.box(6.45,y+s*.82,DECK-.45,2.1,.34,.4,WHITE)
        m.box(7.35,y,DECK-.45,.34,1.3,.4,WHITE)
    for s in (-1,1):
        m.box(-.9+s*.82,-14.8,DECK-.45,.34,1.9,.4,WHITE)
        m.box(-6.3,11.2+s*.82,DECK-.45,1.8,.34,.4,WHITE)
    m.box(-.9,-15.85,DECK-.45,1.3,.34,.4,WHITE)
    m.box(-7.35,11.2,DECK-.45,.34,1.3,.4,WHITE)


def berth(m, y):
    """Bow loading position: boarding ramp in a pale gate frame."""
    for s in (-1,1):
        m.box(-5.95,y+s*1.35,DECK-.5,.3,.3,3.35,WHITE)
        m.beam((-5.95,y+s*1.35,DECK+2.4),(-3.9,y+s*1.35,DECK+.1),.09,WHITE,4)
    m.box(-5.95,y,DECK+2.85,.32,3,.32,WHITE)
    v = [(-7.7,y-1),(-4.4,y-1),(-4.4,y+1),(-7.7,y+1)]
    z = (DECK-.12,DECK+.42,DECK+.42,DECK-.12)
    m.quad(*[(*p,h) for p,h in zip(v,z)],RAMP)
    m.quad(*[(*p,h-.16) for p,h in list(zip(v,z))[::-1]],HULL)
    for i in range(4):
        j = (i+1)%4
        m.quad((*v[i],z[i]-.16),(*v[j],z[j]-.16),(*v[j],z[j]),(*v[i],z[i]),WHITE)
    m.quad((-4.4,y-1,DECK+.42),(-2.7,y-1,DECK+.03),(-2.7,y+1,DECK+.03),(-4.4,y+1,DECK+.42),RAMP)
    for s in (-1,1):
        side = [(-4.4,y+s,DECK+.42),(-4.4,y+s,DECK),(-2.7,y+s,DECK+.03)]
        m.tri(*(side if s<0 else side[::-1]),WHITE)
        if m.detail:
            m.beam((-7.6,y+s,DECK+.9),(-4.4,y+s,DECK+1.42),.035,STEEL,4)
            for t in (0,.5,1):
                x,h = -7.6+3.2*t,DECK-.1+.52*t
                m.beam((x,y+s,h),(x,y+s,h+1),.03,STEEL,3)


def guards(m):
    # River side opens at the two berths, the shore side at the gangway.
    e = 5.12
    for a,b in ((-13.55,GATES[1]-1.6),(GATES[1]+1.6,GATES[0]-1.6),(GATES[0]+1.6,13.55)):
        railing(m,(-e,a),(-e,b),DECK)
    railing(m,(-e,-13.55),(e,-13.55),DECK)
    railing(m,(e,-13.55),(e,-1.95),DECK)
    railing(m,(e,1.85),(e,13.55),DECK)
    railing(m,(e,13.55),(-e,13.55),DECK)
    # Glass windbreak behind the benches, in the middle of the river side.
    lo,hi = GATES[1]+2.9,GATES[0]-2.9
    m.box(-4.05,(lo+hi)/2,DECK+.12,.06,hi-lo,1.95,clear_glass("bcd6da"))
    m.box(-4.05,(lo+hi)/2,DECK+2.08,.12,hi-lo+.1,.12,STEEL)
    if m.detail:
        for i in range(5):
            m.box(-4.05,lo+(hi-lo)*i/4,DECK,.1,.08,2.08,STEEL,bottom=False)


def bench(m, x, y, side):
    if not m.detail:
        m.box(x,y,DECK+.3,.5,1.8,.14,WOOD)
        return
    for s in (-1,1):
        m.box(x,y+s*.82,DECK,.5,.07,.42,STEEL,bottom=False)
    m.box(x,y,DECK+.42,.48,1.8,.06,WOOD)
    m.box(x+side*.25,y,DECK+.55,.06,1.8,.36,WOOD)


def furnish(m):
    for y in (-3.6,2.2,4.3):
        bench(m,-3.45,y,-1)
    for y in (-5.6,-10.8,4.2,10.6):
        bench(m,3.05,y,1)
    # Ticket machine and a blank departure screen facing the gangway.
    m.box(-3.3,-.35,DECK,.55,.75,1.65,CABINET,bottom=False)
    if m.detail:
        m.box(-3.01,-.35,DECK+.95,.04,.5,.45,YELLOW)
    for s in (-1,1):
        m.beam((-3.6,-.35+s*.55,DECK),(-3.6,-.35+s*.55,DECK+2.1),.04,STEEL,4)
    m.box(-3.5,-.35,DECK+2.02,.2,1.55,.95,"c9cdc9")
    m.box(-3.385,-.35,DECK+2.1,.03,1.35,.78,SCREEN)
    if m.detail:
        # Electrical cabinets and life rings by the gangway.
        m.box(4.35,3.3,DECK,.6,1.1,1.9,"8b9293",bottom=False)
        m.box(4.35,-3.2,DECK,.5,.7,1.25,"8b9293",bottom=False)
        for y in (-2.35,2.3):
            m.box(4.95,y,DECK+.55,.1,.6,.6,"c9553c")
            m.box(5.01,y,DECK+.72,.03,.26,.26,"e8e2d5")


def mooring(m):
    for x,y in PILES:
        m.column(x,y,-1.6,.5,PILETOP+1.6,PILE,14 if m.detail else 7,cap="4a4f50")


def gangway(m):
    """Aluminum truss span, hinged at the shore and resting on the barge."""
    x0,x1 = 4.3,28.6
    z0,z1 = DECK+.14,HEAD+.04
    def z(x):
        return z0+(z1-z0)*(x-x0)/(x1-x0)
    w = 1.45
    m.quad((x0,-w,z0),(x1,-w,z1),(x1,w,z1),(x0,w,z0),RAMP)
    m.quad((x0,w,z0-.1),(x1,w,z1-.1),(x1,-w,z1-.1),(x0,-w,z0-.1),HULL)
    m.quad((3.4,-w,DECK+.02),(x0,-w,z0),(x0,w,z0),(3.4,w,DECK+.02),RAMP)
    n = 12
    for s in (-1,1):
        y = s*(w+.12)
        for h,r in ((-.06,.12),(1.18,.12)):
            m.beam((x0,y,z0+h),(x1,y,z1+h),r,WHITE,4)
        for i in range(n+1 if m.detail else 0):
            x = x0+(x1-x0)*i/n
            m.box(x,y,z(x),.13,.09,1.14,WHITE,top=False,bottom=False)
            if i<n:
                q = x+(x1-x0)/n
                a,b = ((x,.04),(q,1.12)) if i%2 else ((x,1.12),(q,.04))
                m.beam((a[0],y,z(a[0])+a[1]),(b[0],y,z(b[0])+b[1]),.05,WHITE,4)
        if not m.detail:
            for i in range(6):
                x,q = x0+(x1-x0)*i/6,x0+(x1-x0)*(i+1)/6
                a,b = (.04,1.12) if i%2 else (1.12,.04)
                m.beam((x,y,z(x)+a),(q,y,z(q)+b),.06,WHITE,3)
        else:
            m.beam((x0,s*(w-.08),z0+.86),(x1,s*(w-.08),z1+.86),.03,STEEL,4)
    for i in range(4):
        x = x0+4+(x1-x0-4)*i/4
        if m.detail:
            m.box(x,-w+.02,z(x)+.5,.22,.05,.1,lit("ffd595"))
        m.light(x,-w+.3,z(x)+.5,2,"ffc987")


def landing(m):
    """Fixed platform on two piles, with an open mesh security gate."""
    m.prism(PLATFORM,HEAD-.4,HEAD,"8f8f88",cap=pavers("c9c1a6"),bottom=True)
    for x,y in ((30,-1.3),(30.4,1.9)):
        m.column(x,y,-1.6,.28,HEAD+1.25,PILE,8 if m.detail else 4,cap=False)
    # Short paved ramp eases the platform down onto the map's flatter shore.
    e = PLATFORM[2:6]
    foot = [(x+2.75,y+2.17) for x,y in e]
    for i in range(3):
        m.quad((*e[i],HEAD),(*foot[i],SHORE),(*foot[i+1],SHORE),(*e[i+1],HEAD),pavers("c9c1a6"))
    for (x,y),(u,v),flip in ((e[0],foot[0],0),(e[-1],foot[-1],1)):
        t = ((x,y,SHORE-.3),(u,v,SHORE-.3),(u,v,SHORE),(x,y,HEAD))
        m.quad(*(t[::-1] if flip else t),"8f8f88")
    railing(m,(28.75,-1.72),(30.5,-2.12),HEAD)
    railing(m,(30.5,-2.12),(34,.5),HEAD)
    railing(m,(28.7,1.6),(31.5,3.9),HEAD)
    # Gate posts at the bulkhead line. The sign panels are blank.
    a,b = (34.1,.95),(31.85,3.85)
    for x,y in (a,b):
        m.box(x,y,HEAD,.2,.2,2.75,STEEL,.66)
    m.beam((*a,HEAD+2.65),(*b,HEAD+2.65),.07,STEEL,4)
    if m.detail:
        # Two leaves stand open against the platform rails.
        for p,q in ((a,(33,.05)),(b,(30.75,3.1))):
            for h in (.12,1.2,2.4):
                m.beam((*p,HEAD+h),(*q,HEAD+h),.035,STEEL,4)
            m.beam((*q,HEAD+.1),(*q,HEAD+2.4),.045,STEEL,4)
            for k in range(1,6):
                t = k/6
                x,y = p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t
                m.wire((x,y,HEAD+.12),(x,y,HEAD+2.4),.012,STEEL)


def build(m):
    barge(m)
    guards(m)
    frame(m)
    canopy(m)
    for y in GATES:
        berth(m,y)
    furnish(m)
    mooring(m)
    gangway(m)
    landing(m)
