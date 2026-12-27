"""Red Hook ferry landing in Atlantic Basin: barge, gangway and shore platform.

Local x runs along the barge toward Pier 11, y out from Clinton Wharf toward
the open basin. The origin is the center of the barge. Heights are above the
map's water. The floating deck is drawn at one middle stage of the tide.
"""
from math import atan2, hypot, pi, sin
from art import lit, metal

DECK = 1.4              # barge deck
SHORE = 1.55            # fixed platform at the bulkhead
STREET = .32            # sidewalk end of the platform
EAVE = DECK+3.15        # canopy valleys
RISE = .62              # height of each canopy vault
TOP = 8.1               # anchor piles

# Surveyed outline, split into its three parts.
L, W = 13.68, 5.63
BARGE = [(-L,-W),(L,-W),(L,W),(-L,W)]
FOLD = -28.6            # where the shore platform starts to slope
GANG = (-1.19, 2.29, -24.92, -5.63)
PLATFORM = [(-3.06,-34.2),(3.24,-34.05),(3.24,-24.92),(-3.06,-24.92)]

HULL = metal("4c555b")
GUARD = "2c3033"
PLATE = ("b9bdbb","aaafae")
BENCH = "e2d3b4"
CONCRETE = "c6c2b8"
CURB = "aca89e"
STEEL = metal("b9c0c2")
RAIL = metal("cfd4d4")
PILE = "655a51"
CAP = "d8cdb4"
WHITE = "f3f3ee"
SOFFIT = "dcded9"
TREAD = "c9bda3"

# Canopy: eight vaults across the barge, set back from the boarding edge.
X0, X1, Y0, Y1, BAYS = -10.6, 12.2, -5.35, 4.1, 8
RAMPS = (-6.9, 6.1)

PLACE = dict(name="Red Hook Ferry Landing", at=[-74.01334983,40.68096316], angle=-43.144,
             group="attraction", order=60, anchor=[0,0,7], view=[0,-8,2.4,19.15,57,262], detail=60,
             area=[(-15.5,7.5),(-15.5,-7.5),(-3.1,-7.5),(-3.1,-34.2),(3.3,-34.1),(3.3,-7.5),
                   (15.5,-7.5),(15.5,7.5)],
             clear=[[(-15.5,-7.5),(15.5,-7.5),(15.5,7.5),(-15.5,7.5)],PLATFORM],
             pierCut=[[(-13.9,-5.85),(13.9,-5.85),(13.9,5.85),(-13.9,5.85)],
                      [(-3.3,-34.45),(3.45,-34.3),(3.45,-5.6),(-3.3,-5.6)]])


