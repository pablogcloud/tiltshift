"""Pier 62, Hudson River Park. A paved deck on piles with three wedge planters
and the folded green roof of the carousel pavilion.

Local x runs along the south edge toward Manhattan, y toward Pier 64. Survey
heights are NAVD88 metres. up() moves them to the height of the drawn deck.
"""
from math import atan2, cos, hypot, pi, sin, tau
from art import circle, clear_glass, lit, metal, pavers
from details import shrub

DECK = 2.68             # survey height of the paved deck
G = .85                # the same deck in the map, level with the drawn shore


def up(z): return z-DECK+G


T = up(3.02)            # timber platform around the carousel

RING = [(-51.4,-23),(47.9,-22.9),(48.7,-17.8),(52.2,13.4),(52.9,23.2),(40.1,21.7),(13.4,18.5),
        (-.3,16.9),(-50.2,11),(-51.3,10.8)]
# Planter outlines and the height of the soil at each corner.
NORTH = [(-22,3.4,3.55),(-8,.9,3.75),(-3,1.4,3.6),(10,4.9,3.35),(18.5,7.6,3.15),(18.5,11.2,3.2),(-22,6.8,3.7)]
WEST = [(-37.2,-13.3,3.55),(-28,-16.7,3.6),(-10,-17,3.65),(-7.5,-15.5,3.6),(2,-8.7,3.3),(1.5,-5.2,3.35),
        (-19,-10.8,3.75),(-38.6,-9.2,3.6)]
SOUTH = [(1.5,-17,3.2),(42.2,-17,3.05),(40.6,-12.8,3.2),(27,-12.3,3.35),(24,-9.2,3.75),(8,-11.2,3.5),(1.5,-13,3.2)]

# Timber platform between its lower and upper edges, west to east.
LOW = [(-22,3.2),(-17,-10.3),(1.5,-5),(1.6,-13),(8,-11),(24,-9),(27,-12.1),(40.6,-12.6),(43.5,-10.4),(48.7,-7.8)]
HIGH = [(-22,3.2),(-8,.7),(-3,1.2),(10,4.7),(18.5,7.4),(18.6,11.5),(46.5,11.5),(48.7,-7.8)]

PLACE = dict(name="Pier 62", at=[-74.0106,40.7488], angle=-8, group="park", order=20,
             anchor=[36,-4,11], view=[8,-3,2,18.95,58,212], detail=90,
             area=RING, clear=[RING],
             pierCut=[[(-52,-23.6),(47.6,-23.5),(53,23.8),(-52,11.4)]])

PAVING = pavers("c6beb0")
CONCRETE = "c3c0b6"
SLAB = "8f8f84"
UNDER = "4d5148"
PILE = "5c6654"
BOARDS = ("a19990","9b938a")
FASCIA = "7b746c"
SEAT = "b0a596"
STEEL = "8ba3ad"      # blue-gray pavilion frame
TRUSS = "7d949f"
RAIL = "aeb1ad"
LAMP = "6f9797"
SEDUM = "8c8d52"
CEILING = "c9b685"
SOIL = "7f7a4e"
MESH = "bcc1c5"
WOOD = "8a5a3c"
DARK = "39433f"

# Folded roof, survey heights.
ROOF = dict(
    t=(12.5,-9.2,8.5), n1=(20,-4.4,9.4), a=(25.5,-.4,8.8), n2=(31,3,7.8), b=(37.5,4.2,9), n3=(44,5.5,9.7),
    a1=(20.5,-5.6,9.7), a2=(27,-2,9.75), a3=(32.5,0,9.95), a4=(38,1,10.2), a5=(45,.5,9.85),
    r1=(21,-7.1,9.9), r2=(28.3,-4.2,10.7), r3=(34.5,-4.6,10.9), r4=(39.5,-4,10.6), e=(48,-1.8,9.6),
    p=(28.4,-6.4,10.5), q=(28.6,-9.6,9.95), v=(35.5,-12.6,9.65), s=(41.6,-14.6,8.1), w=(42.9,-9.5,9.4),
    k=(43.6,-4,10), c=(36,-9,10.5))
