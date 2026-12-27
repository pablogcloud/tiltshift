"""East 90th Street ferry landing. A timber-toned city pier, an aluminum gangway
and a covered floating barge held by steel piles.

Local x runs along the pier away from Manhattan, y out into the river. The
origin is the middle of the barge. The map's river follows a gentle slope here,
so the decks sit lower than their surveyed heights to meet the esplanade.
"""
from math import atan2, cos, hypot, pi, sin
from art import clear_glass, glass, lit, metal, pavers

PIER = 1.45             # fixed pier deck
BARGE = 1.1             # floating deck
EAVE, CREST = BARGE+2.9, BARGE+4.75

BOARDS = ("a88f82", "9f867a", "b09789")
CURB = "d6d0c6"
FASCIA = "8b8780"
PILE = "4a4d4d"
BLACK = "2c3134"
CAP = "5a6063"
HULL = "a3a59b"
DECK = pavers("8f9391")
ALU = metal("d3d8d9")
STEEL = metal("8d9698")
TREAD = "cfc8ba"
TACTILE = "e0b244"
FABRIC = "f6f5f0"
LINING = "e6e0d2"
BENCH = "54483f"
PANEL = "3a4a55"        # blank sign panels

# City pier survey outline, turned to the axis of the barge.
ROOT = [(-18.19,-18.62),(-16.53,-21.1),(-14.95,-23.41),(-14.11,-24.64),(-11.36,-26.63),(-9.24,-28.12)]
SOUTH = [(3.15,-27.86),(3.19,-30.67),(16.11,-30.63)]
TIP = (16.03,-18.25)
GANG = (-1.07,2.23)     # gangway edges
WIDE, DEEP = 13.24, 5.42

DECKS = [[(-18.19,-18.66),(-14.95,-23.41),(-9.24,-28.17),(3.17,-27.86),(3.2,-18.38)],
         [(3.17,-30.69),(16.13,-30.65),(16.05,-18.23),(3.17,-18.39)],
         [(-1.09,-18.5),(2.25,-18.45),(2.25,-5.4),(-1.09,-5.4)],
         [(-13.26,-5.44),(13.26,-5.44),(13.26,5.44),(-13.26,5.44)]]

PLACE = dict(name="East 90th Street Ferry Landing", at=[-73.94216856,40.77747454], angle=-30.25,
             group="attraction", order=80, anchor=[0,0,7], view=[0,-9,2,19.25,55,212], detail=90,
             area=[(-18.2,-18.7),(-9.2,-28.2),(3.2,-27.9),(3.2,-30.7),(16.1,-30.7),(16,-18.2),(2.3,-18.4),
                   (2.3,-5.4),(13.3,-5.4),(13.3,5.4),(-13.3,5.4),(-13.3,-5.4),(-1.1,-5.4),(-1.1,-18.4)],
             clear=DECKS, pierCut=DECKS)