def mix(a, b, t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def railing(m, a, b, z, step=2, end=None):
    """Pipe rail with posts, and taut lines between them up close."""
    a,b = (*a,z),(*b,z if end is None else end)
    up = lambda p,h: (*p[:2],p[2]+h)
    m.beam(up(a,1.08),up(b,1.08),.045 if m.detail else .07,RAIL,4 if m.detail else 3)
    n = max(1,round(hypot(b[0]-a[0],b[1]-a[1])/step))
    turn = atan2(b[1]-a[1],b[0]-a[0])
    for i in range(0,n+1,1 if m.detail else n):
        m.box(*mix(a,b,i/n),.07,.07,1.08,RAIL,turn,top=False,bottom=False)
    if m.detail:
        for h in (.2,.42,.64,.86):
            m.wire(up(a,h),up(b,h),.013,STEEL)


def pile(m, x, y, top=TOP):
    m.column(x,y,-1.5,.46,top+1.5,PILE,12 if m.detail else 6,cap=False)
    m.column(x,y,top,.5,.42,CAP,12 if m.detail else 6,upper=.1)


def collar(m, x, y, dx, dy):
    """Pile held in an open steel bracket on the barge edge."""
    pile(m,x,y)
    z, r = DECK-.42, .72
    if m.detail:
        for s in (-1,1):
            m.box(x+s*r,y,z,.24,2*r+.24,.5,STEEL)
            m.box(x,y+s*r,z,2*r-.24,.24,.5,STEEL)
        m.box(x-dx*.98,y-dy*.98,z+.05,.3 if dx else 1.1,.3 if dy else 1.1,.38,STEEL)
    else:
        m.box(x,y,z,2*r+.24,2*r+.24,.5,STEEL,bottom=False)


def canopy(m):
    bay = (X1-X0)/BAYS
    n = 8 if m.detail else 4
    path = []
    for b in range(BAYS):
        for i in range(n):
            path.append((X0+bay*(b+i/n),EAVE+RISE*sin(pi*i/n)))
    path.append((X1,EAVE))
    t = .13
    for (a,p),(b,q) in zip(path,path[1:]):
        m.quad((a,Y0,p+t),(b,Y0,q+t),(b,Y1,q+t),(a,Y1,p+t),WHITE)
        m.quad((a,Y1,p),(b,Y1,q),(b,Y0,q),(a,Y0,p),SOFFIT)
        m.quad((a,Y0,p),(b,Y0,q),(b,Y0,q+t),(a,Y0,p+t),WHITE)
        m.quad((b,Y1,q),(a,Y1,p),(a,Y1,p+t),(b,Y1,q+t),WHITE)
    m.quad((X0,Y1,EAVE),(X0,Y0,EAVE),(X0,Y0,EAVE+t),(X0,Y1,EAVE+t),WHITE)
    m.quad((X1,Y0,EAVE),(X1,Y1,EAVE),(X1,Y1,EAVE+t),(X1,Y0,EAVE+t),WHITE)
    # Steel frames stand under the valleys. Posts skip the gangway door.
    for i in range(0,BAYS+1,1 if m.detail else 2):
        x = X0+bay*i+(.12 if i==0 else -.12 if i==BAYS else 0)
        if m.detail:
            m.box(x,(Y0+Y1)/2,EAVE-.24,.16,Y1-Y0-.2,.22,STEEL)
        if i%2==0:
            for y in (Y0+.35,Y1-.35):
                m.box(x,y,DECK,.2,.2,EAVE-DECK-(.24 if m.detail else 0),STEEL,top=False,bottom=False)
    for y in (Y0+.35,Y1-.35):
        m.box((X0+X1)/2,y,EAVE-.42,X1-X0-.3,.14,.18,STEEL)
    # Slim fixtures hang from the frames.
    for b in (1,3,5,7) if m.detail else (1,5):
        x = X0+bay*b
        m.box(x,-.6,EAVE-.33,.14,1.8,.08,lit("ffe6bf"))
    # Pools of light stay low, so the deck is lit and the roof stays dim.
    for b in (1,3.5,6):
        m.light(X0+bay*(b+.5),-.6,DECK+.5,3.6,"ffc080")


def barge(m):
    m.sides(BARGE,-.8,BARGE,DECK,HULL)
    # Deck plates alternate slightly, so the shaded floor reads as a floor.
    n = 12 if m.detail else 6
    for i in range(n):
        a,b = -L+2*L*i/n,-L+2*L*(i+1)/n
        m.quad((a,-W,DECK),(b,-W,DECK),(b,W,DECK),(a,W,DECK),PLATE[i%2])
    # Pale waiting line behind the boarding edge, and the long middle benches.
    m.quad((-12.6,3,DECK+.025),(12.6,3,DECK+.025),(12.6,3.2,DECK+.025),(-12.6,3.2,DECK+.025),"e6cf7a")
    for x in (-7.4,-3.2,4.2,8.4):
        m.box(x,-.6,DECK+.38,2.9,1.05,.12,BENCH,bottom=False)
        if m.detail:
            m.box(x,-.6,DECK+.5,2.9,.1,.5,BENCH,bottom=False)
            for q in (-1.1,1.1):
                m.box(x+q,-.6,DECK,.12,.8,.38,STEEL,top=False,bottom=False)
    # Rubbing strake just proud of the hull.
    for x,y,w,d in ((0,W+.07,2*L,.14),(0,-W-.07,2*L,.14),(-L-.07,0,.14,2*W),(L+.07,0,.14,2*W)):
        m.box(x,y,DECK-.38,w,d,.24,GUARD)
    for x,y,dx,dy in ((-9.6,W+1.05,0,1),(9.6,W+1.05,0,1),(-9.6,-W-1.05,0,-1),(6,-W-1.05,0,-1),
                      (-L-1.05,-3.4,-1,0),(-L-1.05,3.2,-1,0),(L+1.05,-3.4,1,0),(L+1.05,3.2,1,0)):
        collar(m,x,y,dx,dy)
    for x in RAMPS:
        # Hinged boarding ramp between dark fender posts.
        a,b = (DECK+.5,DECK+.28)
        y0,y1 = W-1.4,W+1.5
        m.quad((x-.95,y0,a),(x+.95,y0,a),(x+.95,y1,b),(x-.95,y1,b),TREAD)
        m.quad((x-.95,y1,b-.16),(x+.95,y1,b-.16),(x+.95,y0,a-.16),(x-.95,y0,a-.16),HULL)
        m.quad((x+.95,y1,b-.16),(x-.95,y1,b-.16),(x-.95,y1,b),(x+.95,y1,b),STEEL)
        for s in (-1,1):
            e = x+s*.95
            face = ((e,y0,a-.16),(e,y1,b-.16),(e,y1,b),(e,y0,a))
            m.quad(*(face if s>0 else face[::-1]),STEEL)
            m.box(x+s*1.35,W+.36,-.8,.5,.44,DECK+1.5,GUARD)
            if m.detail:
                m.beam((e,y0,a+1),(e,y1,b+1),.04,RAIL,4)
                for t in (0,.33,.67,1):
                    m.beam((e,y0+(y1-y0)*t,a+(b-a)*t),(e,y0+(y1-y0)*t,a+(b-a)*t+1),.035,RAIL,4)
        # Short sloping deck up to the ramp hinge.
        m.quad((x-.95,y0-2.2,DECK+.02),(x+.95,y0-2.2,DECK+.02),(x+.95,y0,a),(x-.95,y0,a),TREAD)
        for s in (-1,1):
            e = x+s*.95
            face = ((e,y0-2.2,DECK),(e,y0,DECK),(e,y0,a))
            m.tri(*(face if s>0 else face[::-1]),STEEL)
    e = .2
    x0,x1,y0,y1 = -L+e,L-e,-W+e,W-e
    for a,b in (((x0,y0),(GANG[0]-.1,y0)),((GANG[1]+.1,y0),(x1,y0)),((x1,y0),(x1,y1)),((x0,y1),(x0,y0)),
                ((x0,y1),(RAMPS[0]-1.2,y1)),((RAMPS[0]+1.2,y1),(RAMPS[1]-1.2,y1)),((RAMPS[1]+1.2,y1),(x1,y1))):
        railing(m,a,b,DECK)
    if m.detail:
        # Two blank ticket machines by the gangway, and mooring bitts.
        for x in (3.3,4):
            m.box(x,-4.75,DECK,.55,.4,1.55,metal("3f6f94"),bottom=False)
        for x in (-12.6,-2.2,1.4,12.9):
            for s in (-.22,.22):
                m.column(x+s,4.85,DECK,.11,.42,GUARD,7)


def gangway(m):
    x0,x1,far,near = GANG
    near += .9
    hi,lo = SHORE+.04,DECK+.16
    x0,x1 = x0+.12,x1-.12
    m.quad((x0,far,hi),(x1,far,hi),(x1,near,lo),(x0,near,lo),TREAD)
    m.quad((x0,near,lo-.2),(x1,near,lo-.2),(x1,far,hi-.2),(x0,far,hi-.2),STEEL)
    n = 12
    for x in (x0,x1):
        a,b = (x,far,hi),(x,near,lo)
        up = lambda p,h: (*p[:2],p[2]+h)
        m.beam(up(a,-.1),up(b,-.1),.12,WHITE,4)
        m.beam(up(a,1.5),up(b,1.5),.09,WHITE,4)
        for i in range(n+1) if m.detail else (0,n):
            p = mix(a,b,i/n)
            m.beam(up(p,-.1),up(p,1.5),.05,WHITE,4)
        for i in range(0,n,1 if m.detail else 3):
            p,q = mix(a,b,i/n),mix(a,b,(i+(1 if m.detail else 3))/n)
            odd = i//(1 if m.detail else 3)%2
            m.beam(up(p,1.5 if odd else -.1),up(q,-.1 if odd else 1.5),.045,WHITE,4 if m.detail else 3)
        if m.detail:
            m.wire(up(a,.95),up(b,.95),.022,STEEL)
    m.light((x0+x1)/2,-15,(hi+lo)/2+.8,4,"ffc080")


def shore(m):
    # Level at the gangway, then easing down to the map's low sidewalk.
    a,b,c,d = PLATFORM
    p,q = (-3.06,FOLD),(3.24,FOLD)
    m.quad((*p,SHORE),(*q,SHORE),(*c,SHORE),(*d,SHORE),CONCRETE)
    m.quad((*a,STREET),(*b,STREET),(*q,SHORE),(*p,SHORE),CONCRETE)
    m.quad((*c,-.6),(*d,-.6),(*d,SHORE),(*c,SHORE),CURB)
    m.quad((*q,-.6),(*c,-.6),(*c,SHORE),(*q,SHORE),CURB)
    m.quad((*d,-.6),(*p,-.6),(*p,SHORE),(*d,SHORE),CURB)
    m.quad((*b,-.6),(*q,-.6),(*q,SHORE),(*b,STREET),CURB)
    m.quad((*p,-.6),(*a,-.6),(*a,STREET),(*p,SHORE),CURB)
    m.quad((*a,-.6),(*b,-.6),(*b,STREET),(*a,STREET),CURB)
    for x in (-2.9,3.08):
        railing(m,(x,FOLD),(x,-25.1),SHORE)
        railing(m,(x,-33.8),(x,FOLD),STREET+.04,end=SHORE)
    railing(m,(-2.9,-25.1),(GANG[0]-.05,-25.1),SHORE)
    railing(m,(GANG[1]+.05,-25.1),(3.08,-25.1),SHORE)
    # Plain gate frame where the gangway hinges.
    for x in (GANG[0]-.15,GANG[1]+.15):
        m.box(x,-25.25,SHORE,.2,.2,2.75,STEEL,bottom=False)
    m.box(.55,-25.25,SHORE+2.75,3.98,.24,.24,STEEL)
    for x in (-2.7,2.88):
        m.column(x,-28.2,SHORE,.07,3.7,STEEL,6 if m.detail else 4,cap=False)
        m.box(x,-28.2,SHORE+3.7,.34,.34,.16,lit("ffe6bf"),top=STEEL)
        m.light(x,-28.2,SHORE+3.6,6,"ffbf84",True)


def build(m):
    barge(m)
    canopy(m)
    gangway(m)
    shore(m)
    # Two free-standing guide piles between the berths.
    for y in (16.5,21.5):
        pile(m,0,y,7.6)