FOLDS = """t r1 a1,t a1 n1,n1 a1 a2,n1 a2 a,a a2 a3,a a3 n2,n2 a3 a4,n2 a4 b,b a4 a5,b a5 n3,a5 e n3,
a1 r1 r2,a1 r2 a2,a2 r2 r3,a2 r3 a3,a3 r3 r4,a3 r4 a4,a4 r4 k,a4 k a5,a5 k e,r1 p r2,r2 p c,r2 c r3,
p q c,q v c,v s c,s w c,c w r4,c r4 r3,w k r4"""
EAVE = "t r1 p q v s w k e n3 b n2 a n1".split()
DRUM = (36,-4.3,6.5)

# Light standards and tree crowns located in the survey.
SOUTH_LAMPS = [(-48,-21.5),(-27.2,-21.5),(-5.5,-21.4),(15.8,-21.4),(37.2,-21.4)]
NORTH_LAMPS = [(-42.4,9.2),(-21.3,11.7),(-.2,14.2),(21,16.9),(42.1,19.4)]
TREES = [(-23.8,-14.5,13.3),(-30.1,-11.6,12.3),(-15.4,-12.5,12.1),(-9.7,-14.2,13.1),(-20.8,-15.8,11.2),
         (-7.5,-9.4,12),(-2.3,-8,11.6),(-33.3,-12.4,9.4),(-5,6.6,13),(-2.4,5,12.1),(-10.3,4.4,11.7),
         (-17.1,5.4,10.7),(1.8,5,11.4),(9,7.6,11.7),(12.8,8,12.7),(-13.8,3.2,10.4),(4.3,6.7,11.1),
         (19.4,-11.4,12.8),(18.5,-15.6,12.3),(22.7,-12.7,12.1),(10.1,-14.7,11.5),(30.6,-14,12.2),
         (36.8,-15.9,12),(13.2,-13,10.4)]


def deck(m):
    m.sides(RING,G-.75,RING,G,SLAB)
    m.cap(RING[::-1],G-.75,UNDER)
    m.cap(RING,G,PAVING)
    # Paved apron easing down to the drawn shore, which falls away to the south.
    inner = [RING[i] for i in (1,2,3,4)]
    outer = [(51.6,-22.9,.1),(52.2,-17.8,.14),(54.6,13.4,.55),(55,23.4,.66)]
    for a,b,c,d in zip(inner,outer,outer[1:],inner[1:]):
        m.quad((*a,G),b,c,(*d,G),PAVING)
    m.tri((*inner[0],0),(*outer[0][:2],0),(*inner[0],G),SLAB)
    # Timber fenders along the water, bents of piles behind them.
    for a,b in ((RING[0],RING[1]),(RING[5],RING[8]),(RING[9],RING[0])):
        n = max(2,round(hypot(b[0]-a[0],b[1]-a[1])/(3 if m.detail else 7)))
        turn = atan2(b[1]-a[1],b[0]-a[0])
        nx,ny = sin(turn),-cos(turn)
        for i in range(n+1):
            t = i/n
            x,y = a[0]+(b[0]-a[0])*t+nx*.14,a[1]+(b[1]-a[1])*t+ny*.14
            m.box(x,y,-1,.36,.36,G+.7,PILE,turn,bottom=False)
        if m.detail:
            mid = ((a[0]+b[0])/2+nx*.12,(a[1]+b[1])/2+ny*.12)
            m.box(*mid,G-.42,hypot(b[0]-a[0],b[1]-a[1]),.2,.3,PILE,turn)


def height(chain, x):
    for (x0,y0),(x1,y1) in zip(chain,chain[1:]):
        if x0 <= x <= x1 and x1 > x0:
            return y0+(y1-y0)*(x-x0)/(x1-x0)
    return chain[-1][1]


def boards(m):
    edge = LOW+HIGH[1:-1][::-1]
    m.sides(edge,G,edge,T,FASCIA)
    if not m.detail:
        m.cap(edge,T,BOARDS[0])
        return
    stops = sorted({p[0] for p in LOW+HIGH}|{-22+1.45*i for i in range(49)})
    for x0,x1 in zip(stops,stops[1:]):
        if x1-x0 < .02:
            continue
        lo,hi = x0+.001,x1-.001
        tint = BOARDS[int((x0+22.01)/1.45)%2]
        m.quad((x0,height(LOW,lo),T),(x1,height(LOW,hi),T),(x1,height(HIGH,hi),T),(x0,height(HIGH,lo),T),tint)