def mix(a, b, t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def level(x):
    """The first few metres of the pier ease up from the esplanade."""
    return .85+(PIER-.85)*max(0,min(1,(x+18.2)/6.2))


def rail(m, path, tint=STEEL, step=2, height=1.1):
    for a,b in zip(path,path[1:]):
        length = hypot(b[0]-a[0],b[1]-a[1])
        turn = atan2(b[1]-a[1],b[0]-a[0])
        up = lambda p,h: (p[0],p[1],p[2]+h)
        m.beam(up(a,height),up(b,height),.05 if m.detail else .08,tint,4 if m.detail else 3)
        if m.detail:
            for h in (.3,.57,.84):
                m.wire(up(a,h),up(b,h),.016,"9aa2a3")
        n = max(1,round(length/(step if m.detail else step*3)))
        for i in range(n+1):
            x,y,z = mix(a,b,i/n)
            m.box(x,y,z,.08,.08,height,tint,turn,top=False,bottom=False)


def pile(m, x, y, top=7.9, r=.42):
    m.column(x,y,-1.6,r,top+1.6,BLACK,10 if m.detail else 6,cap=CAP)


def lamp(m, x, y):
    z = level(x)
    m.column(x,y,z,.09,4.6,STEEL,6 if m.detail else 3,.06,cap=False)
    m.column(x,y,z+4.5,.3,.2,lit("ffe6bd"),8 if m.detail else 5,cap=STEEL)
    m.light(x,y,z+4.4,11,"ffc987",True)


def bench(m, x, y, turn=0, z=PIER, w=2.6):
    c,s = cos(turn),sin(turn)
    m.box(x,y,z+.4,w,.5,.09,BENCH,turn,bottom=False)
    if m.detail:
        m.box(x-.24*s,y+.24*c,z+.5,w,.07,.4,BENCH,turn,bottom=False)
        for u in (-.4*w,.4*w):
            m.box(x+u*c,y+u*s,z,.09,.42,.4,STEEL,turn,top=False,bottom=False)


def pier(m):
    # Planks run the length of the pier. The west edge follows the bulkhead.
    west = ROOT
    def inland(y):
        for (x0,y0),(x1,y1) in zip(west,west[1:]):
            if y1 <= y <= y0:
                return x0+(x1-x0)*(y0-y)/(y0-y1)
        return west[0][0] if y > west[0][1] else west[-1][0]
    rows = 16 if m.detail else 1
    knots = [p[1] for p in west]
    ys = sorted({-18.62+(-28.12+18.62)*i/rows for i in range(rows+1)} | (set() if m.detail else set(knots)))
    for i,(y0,y1) in enumerate(zip(ys,ys[1:])):
        tint = BOARDS[i%3] if m.detail else BOARDS[0]
        a,b = inland(y0),inland(y1)
        if a < -12:
            m.quad((a,y0,level(a)),(-12,y0,PIER),(-12,y1,PIER),(b,y1,level(b)),tint)
        elif b < -12:
            m.tri((a,y0,PIER),(-12,y1,PIER),(b,y1,level(b)),tint)
        s,t = max(-12,a),max(-12,b)
        m.quad((s,y0,level(s)),(16.09,y0,PIER),(16.05,y1,PIER),(t,y1,level(t)),tint)
    m.quad((3.18,-30.66,PIER),(16.11,-30.63,PIER),(16.09,-28.12,PIER),(3.16,-28.12,PIER),BOARDS[1])
    m.quad((-18.19,-18.62,.85),(-12,-18.62,PIER),(-12,-18.54,PIER),(-18.15,-18.6,.85),BOARDS[0])
    m.quad((-12,-18.62,PIER),(16.05,-18.62,PIER),(16.03,-18.25,PIER),(-12,-18.54,PIER),BOARDS[0])
    # Edge beams with a pale curb.
    south = [(-9.24,-28.12),*SOUTH,TIP]
    path = [*south,(GANG[1],-18.39)]
    north = [(GANG[0],-18.45),(-12,-18.55),(-18.15,-18.62)]
    for line in (path,north):
        for a,b in zip(line,line[1:]):
            p,q = level(a[0]),level(b[0])
            m.quad((*a,p-.75),(*b,q-.75),(*b,q),(*a,p),FASCIA)
            length = hypot(b[0]-a[0],b[1]-a[1])
            nx,ny = -(b[1]-a[1])/length*.28,(b[0]-a[0])/length*.28
            m.quad((*a,p+.05),(*b,q+.05),(b[0]+nx,b[1]+ny,q+.05),(a[0]+nx,a[1]+ny,p+.05),CURB)
        rail(m,[(*p,level(p[0])) for p in line])
    m.quad((*north[0],PIER-.75),(GANG[0],-18.45,PIER),(GANG[1],-18.39,PIER),(GANG[1],-18.39,PIER-.75),FASCIA)
    m.cap([(3.2,-30.6),(16,-30.6),(16,-18.3),(-12,-18.6),(-12,-26),(-9.2,-28),(3.2,-27.8)][::-1],PIER-.75,FASCIA)
    for x in ((-10,-4.5,1,6.5,11,15.2) if m.detail else (-10,1,15.2)):
        for y in ((-19.2,-23.4,-27.2) if m.detail else (-19.2,-27.2)):
            m.column(x,y,-1,.25,PIER+.3,PILE,6 if m.detail else 4,cap=False)
    for x in (4.4,9.8,15.2):
        m.column(x,-30,-1,.25,PIER+.3,PILE,6 if m.detail else 4,cap=False)
    for x in (-13.6,-9.4,5.6,9.3,12.8):
        bench(m,x,-19.35,z=level(x))
    for x in (-10.5,3.8,11.3):
        lamp(m,x,-22.6)


def gangway(m):
    # Hinged at the pier, resting on the barge just under the canopy.
    a,b = -18.4,-4.3
    lo,hi = BARGE+.12,PIER+.06
    x0,x1 = GANG[0]+.12,GANG[1]-.12
    z = lambda y: hi+(lo-hi)*(y-a)/(b-a)
    m.quad((x0,a,hi),(x1,a,hi),(x1,b,lo),(x0,b,lo),TREAD)
    m.quad((x0,b,lo-.3),(x1,b,lo-.3),(x1,a,hi-.3),(x0,a,hi-.3),STEEL)
    m.quad((x0,a-1.3,PIER+.045),(x1,a-1.3,PIER+.045),(x1,a,hi),(x0,a,hi),TACTILE)
    n = 10 if m.detail else 5
    for x in (x0,x1):
        for h in (-.12,1.25):
            m.beam((x,a,hi+h),(x,b,lo+h),.085,ALU,4)
        for i in range(n):
            y0,y1 = a+(b-a)*i/n,a+(b-a)*(i+1)/n
            p,q = (y0,y1) if i < n/2 else (y1,y0)
            m.beam((x,p,z(p)+1.2),(x,q,z(q)-.1),.05,ALU,3)
            if m.detail:
                m.beam((x,y1,z(y1)-.1),(x,y1,z(y1)+1.2),.05,ALU,3)
                m.wire((x,y0,z(y0)+.75),(x,y1,z(y1)+.75),.02,"c9cfd0")
    # Portal at the head of the ramp with blank panels.
    for x in (GANG[0]-.25,GANG[1]+.25):
        m.box(x,-19,PIER,.4,.22,2.7,PANEL)
    m.box((GANG[0]+GANG[1])/2,-19,PIER+2.7,3.9,.16,.16,STEEL)


def hull(m):
    ring = [(-WIDE,-DEEP),(WIDE,-DEEP),(WIDE,DEEP),(-WIDE,DEEP)]
    m.prism(ring,-1.2,BARGE,HULL,DECK)
    if m.detail:
        for w in m.walls(ring):
            n = round(w.length/3.3)
            for i in range(1,n):
                w.panel(w.length*i/n,-.6,.14,BARGE+.45,"8b8e86",.03)
            w.panel(w.length/2,BARGE-.2,w.length,.16,"7d817b",.05)
    E,D = WIDE-.15,DEEP-.15
    at = lambda *p: [(x,y,BARGE) for x,y in p]
    rail(m,at((GANG[0]-.1,-D),(-E,-D),(-E,D),(-11.1,D)))
    rail(m,at((-6.5,D),(6.7,D)))
    rail(m,at((11.3,D),(E,D),(E,-D),(GANG[1]+.1,-D)))
    # Piles slide through steel collars on three sides of the barge.
    for x,y,u,v in ((-WIDE,3.6,-1,0),(-WIDE,-3.4,-1,0),(WIDE,1.8,1,0),(WIDE,-4.2,1,0),
                    (-8.3,-DEEP,0,-1),(7.9,-DEEP,0,-1)):
        px,py = x+u*.95,y+v*.95
        for s in (-1,1):
            m.box(x+u*.75+v*s*.62,y+v*.75+u*s*.62,BARGE-.42,1.5 if u else .28,.28 if u else 1.5,.5,HULL)
        m.box(x+u*1.55,y+v*1.55,BARGE-.42,.28 if u else 1.5,1.5 if u else .28,.5,HULL)
        pile(m,px,py)
    # Two bow berths on the river side, each a hinged ramp between black fenders.
    for x in (-8.8,9):
        for s in (-1,1):
            n = 4 if m.detail else 1
            for i in range(n):
                m.box(x+s*(1.55+(.42*i if m.detail else .63)),DEEP+.16,-.7,.3 if m.detail else 1.56,.32,BARGE+2.5,BLACK)
            m.box(x+s*2.2,DEEP-.55,BARGE,1.6,.16,1.2,HULL,bottom=False)
        y0,y1,rise = 1.2,DEEP+.55,.75
        p,q = BARGE+.06,BARGE+rise
        m.quad((x-1,y0,p),(x+1,y0,p),(x+1,y1,q),(x-1,y1,q),TREAD)
        m.quad((x-1,y1,q-.14),(x+1,y1,q-.14),(x+1,y0,p-.05),(x-1,y0,p-.05),STEEL)
        m.quad((x+1,y1,q-.14),(x-1,y1,q-.14),(x-1,y1,q),(x+1,y1,q),TACTILE)
        for s in (-1,1):
            rail(m,[(x+s,y0,p),(x+s,y1,q)],ALU,1.2,1)


def canopy(m):
    # White fabric vault, puffed out between steel arches.
    x0,x1,half = -12.95,9.75,5.5
    bays = 8
    def skin(x, s, drop=0):
        t = (x-x0)/(x1-x0)*bays
        puff = .3*abs(sin(pi*t))*(1-s*s)**.5 if m.detail else .15*(1-s*s)
        return (x,s*half,EAVE+(CREST-.3-EAVE)*(1-abs(s)**2.1)+puff-drop)
    nx,ny = (bays*4,10) if m.detail else (2,6)
    xs = [x0+(x1-x0)*i/nx for i in range(nx+1)]
    ss = [-1+2*j/ny for j in range(ny+1)]
    for a,b in zip(xs,xs[1:]):
        for s,t in zip(ss,ss[1:]):
            m.quad(skin(a,s),skin(b,s),skin(b,t),skin(a,t),FABRIC)
    under = [x0+(x1-x0)*i/bays for i in range(bays+1)] if m.detail else [x0,x1]
    for a,b in zip(under,under[1:]):
        for s,t in zip(ss,ss[1:]):
            m.quad(skin(a,t,.12),skin(b,t,.12),skin(b,s,.12),skin(a,s,.12),LINING)
    ribs = [x0+.08+(x1-x0-.16)*i/bays for i in range(bays+1)]
    # Edge tubes close the fabric on all sides.
    for x in (x0,x1):
        for s,t in zip(ss,ss[1:]):
            m.beam(skin(x,s,.06),skin(x,t,.06),.09,STEEL,4 if m.detail else 3)
    for s in (-1,1):
        m.beam(skin(x0,s,.06),skin(x1,s,.06),.09,STEEL,4 if m.detail else 3)
    if m.detail:
        for x in ribs[1:-1]:
            for s,t in zip(ss[::2],ss[2::2]):
                m.beam(skin(x,s,.2),skin(x,t,.2),.06,STEEL,3)
    for i,x in enumerate(ribs):
        if i%2 and x != ribs[-1]:
            continue
        x = min(max(x,x0+.5),x1-.5)
        for s in (-1,1):
            y = s*3.75
            head = EAVE-.35
            m.beam((x,y,BARGE),(x,y,head),.1,STEEL,5 if m.detail else 3)
            m.beam((x,y,head),skin(x,s*.97,.12),.06,STEEL,3)
            m.beam((x,y,head),skin(x,s*.36,.2),.06,STEEL,3)
            if m.detail:
                for d in (-1,1):
                    end = x+d*1.35
                    if x0 < end < x1:
                        m.beam((x,y,head),skin(end,s*.72,.2),.05,STEEL,3)
    # Small fixtures along the spine, dim enough to leave the vault white.
    for x in (ribs[1],ribs[3],ribs[5],ribs[7]):
        z = CREST-.75
        m.box(x,0,z,1.1,.16,.09,lit("ffe9c6"),top=STEEL)
        m.light(x,0,z-.1,6.5,"ffdcaa")


def waiting(m):
    # Glazed windbreak, benches and blank machine cabinets under the canopy.
    m.box(.6,4.3,BARGE,5.2,.08,2,clear_glass("a9cfd8"),bottom=False)
    for x in (-2,.6,3.2):
        m.box(x,4.3,BARGE,.1,.14,2.15,STEEL,bottom=False)
    for x in (-1,2.2):
        bench(m,x,3.5,0,BARGE,2.4)
    for x in (-5.4,-4.3):
        m.box(x,-4.4,BARGE,.8,.6,1.75,PANEL,bottom=False)
    m.box(5.2,-4.3,BARGE,1.9,.7,1.5,HULL,bottom=False)
    if m.detail:
        for x in (-5.4,-4.3):
            m.box(x,-4.08,BARGE+1,.5,.04,.4,glass("35566a"))
        for x in (-6.4,6.6):
            rail(m,[(x,-1.6,BARGE),(x,2.8,BARGE)],ALU,1.5,1)
        # Mooring bitts at the corners of the open deck.
        for x,y in ((11.4,-4.4),(12.2,3.9),(-12.4,4.5),(-12.4,-4.5)):
            for d in (-.22,.22):
                m.column(x+d,y,BARGE,.12,.5,TACTILE,6)
    m.box(11.6,-1.4,BARGE,1.2,1.8,1.1,HULL,bottom=False)


def build(m):
    pier(m)
    gangway(m)
    hull(m)
    canopy(m)
    waiting(m)
    # Free-standing guide piles off the two berths and beside the pier.
    for x,y in ((-17,18),(0,18),(0,28),(17.5,-15)):
        pile(m,x,y,6.6,.48)
