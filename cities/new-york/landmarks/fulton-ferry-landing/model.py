"""Fulton Ferry Landing. A timber deck on a concrete edge beam and piles, at the
foot of Old Fulton Street beside the Brooklyn Bridge.

Local x runs along the south edge toward the street, y toward the bridge.
Outline, shed plan and shed height come from city surveys. Heights are above
the river. The former concert barge left in 2025, so its slip is open water.
"""
from math import atan2, cos, hypot, sin, tau
from art import ashlar, brass, glass, lit, metal, pavers, room_window, shingle, water
from details import boulder

G = 1.25                # surveyed at 1.66 m, eased down to meet the map's flatter shore
CURB = G+.14
RAIL = 1.12

# Surveyed corners. The street edge follows the round plaza at the water's end.
NE, NW, SW, SE = (30.16,11.64), (-20.17,18.24), (-16.85,-13.34), (19.2,-13.33)
STREET = [(19.24,-8.11),(19.62,-6.75),(20.52,-4.72),(21.54,-3.15),(23.66,-.82),
          (26.29,.91),(28.41,1.76),(30.23,2.14)]
DECK = [SW,SE]+STREET+[NE,NW]
GATE = (5.37,8.89)      # opening to the ferry gangway on the west edge

PLACE = dict(name="Fulton Ferry Landing", at=[-73.99518,40.70332], angle=-26.5,
             group="attraction", order=60, detail=62, anchor=[-2,2,5],
             view=[2,1,2,19.2,58,24], area=DECK,
             replace=[[(16.7,2.6),(21.9,2.6),(21.9,7.9),(16.7,7.9)]],
             pierCut=[[SW,SE,(30.3,2),(30.3,11.7),(-20.17,18.24)],
                      [(-16.85,-26.6),(19,-26.6),(19.2,-13.2),(-16.85,-13.2)]],
             clear=[DECK])

BOARDS = ("a08c7b","998673","a59180")
CONCRETE = "cdc3b2"
CAP = pavers("d8d0c2")
SHADE = water("2f7f9b")
RIVER = water("2271b2")
PILE = "6d6257"
TIMBER = "75685b"
STEEL = metal("8b8f8c")
POST = metal("6f736f")
CABLE = "a9afae"
IRON = metal("30363a")
SLATE = pavers("76807f")
PINK = pavers("c79f94")
BRONZE = brass("9c8153")
PAVING = "b9b3a9"
GRANITE = ashlar("d3cec4")
WHITE = "f0eee7"
CLAP = "dddcd6"
NAVY = "3c5068"
WOOD = "b98a5c"
CLOTH = "d9bd8c"
ROOF = shingle("9c4f44")
MINT = "8fcfbc"