def planter(m, ring, seats):
    n = len(ring)
    for i in range(n):
        (x0,y0,z0),(x1,y1,z1) = ring[i],ring[(i+1)%n]
        m.quad((x0,y0,G),(x1,y1,G),(x1,y1,up(z1)),(x0,y0,up(z0)),CONCRETE)
    cx,cy = sum(p[0] for p in ring)/n,sum(p[1] for p in ring)/n
    cz = up(sum(p[2] for p in ring)/n)+.15
    for i in range(n):
        a,b = ring[i],ring[(i+1)%n]
        m.tri((a[0],a[1],up(a[2])),(b[0],b[1],up(b[2])),(cx,cy,cz),SOIL)
    # Long slatted benches with their backs against the planting.
    for a,b in seats:
        w,turn = hypot(b[0]-a[0],b[1]-a[1]),atan2(b[1]-a[1],b[0]-a[0])
        nx,ny = -sin(turn),cos(turn)
        x,y = (a[0]+b[0])/2,(a[1]+b[1])/2
        z = a[2]
        m.box(x+nx*.12,y+ny*.12,z,w,.24,.92,CONCRETE,turn,bottom=False)
        m.box(x+nx*.55,y+ny*.55,z,w-.3,.58,.45,SEAT,turn,bottom=False)
        if m.detail:
            m.box(x+nx*.28,y+ny*.28,z+.55,w-.3,.07,.32,SEAT,turn)


def lamp(m, x, y, turn):
    m.box(x,y,G,.42,.42,1.15,LAMP,bottom=False)
    m.column(x,y,G+1.15,.13,5.45,LAMP,6 if m.detail else 4,.08)
    dx,dy = cos(turn),sin(turn)
    m.beam((x-dx*.45,y-dy*.45,G+6.2),(x+dx*1.2,y+dy*1.2,G+6.2),.06,LAMP,4)
    m.column(x+dx*1.1,y+dy*1.1,G+5.72,.4,.32,LAMP,8 if m.detail else 5,.1)
    m.column(x+dx*1.1,y+dy*1.1,G+5.54,.16,.18,lit("ffe2b0"),6 if m.detail else 4)
    m.column(x,y,G+6.6,.08,.45,LAMP,4,.02)
    m.light(x+dx*1.1,y+dy*1.1,G+5.6,10,"ffc27e",True)


def railing(m, path):
    for a,b in zip(path,path[1:]):
        w = hypot(b[0]-a[0],b[1]-a[1])
        turn = atan2(b[1]-a[1],b[0]-a[0])
        x,y = (a[0]+b[0])/2,(a[1]+b[1])/2
        m.box(x,y,G+1.03,w,.09,.08,RAIL,turn)
        if m.detail:
            for h in (.3,.54,.78):
                m.box(x,y,G+h,w,.035,.035,RAIL,turn)
        n = max(1,round(w/(2.4 if m.detail else 7)))
        for i in range(n+1):
            t = i/n
            m.box(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,G,.14,.14,1.04,RAIL,turn,top=False,bottom=False)


def truss(m, a, b, low, panels):
    """Flat steel truss. The upper chord follows the roof just above it."""
    def at(p, q, t): return tuple(u+(v-u)*t for u,v in zip(p,q))
    c,d = (a[0],a[1],low),(b[0],b[1],low)
    m.beam(a,b,.13,TRUSS,4)
    m.beam(c,d,.12,TRUSS,4)
    if not m.detail:
        panels = max(2,panels//2)
    for i in range(panels):
        t,u = i/panels,(i+1)/panels
        if i % 2:
            m.beam(at(a,b,t),at(c,d,u),.075,TRUSS,3)
        else:
            m.beam(at(c,d,t),at(a,b,u),.075,TRUSS,3)
        if m.detail and i:
            m.beam(at(c,d,t),at(a,b,t),.06,TRUSS,3)


def pavilion(m):
    top = {k:(x,y,up(z)) for k,(x,y,z) in ROOF.items()}
    low = {k:(x,y,z-.34) for k,(x,y,z) in top.items()}
    for fold in FOLDS.replace("\n","").split(","):
        a,b,c = fold.split()
        p,q,r = top[a],top[b],top[c]
        if (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]) < 0:
            b,c = c,b
        m.tri(top[a],top[b],top[c],SEDUM)
        m.tri(low[a],low[c],low[b],CEILING)
    for a,b in zip(EAVE,EAVE[1:]+EAVE[:1]):
        m.quad(low[a],low[b],top[b],top[a],STEEL)
        if m.detail:                       # raised metal curb around the sedum
            p,q = top[a],top[b]
            m.beam((p[0],p[1],p[2]+.03),(q[0],q[1],q[2]+.03),.13,STEEL,4)
    # Paired steel posts. Their positions are estimated from photographs.
    posts = dict(n3=(42.8,4.4,9.45),n2=(31,2.2,7.95),a=(25.4,-1.3,8.95),t=(14,-8.6,8.65),q=(29,-9,9.95),
                 s=(40.8,-13.3,8.55),k=(43.3,-4.6,9.85),r=(21.6,-7,9.8))
    for x,y,z in posts.values():
        h = up(z)-.36-T
        if m.detail:
            for s in (-.2,.2):
                m.box(x+s,y,T,.13,.44,h,STEEL,bottom=False,top=False)
            for i in range(6):
                m.box(x,y,T+.4+i*(h-.8)/5,.3,.06,.3,STEEL)
        else:
            m.box(x,y,T,.5,.42,h,STEEL,bottom=False,top=False)
    def head(k):
        x,y,z = posts[k]
        return x,y,up(z)-.5
    base = up(7.25)
    for a,b,n in (("n2","n3",8),("a","n2",4),("t","a",8),("n3","k",6),("k","s",6),("q","s",8),
                  ("n2","q",8),("r","q",5),("t","r",5)):
        truss(m,head(a),head(b),base,n)
    if m.detail:
        x,y,z = ROOF["e"]                  # brackets below the east point
        for k in ("n3","k"):
            p = posts[k]
            m.beam((p[0],p[1],base),(x-.2,y,up(z)-.4),.09,TRUSS,4)


def carousel(m):
    x,y,r = DRUM
    n = 32 if m.detail else 14
    eave = T+3.75
    # Plain turntable and frame. The carved animals and painted panels are left out.
    m.column(x,y,T,5.5,.3,"8d5a4b",n,cap=BOARDS[1])
    m.column(x,y,T+.3,1.25,3.3,WOOD,10 if m.detail else 6)
    m.column(x,y,T+3.05,5.2,.16,WOOD,n if m.detail else 10)
    if m.detail:
        for i in range(12):
            a = i*tau/12
            m.column(x+4.6*cos(a),y+4.6*sin(a),T+.3,.045,2.75,metal("cfc9b4"),4)
            m.column(x+4.95*cos(a),y+4.95*sin(a),T+2.9,.09,.14,lit("ffd79a"),5)
    # Roll-down open grille.
    ring = circle(x,y,r,n)
    m.sides(ring,T+.1,ring,eave,clear_glass("d9dde2"))
    if m.detail:
        for i in range(96):
            a = i*tau/96
            m.box(x+r*cos(a),y+r*sin(a),T+.1,.05,.05,eave-T-.1,MESH,a,top=False,bottom=False)
    else:
        for i in range(28):
            a = i*tau/28
            m.box(x+r*cos(a),y+r*sin(a),T+.1,.05,.13,eave-T-.1,MESH,a,top=False,bottom=False)
    for z,h,out in ((T+.08,.12,.08),(eave,.3,.16)):
        outer = circle(x,y,r+out,n)
        inner = circle(x,y,r-.12,n)
        m.sides(outer,z,outer,z+h,STEEL)
        m.sides(inner[::-1],z,inner[::-1],z+h,STEEL)
        for i in range(n):
            j = (i+1)%n
            m.quad((*outer[i],z+h),(*outer[j],z+h),(*inner[j],z+h),(*inner[i],z+h),STEEL)
    for i in range(16 if m.detail else 0):
        a = i*tau/16
        m.box(x+(r+.1)*cos(a),y+(r+.1)*sin(a),T,.12,.12,eave-T,STEEL,a,bottom=False)
    # Empty sign frame above the entrance, and the blank door panel beside it.
    a = pi*.62
    sx,sy = x+(r+.1)*cos(a),y+(r+.1)*sin(a)
    m.box(sx,sy,eave+.42,4.4,.07,.5,metal("b9784f"),a-pi/2)
    if m.detail:
        for s in (-2,2):
            m.box(sx+s*sin(a),sy-s*cos(a),eave+.2,.08,.08,.95,STEEL,a)
    a = pi*.86
    m.box(x+(r+.28)*cos(a),y+(r+.28)*sin(a),T,1.7,.12,3.6,"e3e6e1",a-pi/2,bottom=False)
    m.light(x,y,T+2.6,11,"ffc47c")