def mix(a, b, t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def inset(path, d):
    """Offset an open path to its left with mitred corners."""
    out = []
    for i,p in enumerate(path):
        dirs = [(b[0]-a[0],b[1]-a[1]) for a,b in zip(path[max(0,i-1):i+1],path[max(1,i):i+2])]
        dirs = [(x/hypot(x,y),y/hypot(x,y)) for x,y in dirs]
        nx = sum(-v for _,v in dirs)
        ny = sum(u for u,_ in dirs)
        k = d*len(dirs)/(nx*nx+ny*ny) if len(dirs)==1 else 2*d/(nx*nx+ny*ny)
        out.append((p[0]+nx*k,p[1]+ny*k))
    return out


WATERSIDE = [NE,NW,SW,SE]
INNER = inset(WATERSIDE,.42)


def clip(ring, x, keep):
    """Part of a ring on one side of a line of constant x."""
    out = []
    for a,b in zip(ring,ring[1:]+ring[:1]):
        u,v = (a[0]-x)*keep,(b[0]-x)*keep
        if u>=0: out.append(a)
        if u*v<0: out.append(mix(a,b,u/(u-v)))
    return out


def planks(m):
    ring = [INNER[2],INNER[3]]+STREET+[INNER[0],INNER[1]]
    if not m.detail:
        m.cap(ring,G,BOARDS[0])
        return
    n = 84
    x0,x1 = INNER[1][0],30.23
    for i in range(n):
        strip = clip(clip(ring,x0+(x1-x0)*i/n,1),x0+(x1-x0)*(i+1)/n,-1)
        if len(strip)>2:
            m.cap(strip,G,BOARDS[(i*7+i//3)%3])


def structure(m):
    # River in the shade of the deck. The former barge slip is open water.
    m.cap([SW,SE]+STREET+[NE,NW],.06,SHADE)
    base = G-.95
    for (a,b),(c,d) in zip(zip(WATERSIDE,WATERSIDE[1:]),zip(INNER,INNER[1:])):
        m.quad((*b,base),(*a,base),(*a,CURB),(*b,CURB),CONCRETE)
        m.quad((*a,CURB),(*c,CURB),(*d,CURB),(*b,CURB),CAP)
        m.quad((*c,G),(*d,G),(*d,CURB),(*c,CURB),CONCRETE)
    m.cap(DECK[::-1],base,TIMBER)
    # The survey keeps ground under the departed barge and its two gangways.
    with m.drape():
        for x0,x1 in ((-17.6,-6.6),(8.2,18.8)):
            m.cap([(x0,-28.8),(x1,-28.8),(x1,-13.2),(x0,-13.2)],.07,RIVER)
    # Curved paving eases the deck down to the plaza, with granite joints.
    land = [SE]+STREET+[NE]
    foot = inset(land,-2.6)
    for i,(a,b,c,d) in enumerate(zip(land,land[1:],foot,foot[1:])):
        m.quad((*c,.02),(*d,.02),(*b,G),(*a,G),PAVING)
        if m.detail and i in (1,4,7):
            q = [mix(a,b,.0),mix(c,d,.0),mix(c,d,.14),mix(a,b,.14)]
            m.quad(*[(*p,h+.03) for p,h in zip(q,(G,.02,.02,G))],GRANITE)
    m.tri((*SE,.02),(*foot[0],.02),(*SE,G),CONCRETE)
    m.tri((*foot[-1],.02),(*NE,.02),(*NE,G),CONCRETE)
    # Square concrete piles just inside the edge beam.
    for a,b,n in ((NE,NW,10),(NW,SW,7),(SW,SE,8)):
        turn = atan2(b[1]-a[1],b[0]-a[0])
        k = n if m.detail else (n+1)//2
        for i in range(k):
            x,y = mix(a,b,(i+.5)/k)
            m.box(x-sin(turn)*.65,y+cos(turn)*.65,-1.3,.55,.55,base+1.3,CONCRETE,turn,top=False,bottom=False)
    # Timber fender piles on the bridge side, and the cluster at the outer corner.
    for i in range(6):
        x,y = mix(NW,NE,.14+.13*i)
        m.column(x+.05,y+.3,-1.3,.2,G+1.3+(.75,.35,.95)[i%3],PILE,7 if m.detail else 4,cap="85796c")
        if m.detail:
            m.column(x+.47,y+.27,-1.3,.19,G+1.75,PILE,7,cap="85796c")
    for i,(u,v) in enumerate(((-.45,.35),(.05,.6),(-.62,-.12))):
        if m.detail or i<2:
            m.column(NW[0]+u,NW[1]+v,-1.3,.26,G+3.2-.18*i,PILE,8 if m.detail else 4,cap="85796c")


def railing(m, a, b, lamps=()):
    """Bays of fanned cable under a double top rail, after the bridge's stays."""
    length = hypot(b[0]-a[0],b[1]-a[1])
    turn = atan2(b[1]-a[1],b[0]-a[0])
    n = max(1,round(length/2.55))
    top = CURB+RAIL
    m.beam((*a,top),(*b,top),.052 if m.detail else .085,STEEL,5 if m.detail else 3)
    if m.detail:
        m.beam((*a,top-.2),(*b,top-.2),.03,STEEL,4)
        m.beam((*a,CURB+.1),(*b,CURB+.1),.03,STEEL,3)
    else:
        m.beam((*a,CURB+.42),(*b,CURB+.42),.045,CABLE,3)
    for i in range(n+1):
        x,y = mix(a,b,i/n)
        if i in lamps:
            m.box(x,y,CURB,.24,.24,1.02,POST,turn,top=False,bottom=False)
            m.box(x,y,CURB+1.02,.2,.2,.13,lit("ffd79a"),turn,top=False,bottom=False)
            m.box(x,y,CURB+1.15,.26,.26,.1,POST,turn)
            m.light(x,y,CURB+1.1,7,"ffc27d",True)
        elif m.detail or not i%3:
            m.box(x,y,CURB,.1,.1,RAIL+.05,POST,turn,bottom=False)
        if m.detail and i<n:
            # Alternate the hub from side to side so that fans meet in pairs.
            p,q = mix(a,b,(i+.03)/n),mix(a,b,(i+.97)/n)
            if i%2: p,q = q,p
            hub = (*mix(p,q,.03),top-.23)
            for t in (.22,.48,.74,1):
                m.wire(hub,(*mix(p,q,t),CURB+.1),.012,CABLE)
            m.wire(hub,(*q,CURB+.46),.012,CABLE)
            m.box(*mix(p,q,.05),top-.42,.2,.05,.22,POST,turn)


def rails(m):
    ne,nw,sw,se = inset(WATERSIDE,.2)
    railing(m,(29.6,ne[1]+.07),nw,(2,6,10,14,18))
    def west(y): return mix(nw,sw,(nw[1]-y)/(nw[1]-sw[1]))
    railing(m,nw,west(GATE[1]),(4,))
    railing(m,west(GATE[0]),sw,(0,4))
    railing(m,sw,(18.85,se[1]),(0,4,8,12))


def smooth(path, steps):
    out = []
    for i in range(len(path)-1):
        p0,p1,p2,p3 = path[max(0,i-1)],path[i],path[i+1],path[min(len(path)-1,i+2)]
        for j in range(steps):
            t = j/steps
            out.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)
                             for a,b,c,d in zip(p0,p1,p2,p3)))
    return out+[path[-1]]


def inlays(m):
    """Stone band and medallions. Their inscriptions and reliefs are left out."""
    z = G+.025
    path = smooth([(-11,15.9),(-14.1,13.9),(-14,10.4),(-11.8,6),(-11.4,1.5),
                   (-12.6,-2.3),(-14.1,-5.3),(-13.9,-8.8),(-12.6,-12.2)],4 if m.detail else 1)
    sides = []
    for i,p in enumerate(path):
        a,b = path[max(0,i-1)],path[min(len(path)-1,i+1)]
        k = .55/hypot(b[0]-a[0],b[1]-a[1])
        u,v = -(b[1]-a[1])*k,(b[0]-a[0])*k
        sides.append(((p[0]+u,p[1]+v,z),(p[0]-u,p[1]-v,z)))
    for i,((a,b),(c,d)) in enumerate(zip(sides,sides[1:])):
        m.quad(b,d,c,a,PINK if m.detail and i%4==1 else SLATE)
    def disc(x,y,r,h,paint,n):
        m.cap([(x+r*cos(tau*i/n),y+r*sin(tau*i/n)) for i in range(n)],h,paint)
    n = 28 if m.detail else 10
    disc(-17.1,14.7,1.55,z,SLATE,n)
    disc(-15.1,-11.1,1.3,z,SLATE,n)
    if m.detail:
        disc(-17.1,14.7,1.18,z+.02,PINK,n)
        disc(-17.1,14.7,.8,z+.04,SLATE,n)
        m.box(-17.1,14.7,z+.03,.85,.65,.03,BRONZE,.3,bottom=False)
        disc(-15.1,-11.1,.27,z+.02,BRONZE,12)
        for i in range(5):
            disc(-15.1+.82*cos(tau*i/5),-11.1+.82*sin(tau*i/5),.27,z+.02,BRONZE,12)
    # Granite threshold where the deck meets the street plaza.
    land = [SE]+STREET
    back = inset(land,.5)
    for a,b,c,d in zip(land,land[1:],back,back[1:]):
        m.quad((*a,z),(*b,z),(*d,z),(*c,z),GRANITE)


def cleat(m, x, y, turn):
    """Oversized mooring cleat used as a seat."""
    def at(u): return x+u*cos(turn),y+u*sin(turn)
    if not m.detail:
        m.box(x,y,G,1.6,.42,.52,IRON,turn,bottom=False)
        return
    m.box(x,y,G,1.35,.72,.05,IRON,turn,bottom=False)
    for u in (-.33,.33):
        m.column(*at(u),G+.05,.24,.33,IRON,8,.17,cap=False)
    m.box(x,y,G+.36,1.3,.42,.14,IRON,turn)
    for s in (-1,1):
        m.beam((*at(.62*s),G+.43),(*at(1.0*s),G+.5),.16,IRON,6,.09)


def furniture(m):
    north = atan2(NW[1]-NE[1],NW[0]-NE[0])
    for t in (.2,.33,.46,.59,.72,.85):
        x,y = mix(NE,NW,t)
        cleat(m,x-sin(north)*1.75,y+cos(north)*1.75,north)
    for x in (-8,-1,6,13):
        cleat(m,x,-11.5,0)
    boulder(m,22.6,.35,G-.05,.75,.62,1.15,seed=3,tint="8b8781",facet="a29e97")
    # Tall pole on a stone base where the south rail meets the street.
    m.box(18.45,-12.45,G,.55,.55,1.15,GRANITE,bottom=False)
    m.column(18.45,-12.45,G+1.15,.085,8.6,metal("c9cdcb"),7 if m.detail else 4,.05,cap=False)
    m.column(18.45,-12.45,G+9.75,.11,.18,metal("d9dcda"),6 if m.detail else 4)


def shed(m):
    """White clapboard shed with a red gable. Survey roof height is 16 ft."""
    ring = [(17.05,3.2),(21.45,2.75),(21.85,5.85),(20.2,6.05),(20.35,7.35),(17.5,7.7)]
    a = -.11
    def at(u,v): return 19.3+u*cos(a)-v*sin(a),5.2+u*sin(a)+v*cos(a)
    eave,ridge = G+3.25,G+4.88
    m.prism(ring,G,eave,WHITE,cap=False)
    w,front,back = 2.42,-2.3,2.4
    # Gable faces the plaza. Its ridge runs back toward the bridge.
    for v,flip in ((front+.16,1),(back-.16,-1)):
        p = [(*at(-2.2*flip,v),eave),(*at(2.2*flip,v),eave),(*at(0,v),ridge-.12)]
        m.tri(*p,WHITE)
    for s in (-1,1):
        lo0,lo1,hi0,hi1 = at(s*w,front),at(s*w,back),at(0,front),at(0,back)
        q = [(*lo0,eave-.1),(*lo1,eave-.1),(*hi1,ridge),(*hi0,ridge)]
        m.quad(*(q if s>0 else q[::-1]),ROOF)
        low = [(x,y,z-.12) for x,y,z in q]
        m.quad(*(low[::-1] if s>0 else low),CLAP)
        if m.detail:
            m.beam((*lo0,eave-.13),(*hi0,ridge-.03),.075,WHITE,4)
            m.beam((*lo1,eave-.13),(*hi1,ridge-.03),.075,WHITE,4)
    south,east = m.wall(ring[0],ring[1]),m.wall(ring[1],ring[2])
    if m.detail:
        for z in (.55,1.1,1.65,2.2,2.75):
            for wall in (south,east):
                wall.box(wall.length/2,G+z,wall.length,.03,.035,CLAP,.012)
        # Blank panel in a timber frame, a round vent and the mint sash.
        south.box(1.35,G+1.2,1.15,.1,1.35,WOOD,.05)
        south.panel(1.35,G+1.29,.97,1.17,MINT,.115)
        x,y = at(0,front+.14)
        c = [(x+.24*cos(tau*i/12)*cos(a),y-.03+.24*cos(tau*i/12)*sin(a),ridge-1.15+.24*sin(tau*i/12)) for i in range(12)]
        for i in range(1,11):
            m.tri(c[0],c[i],c[i+1],"3a4148")
        east.box(1.55,G+1.02,1.1,.1,1.55,MINT,.04)
    pane = room_window("4f6470",19.3,5.2,1)
    for i in ((-.25,.25) if m.detail else (0,)):
        east.panel(1.55+i,G+1.12,.42 if m.detail else .95,1.35,pane,.1)


def pavilion(m):
    """Open bar frame, with a retractable cloth roof drawn back to the bay edges."""
    x0,x1,y0,y1 = 1.7,11.7,-.4,8.5
    h = G+3.45
    n = 3
    # Low navy wall and timber counter. The plaza side stays open by the kitchen.
    for x,y,w,d in ((6.7,y0,10,.32),(6.7,y1,10,.32),(x0,4.05,.32,8.58)):
        m.box(x,y,G,w,d,.92,NAVY,top=False,bottom=False)
        m.box(x,y,G+.92,w+.12,d+.14,.08,WOOD)
    for i in range(n+1):
        x = x0+(x1-x0)*i/n
        for y in (y0,y1):
            m.box(x,y,G,.16,.16,3.3,WOOD if i%2 else WHITE,top=False,bottom=False)
        m.box(x,(y0+y1)/2,h-.17,.14,y1-y0+.9,.2,WHITE)
    for y in ((y0,(y0+y1)/2,y1) if m.detail else (y0,y1)):
        m.box((x0+x1)/2,y,h-.15,x1-x0+.8,.13,.15,WHITE)
    for y in (y0+2.2,y1-2.2):
        if m.detail: m.box((x0+x1)/2,y,h-.1,x1-x0,.07,.08,WHITE)
    # Folded cloth, slightly sagging between its battens.
    for i in range(n):
        a = x0+(x1-x0)*i/n+.14
        for y,s in ((y0+.1,1),(y1-.1,-1)):
            for j in range(3 if m.detail else 1):
                d = .42 if m.detail else 1.26
                p,q = y+s*d*j,y+s*d*(j+1)
                lo = h-.24-(.12 if j%2 else 0); hi = h-.24-(0 if j%2 else .12)
                r = [(a,p,lo),(a+3.05,p,lo),(a+3.05,q,hi),(a,q,hi)]
                m.quad(*(r if s>0 else r[::-1]),CLOTH)
                m.quad(*[(x,y2,z-.03) for x,y2,z in (r[::-1] if s>0 else r)],CLOTH)
    # Central bar counter.
    m.box(6.7,4.05,G,4.4,2.6,1.02,NAVY,top=False,bottom=False)
    m.box(6.7,4.05,G+1.02,4.7,2.9,.09,WOOD)
    if m.detail:
        m.box(6.7,4.05,G+1.11,3.5,.5,.55,"c9ccc8",bottom=False)
        for i in range(5):
            for y in (2.15,5.95):
                m.column(4.9+.9*i,y,G,.17,.72,IRON,6,.19)
        for i in range(3):
            m.box(3.37+3.33*i,1.1,G,1.5,.7,.74,WHITE,top=WOOD,bottom=False)
            m.box(3.37+3.33*i,7.2,G,1.5,.7,.74,WHITE,top=WOOD,bottom=False)
    for x in (3.4,6.7,10):
        m.box(x,4.05,h-.42,.22,.22,.2,lit("ffdca6"),bottom=True)
    m.light(6.7,4.05,h-.5,11,"ffc37e",True)
    # Closed kitchen between the bar and the shed.
    m.box(14.3,5.2,G,5.0,3.9,.95,NAVY,-.05,top=False,bottom=False)
    m.box(14.3,5.2,G+.95,5.0,3.9,1.75,WHITE,-.05,top=False,bottom=False)
    m.box(14.3,5.2,G+2.7,5.25,4.15,.18,"dedfdb",-.05,top="e8e8e4")
    if m.detail:
        m.box(12.95,3.27,G+1.05,1.3,.1,1.2,WOOD,-.05)
        m.box(12.95,3.23,G+1.15,1.1,.08,1,glass("3d4c56"),-.05)
        m.box(14.9,5.6,G+2.88,1.1,.9,.55,metal("b4b9b8"),-.05,bottom=False)


def build(m):
    structure(m)
    planks(m)
    inlays(m)
    rails(m)
    furniture(m)
    shed(m)
    pavilion(m)