def table(m, x, y, z, turn):
    m.column(x,y,z,.05,.72,RAIL,4)
    m.column(x,y,z+.72,.5,.05,"d8dad6",8)
    for i in range(3):
        a = turn+i*tau/3
        u,v = x+.85*cos(a),y+.85*sin(a)
        m.box(u,v,z+.42,.42,.44,.05,RAIL,a)
        m.box(u+.2*cos(a),v+.2*sin(a),z+.44,.05,.44,.4,RAIL,a)
        m.box(u,v,z,.08,.3,.42,RAIL,a,top=False,bottom=False)


def build(m):
    deck(m)
    boards(m)
    planter(m,NORTH,[((-21.8,6.9,G),(18.3,11.25,G))])
    planter(m,WEST,[((-38.3,-9.2,G),(-19.4,-10.75,G)),((-18.6,-10.7,T),(1.2,-5.25,T))])
    planter(m,SOUTH,[((8.2,-11.15,T),(23.7,-9.25,T))])
    pavilion(m)
    carousel(m)
    for x,y in SOUTH_LAMPS:
        lamp(m,x,y,pi/2)
    for x,y in NORTH_LAMPS:
        lamp(m,x,y,-pi/2+.12)
    railing(m,[(47,-22.65),(-51.1,-22.75),(-51,10.6),(-50.1,10.75),(-.3,16.65),(13.4,18.25),(40.1,21.45),(51.5,22.75)])
    for i,(x,y,z) in enumerate(TREES):
        m.tree(x,y,up(3.5),z-3.5,("honeylocust","oak","birch")[i%3])
    beds = [(-20.5,5),(-14.5,5.6),(-7,3.2),(-.5,3.6),(6.8,5.9),(15.6,8.9),(16.8,9.6),(-35.8,-11.4),(-31.8,-13.4),
            (-26.8,-13.2),(-18,-14.2),(-12.2,-14.6),(-5.4,-12.8),(-.6,-8.6),(.2,-7.2),(3.4,-14.8),(6.5,-13.6),(8,-15.6),
            (15.6,-14.5),(20.8,-15.2),(24.6,-12.6),(27,-14.6),(33.2,-15.6),(39.6,-15.5),(41,-15.2)]
    for i,(x,y) in enumerate(beds):
        if m.detail or i%3 == 0:
            shrub(m,x,y,up(3.4),.8+.28*(i*7%4)/3,("6f8a4c","8a7b4a","547a48")[i%3],7 if m.detail else 5)
    if m.detail:
        for i,(x,y) in enumerate([(-49,6.8),(-46.3,4.2),(-49.2,.4),(-49.4,-4),(-47.2,-6.8),(-49.2,-11),(-41.6,6.4),
                                  (-43.8,8),(-48.6,-15.6)]):
            table(m,x,y,G,i*.8)
        for i,(x,y) in enumerate([(27.6,1.8),(34.5,6.3),(39.5,7),(45.6,1.8)]):
            table(m,x,y,T,i*.7)
