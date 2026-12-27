"""Pier 97, Hudson River Park. A landscaped pier with a sunset deck, a raised
belvedere over a sloping lawn, a blue turf field and a playground.

Local x runs along the pier toward West 57th Street and y toward Pier 98's
north side. The deck outline is surveyed. The garden layout is an original
simplification, placed by eye and fitted to the published feature sizes.
"""
from math import atan2, ceil, cos, hypot, pi, sin
from art import along, circle, lit, metal, pavers, water
from details import boulder, shrub

G = 1.75                # main deck. The map's shore stands about 1.3 m above this origin
UP = G+1.9              # belvedere and west overlook
SHORE = 1.5             # the walk eases down to the map's esplanade

DECK = [(-101.5,-10.5),(102.3,-10.5),(102.3,24.8),(82.6,24.8),(82.6,26.7),(-98.6,26.7),(-101.5,23.8)]

PAVING = pavers("8b9196")
PALE = pavers("b6babb")
CONCRETE = "d5d4cd"
FASCIA = "aaa9a2"
SHADOW = water("28667f")
PILE = "6d6860"
FENDER = "343a3e"
WOOD = ("b98d66", "a97e5a")
SEAT = "b0906f"
BLACK = metal("2c3438")
STEEL = metal("c2c9cb")
SAIL = "2f4c6c"
SHELL = "dde2e2"
SLOT = "c3cbcd"
UNDER = metal("8a9397")
GRANITE = "565d62"
LAWN = "86b85a"
BED = "7b8a52"
NAVY = "2f5191"
SKY = "62b4dd"
TEAL = "4aa3a3"
WAVES = ("6fb7b0", "3b8f97", "8aa9a9")
PANEL = "7fd0bd"
SAND = "ead5a4"
ROCK = "8b8c88"
LEAVES = ("6f9850", "88a35a", "557f49", "a3a468", "9184a0")

PLACE = dict(name="Pier 97", at=[-73.99597,40.77217], angle=-28.6, group="park", order=20,
             anchor=[-20,8,6], view=[0,8,2,18.05,56,62], detail=100, area=DECK,
             clear=[DECK],
             pierCut=[[(-102.2,-11.6),(82.6,-11.6),(82.6,27.6),(-102.2,27.6)],
                      [(82.6,-11.6),(102.2,-11.6),(102.2,25),(82.6,25)]])


def slope(y):
    """The lawn is one plane between the promenade and the belvedere."""
    return G+.12+(UP-G-.12)*max(0,min(1,(y+1)/20.5))


def surface(m, ring, height, side, top, low=G-.02):
    """A solid on the deck with its own height at every corner."""
    import mapbox_earcut as earcut
    import numpy as np
    z = [height(*p) if callable(height) else height for p in ring]
    for i,(x,y) in enumerate(ring):
        j = (i+1)%len(ring)
        m.quad((x,y,low),(*ring[j],low),(*ring[j],z[j]),(x,y,z[i]),side)
    xy = np.array(ring,dtype=np.float64)
    for t in earcut.triangulate_float64(xy,np.array([len(ring)],dtype=np.uint32)).reshape(-1,3):
        m.tri(*[(*ring[i],z[i]) for i in t],top)


def rounded(x, y, w, d, r, n):
    return [(x+sx*(w/2-r)+r*cos(a+pi/2*i/n), y+sy*(d/2-r)+r*sin(a+pi/2*i/n))
            for sx,sy,a in ((1,1,0),(-1,1,pi/2),(-1,-1,pi),(1,-1,3*pi/2)) for i in range(n+1)]


def band(m, path, width, z, h, side, top=None):
    """A low wall or seat that follows a line, as mitred boxes."""
    for a,b in zip(path,path[1:]):
        m.box((a[0]+b[0])/2,(a[1]+b[1])/2,z,hypot(b[0]-a[0],b[1]-a[1])+width*.5,width,h,side,
              atan2(b[1]-a[1],b[0]-a[0]),top,bottom=False)


def boards(m, x0, x1, y0, y1, z, step=1.3):
    n = max(1,round((x1-x0)/step)) if m.detail else 1
    for i in range(n):
        a,b = x0+(x1-x0)*i/n, x0+(x1-x0)*(i+1)/n
        m.quad((a,y0,z),(b,y0,z),(b,y1,z),(a,y1,z),WOOD[i%2])


def railing(m, path, h=1.1, step=2.6, mesh=3):
    for a,b in zip(path,path[1:]):
        length,turn = hypot(b[0]-a[0],b[1]-a[1]), atan2(b[1]-a[1],b[0]-a[0])
        m.beam((*a[:2],a[2]+h),(*b[:2],b[2]+h),.05 if m.detail else .09,BLACK,4 if m.detail else 3)
        if m.detail:
            for i in range(mesh):
                k = h*(i+.6)/(mesh+.4)
                m.wire((*a[:2],a[2]+k),(*b[:2],b[2]+k),.015,"596268")
        n = max(1,ceil(length/(step if m.detail else step*5)))
        for i in range(n):
            m.box(*along(a,b,i/n),.08,.08,h,BLACK,turn,top=False,bottom=False)


def lamp(m, x, y, z=G, h=4.6, side=1):
    m.column(x,y,z,.08,h,BLACK,6 if m.detail else 3,.06,cap=False)
    m.box(x,y+side*.3,z+h-.2,.3,.75,.16,lit("ffe8c2"),top=BLACK)
    m.light(x,y+side*.4,z+h-.3,11,"ffcb90",True)


def substructure(m):
    # The fascia follows the entry walk down, so no lip crosses the gateway.
    rim = [(-101.5,-10.5,G),(86,-10.5,G),(102.3,-10.5,SHORE),(102.3,-2.4,SHORE)]
    rim += [(102.3,-2.4,G)]+[(*p,G) for p in DECK[2:]]
    for a,b in zip(rim,rim[1:]+rim[:1]):
        if a[:2]!=b[:2]:
            m.quad((*a[:2],G-.6),(*b[:2],G-.6),b,a,FASCIA)
    m.tri((86,-2.4,G),(102.3,-2.4,SHORE),(102.3,-2.4,G),CONCRETE)
    m.cap(DECK[::-1],G-.6,PILE)
    inner = [(-100.4,-9.5),(102,-9.5),(102,23.8),(81.6,23.8),(81.6,25.7),(-98.2,25.7),(-100.4,23.4)]
    m.sides(inner,-.7,inner,G-.55,SHADOW)
    # The entry walk slopes to the shore. The rest of the deck stays level.
    m.cap([(-101.5,-10.5),(86,-10.5),(86,-2.4),(102.3,-2.4)]+DECK[2:],G,PAVING)
    m.quad((86,-10.5,G),(102.3,-10.5,SHORE),(102.3,-2.4,SHORE),(86,-2.4,G),PAVING)
    m.quad((102.3,-10.5,SHORE),(104.2,-10.5,SHORE-.2),(104.2,-2.4,SHORE-.2),(102.3,-2.4,SHORE),PAVING)
    for i in range(30 if m.detail else 10):
        x = -98+(6.7 if m.detail else 20.1)*i
        for y in (-10.1,26.2 if x<82 else 24.3):
            m.column(x,y,-1,.3,G+.45,PILE,6 if m.detail else 4,cap=False)
    # Timber wale and berthing fenders on the open south side.
    m.box(-9.5,-10.75,G-.5,183,.3,.3,"8a7760",bottom=False)
    for i in range(9):
        m.box(-81+8.6*i,-11.35,-.5,2.6,1,1.25,FENDER,bottom=False)


def paving(m):
    # Pale facets break up the dark promenade.
    z = G+.035
    for ring in ([(-99.5,-8.5),(-66,-8.5),(-62,-6.3),(-86,-5.2),(-96.5,-6.2)],
                 [(-60,-3),(-45,-4.2),(-41,-2.2),(-52,2.2),(-58,.5)],
                 [(-34,-3.2),(-28,-8.6),(-46,-8.6)],
                 [(-22,-4),(-4,-3.4),(4,-3.2),(-5,-8.6),(-17,-8.6)],
                 [(13.5,-2.5),(24.5,-3.4),(17,-6.4),(7,-5.6)],
                 [(33,-4.2),(55,-3),(59,-8.6),(27,-8.6)],
                 [(66,-3.4),(82,-3.2),(85,-8.6),(72,-8.6)],
                 [(-82,14),(-74,15.8),(-71,12.6),(-80,12.8)]):
        area = sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(ring,ring[1:]+ring[:1]))
        m.cap(ring if area>0 else ring[::-1],z,PALE)


BEDS = [
    [(-98,20.5),(-97.5,16.5),(-93.5,13.6),(-84.5,18),(-84,19.6),(-90,21.2),(-96.5,21.5)],
    [(-83,9),(-66.5,3),(-66.6,4.8),(-70,8.8),(-75,11.5),(-78.5,11.4)],
    [(-70.5,-1.2),(-58.5,-4.8),(-59,-2.6),(-62,0),(-66.5,.4)],
    [(-26.5,-.9),(-20,-1.9),(-13,-1.8),(-10.5,-.2),(-12.5,1.6),(-17.5,2.5),(-23.5,1)],
    [(-6.5,-1.4),(-4.5,-2),(.5,-1.2),(2.2,.6),(2,4),(-.5,4)],
    [(6.2,.2),(8.5,-2),(12.4,-2.1),(12.8,-1),(8.2,4),(6.4,4.2)],
    [(14.8,7.4),(22.3,10.2),(22.3,26),(18.2,26),(17.2,23.2),(18.2,16.5)],
    [(14,3.6),(16,2),(25,-2.4),(31.5,-2.4),(35,.8),(26,.8),(22.6,2.6),(22.4,7.4)],
    [(38,-2.4),(52,-1.7),(54.4,.8),(40.4,.8)],
    [(56.4,-1.6),(64,-2.4),(67.4,-.6),(66.4,2),(63.4,2),(60,.8),(58,.8)],
    [(22.4,24.6),(64.2,24.6),(64.2,6),(67,5),(66.8,9),(68.2,12),(65.8,18),(68.4,23),(74,25.1),
     (82.3,25),(82.3,26),(22.4,26)],
    [(75,-.4),(78,-2.3),(101.8,-2.3),(101.8,12),(99.4,12),(98.4,6),(93,1.6),(86,-.2),(77.6,1)],
    [(99.4,12),(101.8,12),(101.8,24.4),(99.6,24.4)],
]
# Trees by eye: x, y, height, species, and the ground they stand on.
TREES = [
    (-94,18.5,5.6,"honeylocust",0),(-88.5,18.2,5,"serviceberry",0),(-76,8.6,5.8,"honeylocust",0),
    (-70.5,6.2,5,"birch",0),(-63.5,-1.6,4.8,"serviceberry",0),(-65.5,16.5,5,"birch",0),
    (-62,10.5,4.8,"serviceberry",0),(-54.4,14,5.6,"maple",1),(-48,14.5,5.8,"honeylocust",1),
    (-24.5,15,6,"honeylocust",1),(-19,11,5.8,"honeylocust",1),(-22,6.6,5.6,"honeylocust",1),
    (-9.5,7.2,5,"serviceberry",0),(-18,.4,5.4,"honeylocust",0),(-.5,1.6,4.8,"serviceberry",0),
    (8.6,.2,4.8,"serviceberry",0),(5,21,5.2,"birch",2),(-3,20.8,4.8,"serviceberry",2),
    (19.8,20.5,5.8,"maple",0),(19.8,13.5,5.4,"maple",0),(24.5,.2,5.2,"birch",0),(47,-.6,5.2,"maple",0),
    (26,25.3,6.4,"maple",0),(34,25.3,6.6,"maple",0),(42,25.3,6.4,"maple",0),(50,25.3,6.6,"maple",0),
    (58,25.3,6.4,"maple",0),(65.4,21.5,5.6,"maple",0),(65.5,10,5.2,"serviceberry",0),
    (62,-.6,5,"birch",0),(82,-1,5.6,"honeylocust",0),(90.5,-.6,5.8,"honeylocust",0),
    (98.6,.8,6,"honeylocust",0),(100.7,9.5,5.6,"birch",0),(100.7,19,5.4,"serviceberry",0),
]


def inside(ring, x, y):
    hit = False
    for (a,b),(c,d) in zip(ring,ring[1:]+ring[:1]):
        if (b>y)!=(d>y) and x<(c-a)*(y-b)/(d-b)+a:
            hit = not hit
    return hit


def plants(m, ring, height, step=2.75):
    """Clumps on a staggered grid, kept clear of the bed edge."""
    if not m.detail:
        return
    xs,ys = zip(*ring)
    row = 0
    y = min(ys)+.6
    while y<max(ys):
        x = min(xs)+.6+(row%2)*step/2
        k = row
        while x<max(xs):
            u,v = x+.45*sin(x*3+y), y+.35*cos(x+y*4)
            if all(inside(ring,u+a,v+b) for a,b in ((.45,0),(-.45,0),(0,.45),(0,-.45))):
                k += 1
                shrub(m,u,v,height(u,v)-.06 if callable(height) else height-.06,
                      .52+.15*(k*7%4),LEAVES[(k*3+row)%5],5)
            x += step
        y += step*.72
        row += 1


def garden(m):
    for ring in BEDS:
        m.prism(ring,G-.05,G+.34,CONCRETE,cap=BED)
        plants(m,ring,G+.34)
    for x,y,h,kind,ground in TREES:
        m.tree(x,y,(G+.3,slope(y),G+1.1)[ground],h,kind)


def sunset(m):
    # Timber floor at the river end inside a low, two-tier concrete seat.
    ring = [(-95,2.8),(-85.5,.2),(-82,-3),(-70.5,-3),(-66,1.6),(-83.5,8.4),(-93.4,13.2),(-95,14.2)]
    m.prism(ring,G-.02,G+.07,WOOD[1],cap=WOOD[0])
    edge = [(-95.4,14.6),(-95.4,2.5),(-85.8,-.3),(-82.2,-3.5),(-70.6,-3.5)]
    band(m,edge,.7,G,.46,CONCRETE)
    if m.detail:
        outer = [(-96.1,14.4),(-96.1,2),(-86.1,-.95),(-82.5,-4.15),(-70.6,-4.15)]
        band(m,outer,.6,G,.22,CONCRETE)
        for i in range(17):
            x = -93.4+1.6*i
            hits = []
            for (a,b),(c,d) in zip(ring,ring[1:]+ring[:1]):
                if min(a,c)<=x<max(a,c):
                    hits.append(b+(d-b)*(x-a)/(c-a))
            if len(hits)==2:
                lo,hi = min(hits)+.1,max(hits)-.1
                m.quad((x-.05,lo,G+.1),(x+.05,lo,G+.1),(x+.05,hi,G+.1),(x-.05,hi,G+.1),"876347")
        for x,y in ((-90.5,7),(-87.5,5),(-84.5,4),(-82.6,1.4),(-79,4)):
            m.column(x,y,G+.07,.05,.68,BLACK,4,cap=False)
            m.column(x,y,G+.75,.38,.04,"d35b46",8)
            for s in (-1,1):
                m.box(x+s*.8,y+s*.2,G+.07,.42,.42,.44,"d35b46",bottom=False)
                m.box(x+s*1,y+s*.25,G+.5,.06,.42,.42,"d35b46",bottom=False)
        for i in range(7):
            x,y,a = ((-93.3,9.5-1.8*i,0) if i<3 else (-80.5+2.1*(i-3),-1.6,pi/2))
            c,s = cos(a),sin(a)
            m.box(x,y,G+.32,1.5,.62,.09,SEAT,a)
            m.quad(*[(x+u*c-v*s,y+u*s+v*c,z) for u,v,z in
                     ((.7,-.31,G+.4),(1.25,-.31,G+.95),(1.25,.31,G+.95),(.7,.31,G+.4))][::-1],SEAT)


LAWN_RING = [(-51,6),(-43.2,-1),(-38.8,-1),(-12.5,6.4),(-8.6,9.6),(-21,21.4),(-30,20),(-38,21.4),(-51,19.6)]


def belvedere(m):
    """The raised north side, its lawn, planted slopes and the granite slide."""
    terrace = [(-57,19.6),(-51,19.6),(-38,21.4),(-30,20),(-21,21.4),(-15.5,19.2),(-11.5,22.6),
               (4,23),(4,26.3),(-57,26.3)]
    surface(m,terrace,UP,CONCRETE,PAVING)
    surface(m,LAWN_RING,lambda x,y:slope(y),CONCRETE,LAWN)
    band(m,[(-51,6),(-43.2,-1),(-38.8,-1),(-12.5,6.4)],.45,G,.42,CONCRETE)
    west = [(-54.2,3.2),(-51,6),(-51,19.6),(-57,19.6),(-55.8,11)]
    east = [(-12.5,6.4),(-5,5.4),(-2.4,8),(-8.2,12.4),(-15.5,19.2),(-21,21.4),(-8.6,9.6)]
    for ring in (west,east):
        surface(m,ring,lambda x,y:slope(y)+.2,CONCRETE,BED)
        plants(m,ring,lambda x,y:slope(y)+.2)
    # Ramp round the east garden, from the belvedere down to the plaza.
    a = [(4,26.3),(11,26),(16.2,22.4),(17.2,16.6),(14.2,7.6)]
    b = [(4,23),(9.6,22.8),(13,20.2),(14,16.4),(11.4,9)]
    drop = [UP,UP-.45,UP-.95,UP-1.4,G+.03]
    for i in range(4):
        p,q,r,s = b[i],a[i],a[i+1],b[i+1]
        m.quad((*p,drop[i]),(*s,drop[i+1]),(*r,drop[i+1]),(*q,drop[i]),PALE)
        m.quad((*r,G),(*q,G),(*q,drop[i]),(*r,drop[i+1]),CONCRETE)
        m.quad((*p,G),(*s,G),(*s,drop[i+1]),(*p,drop[i]),CONCRETE)
    railing(m,[(*p,z) for p,z in zip(a,drop)])
    bed = [(-11.5,22.6),(-6.5,19.4),(4,20),(9.6,19),(12.4,13.6),(14,16.4),(13,20.2),(9.6,22.8),(4,23)]
    level = dict(zip(bed,(UP+.05,G+.4,G+.4,G+.4,G+.35,UP-1.35,UP-.9,UP-.4,UP+.05)))
    surface(m,bed,lambda x,y:level[x,y],CONCRETE,BED)
    plants(m,bed,lambda x,y:G+.45+max(0,(y-19.6)*.45))
    # Broad timber steps between the belvedere and the lower canopy.
    turn = atan2(-7,7.4)
    for i in range(4):
        t = 1+2.3*i
        m.box(-13+t*cos(turn),20.4+t*sin(turn),G-.02,2.3,6.4,(UP-G)*(1-(i+.35)/4.2),SEAT,turn,WOOD[i%2],bottom=False)
    # West overlook, the bridge that joins it and steps to the plaza.
    west = [(-81,23.4),(-77.5,22),(-71,19.4),(-67.5,20.8),(-67.5,23.4),(-57,23.4),(-57,26.3),(-81,26.3)]
    surface(m,west,UP,CONCRETE,WOOD[0])
    if m.detail:
        for i in range(17):
            x = -79.5+1.35*i
            m.quad((x,23.5,UP+.03),(x+.1,23.5,UP+.03),(x+.1,26.2,UP+.03),(x,26.2,UP+.03),"876347")
    for i in range(5):
        m.box(-81.3-.65*i,24.9,G-.02,.65,2.8,(UP-G)*(1-(i+1)/6),CONCRETE,bottom=False)
    # Polished granite slide, set in the planted hollow.
    path = [(-67.6,22.1,UP),(-66.2,22,UP-.12),(-64.6,21.7,UP-.8),(-63,21.1,G+.55),(-61.4,20.2,G+.2),(-60.2,19.3,G+.12)]
    for p,q in zip(path,path[1:]):
        turn = atan2(q[1]-p[1],q[0]-p[0])
        def at(c,s,z): return c[0]-sin(turn)*s,c[1]+cos(turn)*s,z
        m.quad(at(p,-1,p[2]+.03),at(q,-1,q[2]+.03),at(q,1,q[2]+.03),at(p,1,p[2]+.03),"737a7f")
        for s in (-1,1):
            for e,flip in ((s*1.28,s>0),(s*.98,s<0)):
                f = (at(p,e,G),at(q,e,G),at(q,e,q[2]+.55),at(p,e,p[2]+.55))
                m.quad(*(f[::-1] if flip else f),GRANITE)
            f = (at(p,s*1.28,p[2]+.55),at(q,s*1.28,q[2]+.55),at(q,s*.98,q[2]+.55),at(p,s*.98,p[2]+.55))
            m.quad(*(f if s<0 else f[::-1]),GRANITE)
    walk = [(-61.5,19.2),(-59.6,14.5),(-58.2,8),(-56.6,3),(-54.4,3),(-55.9,8.5),(-57,14.5),(-57.2,19.6),(-59.2,20.6)]
    m.cap(walk,G+.045,"cdbb98")
    hollow = [(-70.6,19.2),(-66,13),(-59.4,6.2),(-58.8,8.2),(-60.2,14.5),(-62.4,18.8),(-65.6,20.2),(-67.5,20.7)]
    m.prism(hollow,G-.05,G+.4,CONCRETE,cap=BED)
    plants(m,hollow,G+.4)
    railing(m,[(-81,23.5,UP),(-77.5,22.1,UP),(-71,19.5,UP),(-67.6,20.9,UP)])
    railing(m,[(-67.4,23.5,UP),(-57.1,23.5,UP),(-57.1,19.7,UP)])
    railing(m,[(-81,26.2,UP),(-37.6,26.2,UP)])
    lounge(m)
    canopy(m,[(-37,26),(-31.5,25.6),(-25.5,26.1),(-19.5,25.6),(-12.6,25)],
           [(-35,22),(-30.8,20.2),(-25,20.6),(-19,21),(-14.5,22.6)],UP)
    canopy(m,[(-5.4,15.6),(0,18.2),(4.6,18.8),(8.6,17.6),(11.4,12.8),(11.5,7.8)],
           [(-4.6,13.6),(-.4,12.4),(3.4,12),(6,12.2),(7.6,9.8),(10.2,7.2)],G)


def lounge(m):
    """Slatted seat wall. The tall back shelters the terrace from the north."""
    n = 13 if m.detail else 3
    x0,x1 = -37.4,3.4
    profile = [(26.3,1.5),(25.95,1.5),(25.45,.52),(24.75,.42),(24.7,0)]
    for i in range(n):
        a,b = x0+(x1-x0)*i/n, x0+(x1-x0)*(i+1)/n
        for (y,z),(v,w) in zip(profile,profile[1:]):
            m.quad((b,y,UP+z),(a,y,UP+z),(a,v,UP+w),(b,v,UP+w),SEAT)
        if m.detail:
            for t in (.3,.6):
                y,z = 25.95-.5*t,1.5-.98*t
                m.quad((b,y,UP+z+.02),(a,y,UP+z+.02),(a,y-.03,UP+z-.05),(b,y-.03,UP+z-.05),"826850")
            if i%2:
                m.box((a+b)/2,24.1,UP,1.9,1.1,.4,SEAT,top=WOOD[0],bottom=False)
            m.prism([(a-.05,24.6),(a+.05,24.6),(a+.05,26),(a-.05,26)],UP,UP+.72,BLACK)
    m.quad((x1,26.3,UP),(x0,26.3,UP),(x0,26.3,UP+1.5),(x1,26.3,UP+1.5),FASCIA)
    for x,s in ((x0,-1),(x1,1)):
        pts = [(x,y,UP+z) for y,z in profile]+[(x,26.3,UP)]
        for i in range(1,5):
            m.tri(*((pts[0],pts[i],pts[i+1]) if s<0 else (pts[0],pts[i+1],pts[i])),BLACK)


def canopy(m, back, front, z):
    """Folded perforated plates on dark tapered legs. Ridges alternate sides."""
    hi,lo = 4.5,3.15
    B = [(*p,z+(hi if i%2==0 else lo+.25)) for i,p in enumerate(back)]
    F = [(*p,z+(lo if i%2==0 else hi-.35)) for i,p in enumerate(front)]
    def plate(a,b,c):
        m.tri(a,b,c,SHELL)
        if m.detail:
            # Darker bands suggest the perforation at map scale.
            for t in (.34,.66):
                p,q,u,v = along(a,b,t),along(a,b,t+.07),along(a,c,t+.07),along(a,c,t)
                m.quad(*[(x,y,h+.025) for x,y,h in (p,q,u,v)],SLOT)
        m.tri(*[(x,y,h-.12) for x,y,h in (c,b,a)],UNDER)
    for i in range(len(B)-1):
        a,b,c,d = F[i],F[i+1],B[i+1],B[i]
        if i%2:
            plate(a,b,c); plate(a,c,d)
        else:
            plate(a,b,d); plate(b,c,d)
    rim = F+B[::-1]
    for a,b in zip(rim,rim[1:]+rim[:1]):
        m.quad((*a[:2],a[2]-.16),(*b[:2],b[2]-.16),b,a,UNDER)
    for i in range(len(B)):
        for row,other in ((B,F),(F,B)):
            if (row is B)==(i%2==1) and 0<i<len(B)-1:
                continue
            p = along(row[i],other[i],.16)
            foot = along(row[i],other[i],.24)
            m.beam((*foot[:2],z),(p[0],p[1],p[2]-.12),.1,BLACK,4,.19)
        if m.detail:
            m.beam((*B[i][:2],B[i][2]-.2),(*F[i][:2],F[i][2]-.2),.09,BLACK,4)
    # Soft light under the roof after dark.
    for i in range(0,len(B)-1,2):
        x,y,_ = along(along(F[i],F[i+1],.5),along(B[i],B[i+1],.5),.5)
        m.light(x,y,z+2.8,5.5,"ffd9a6")


def field(m):
    # Published length of the turf is 120 ft, or 36.6 m, inside a pale margin.
    x,y = 43.3,12.7
    n = 5 if m.detail else 2
    m.prism(rounded(x,y,40.8,23.2,2.8,n),G-.02,G+.5,CONCRETE,cap=False)
    m.cap(rounded(x,y,40.8,23.2,2.8,n),G+.05,SKY)
    outer,inner = rounded(x,y,40.8,23.2,2.8,n),rounded(x,y,40.2,22.6,2.5,n)
    for a,b,c,d in zip(outer,outer[1:]+outer[:1],inner[1:]+inner[:1],inner):
        m.quad((*a,G+.5),(*b,G+.5),(*c,G+.5),(*d,G+.5),CONCRETE)
        m.quad((*c,G),(*d,G),(*d,G+.5),(*c,G+.5),CONCRETE)
    m.cap(rounded(x,y,36.6,18.8,1.4,n),G+.1,NAVY)
    # A plain halfway line and circle stand in for the park's painted emblem.
    ring,hole = circle(x,y,3.6,24 if m.detail else 12),circle(x,y,2.9,24 if m.detail else 12)
    m.cap(ring,G+.15,SKY,[hole[::-1]])
    for s in (-1,1):
        m.box(x,y+s*6.5,G+.11,.7,5.8,.04,SKY,bottom=False)
    # Fence, taller netting on the river side and four floodlight masts.
    x0,x1,y0,y1 = 22.8,63.8,1,24.4
    for path in ([(34,y0),(x0,y0),(x0,7.4)],[(x0,10.2),(x0,y1),(x1,y1),(x1,y0),(56.5,y0)],[(52.8,y0),(38,y0)]):
        railing(m,[(*p,G+.3) for p in path],2.1,3.4,4)
    for i in range(6 if m.detail else 3):
        px = 24+(7.7 if m.detail else 19.2)*i
        m.beam((px,25.9,G),(px,25.9,G+6.4),.07,BLACK,4)
    for h in ((1.5,2.8,4,5.2,6.3) if m.detail else (6.3,)):
        m.wire((24,25.9,G+h),(62.5,25.9,G+h),.012,"545d62")
    for px in (32,54.5):
        for py,s in ((.7,1),(25,-1)):
            m.column(px,py,G,.13,9,BLACK,6 if m.detail else 4,.08)
            for k in (-.45,.45):
                m.box(px+k,py+s*.35,G+8.75,.6,.6,.3,lit("f1f4ff"),top=BLACK)
            m.light(px,py+s*3.4,G+7.6,15,"d4e2ff",False)
    if m.detail:
        for i in range(5):
            m.box(29+7*i,23.7,G+.5,4.2,.45,.09,SEAT)
        m.box(46,1.5,G+.5,11,.45,.09,SEAT)


def sail(m, x, y, z, r, turn):
    """One mast, three arms and a stretched triangular shade."""
    m.column(x,y,z,.15,3.6,BLACK,7 if m.detail else 4)
    tips = [(x+r*cos(turn+2.094*i),y+r*sin(turn+2.094*i),z+(4.9 if i==0 else 3.6)) for i in range(3)]
    for p in tips:
        m.beam((x,y,z+3.3),p,.1,BLACK,5 if m.detail else 3)
    n = 4 if m.detail else 1
    mid = (x,y,z+3.95)
    for a,b in zip(tips,tips[1:]+tips[:1]):
        def rim(t):
            p,k = along(a,b,t),.8*t*(1-t)
            return along(p,mid,k)
        for i in range(n):
            p,q = rim(i/n),rim((i+1)/n)
            m.tri(mid,p,q,SAIL)
            m.tri(*[(u,v,w-.04) for u,v,w in (q,p,mid)],"263c55")


def playground(m):
    floor = [(66.8,18),(67.6,14.5),(69.6,12),(68,9),(68.2,5.4),(74,3.4),(77.6,1.4),(86,.2),(92.6,2),
             (98,6.4),(99,12),(99.2,24),(84,23.7),(74.4,24.8),(69.2,22.6)]
    m.prism(floor,G-.02,G+.05,CONCRETE,cap=TEAL)
    for i,(x,y,rx,ry,a) in enumerate(((73,6.9,3.7,2.1,.2),(92.6,18.6,4.6,2.4,-.1),(81.6,3.6,3.9,1.5,-.1),
                                      (76.4,21.4,4.4,1.8,.1),(87,12.6,3,1.7,.5))):
        for k,s in enumerate((1,.6) if m.detail else (1,)):
            ring = [(x+rx*s*cos(t)*cos(a)-ry*s*sin(t)*sin(a),y+rx*s*cos(t)*sin(a)+ry*s*sin(t)*cos(a))
                    for t in [2*pi*j/(16 if m.detail else 8) for j in range(16 if m.detail else 8)]]
            m.cap(ring,G+.09+.035*k,WAVES[(i+k)%3])
    m.cap([(67.4,17.6),(68.2,14.8),(70.6,12.9),(74.6,13.4),(75.6,16.6),(73.6,18.4),(70.6,18)],G+.12,SAND)
    # Splash pad within a curved seat.
    n = 20 if m.detail else 10
    m.column(94,8.4,G,4.3,.1,CONCRETE,n,cap="c9cfcd")
    arc = [(94+4.5*cos(t),8.4+4.5*sin(t)) for t in [-1.7+2.7*i/(8 if m.detail else 4) for i in range(9 if m.detail else 5)]]
    band(m,arc,.45,G,.5,CONCRETE)
    # Raised play deck and two shade sails.
    m.column(81,17.6,G,3.1,1.45,"748d9c",16 if m.detail else 8,cap=TEAL)
    sail(m,81,17.6,G+1.45,4,.5)
    sail(m,71.4,15.8,G,4.2,2.2)
    for s in (-1,1):
        m.quad((83.8,18.2+s*.5+.5,G+1.45),(83.8,18.2+s*.5-.5,G+1.45),(86.6,18.2+s*.5-.5,G+.3),(86.6,18.2+s*.5+.5,G+.3),STEEL)
    climber(m)
    ship(m)
    if m.detail:
        ring = [(81+3*cos(t),17.6+3*sin(t),G+1.45) for t in [.5+5.4*i/9 for i in range(10)]]
        railing(m,ring,1,2.4,2)
        m.box(79.6,19,G+1.45,1.7,.14,1.7,PANEL,.4)
        # Sand table, water pump and climbing stones.
        m.box(73.8,12.5,G+.75,2.4,1.7,.14,"8b7b6b",.2)
        for u,v in ((-1,-.6),(1,-.6),(1,.6),(-1,.6)):
            m.box(73.8+u,12.5+v,G,.16,.16,.76,"8b7b6b",bottom=False)
        m.column(75.7,12.4,G,.18,1.4,STEEL,6)
        for i,(x,y,r) in enumerate(((69.4,11.5,1),(68.3,10.4,.8),(70,4.4,1),(71.8,4,.8),(81.6,24,1),(83.4,24.1,.8),
                                    (98.4,13.2,.9),(89.4,2,.9))):
            boulder(m,x,y,G,r,r*.75,.75*r,i,ROCK,"a2a39d")
        for x,y in ((91,19),(94.4,18),(77,21.6)):
            m.column(x,y,G,.07,.7,STEEL,5)
            m.box(x,y,G+.65,1.7,.24,.12,"62b24d",x)
    railing(m,[(74.2,2.9,G),(77.6,1,G),(86,-.2,G),(93,1.6,G),(98.6,6,G),(99.5,12,G),(99.5,24.2,G)],1.1,2.6,2)


def climber(m):
    """A 26 ft tower of net and panels with a steel tube slide."""
    x,y = 83.2,6.6
    levels = [(1.1,.05,0),(1.5,1.5,.5),(2.75,3.1,0),(2.5,4.7,.5),(1.35,5.9,0),(1.15,6.7,.5),(.25,7.9,0)]
    rings = [[(x+r*cos(pi/3*(i+p)),y+r*sin(pi/3*(i+p)),G+z) for i in range(6)] for r,z,p in levels]
    for j,(a,b) in enumerate(zip(rings,rings[1:])):
        shift = 1 if levels[j][2] else 0
        for i in range(6):
            k = (i+1)%6
            p,q = b[(i+shift)%6],b[(i+shift-1)%6]
            tint = lambda t: PANEL if j>=4 or (j and t%3==0) else "59666c"
            m.tri(a[i],a[k],p,tint(i+j))
            m.tri(a[i],p,q,tint(i*2+j+1))
            if m.detail:
                m.wire(a[i],p,.05,"dce5e5")
                m.wire(a[i],q,.05,"dce5e5")
    if m.detail:
        for ring in rings[1:6]:
            for p in ring:
                m.ellipsoid(*p,.16,.16,.16,"23292d",5,3)
    for i in range(3):
        t = 2.1*i+.4
        m.beam((x+2.9*cos(t),y+2.9*sin(t),G),(x+2.5*cos(t),y+2.5*sin(t),G+3.6),.09,STEEL,4)
    tube = [(x+1.6,y+.2,G+5.3),(x+3.2,y-.4,G+4.7),(x+4.8,y-1.4,G+3.8),(x+5.7,y-2.7,G+2.9),
            (x+5.2,y-4,G+1.9),(x+3.8,y-4.5,G+.95),(x+2.4,y-4.4,G+.45)]
    run = tube if m.detail else tube[::2]
    for a,b in zip(run,run[1:]):
        # Overlap the sections so the bend stays closed.
        m.beam(along(a,b,-.07),along(a,b,1.07),.45,STEEL,8 if m.detail else 5)
    for i in (2,4):
        m.beam((tube[i][0],tube[i][1],G),tube[i],.06,STEEL,4)


def ship(m):
    """Half-buried timber hull around a small planted island."""
    x,y = 77.2,10.4
    m.prism([(74.4,10.2),(76,8.8),(79.4,8.8),(79.4,12),(76.4,12)],G,G+.22,CONCRETE,cap=BED)
    keel = [(x-2.6,y),(x-1.2,y+1),(x+.6,y+1.35),(x+2,y+1.3)]
    for i,(a,b) in enumerate(zip(keel,keel[1:])):
        h,k = (1.75,1.3,1.15,1.4)[i:i+2]
        for flip in (False,True):
            e = .07 if flip else -.07
            f = ((a[0],a[1]+e,G),(b[0],b[1]+e,G),(b[0],b[1]+e*4,G+k),(a[0],a[1]+e*4,G+h))
            m.quad(*(f[::-1] if flip else f),SEAT)
    if m.detail:
        ring = [(x+2,y+.2+.75*cos(t),G+1.35+.75*sin(t)) for t in [2*pi*i/10 for i in range(10)]]
        m.rail(ring,.06,"8d7458",4,True)
        for i in range(0,5):
            m.beam(ring[i],ring[i+5],.03,"8d7458",3)
        m.column(x-.4,y-.5,G+.2,.75,1.9,"4f7a45",7,.05)


def edges_and_lights(m):
    railing(m,[(86,-10.3,G),(-101.3,-10.3,G),(-101.3,23.7,G),(-98.5,26.5,G),(-81,26.5,G)])
    railing(m,[(86,-10.3,G),(102.2,-10.3,SHORE)])
    railing(m,[(4,26.5,G),(82.4,26.5,G),(82.4,24.7,G),(102.1,24.7,G)])
    for i in range(14):
        x = -45+9.3*i
        if m.detail:
            for s in (-1,1):
                m.box(x+s,-7.5,G,.1,.6,.42,BLACK,bottom=False)
            m.box(x,-7.5,G+.42,2.7,.62,.1,SEAT)
            m.box(x,-7.82,G+.52,2.7,.08,.42,SEAT,bottom=False)
        else:
            m.box(x,-7.5,G+.3,2.7,.6,.25,SEAT,bottom=False)
    for i in range(11):
        lamp(m,-92+17.2*i,-9.2)
    for x,y,z in ((-98.6,10,G),(-79,18.5,G),(-66,9.8,G),(-53,4.6,G),(4,6,G),(17.5,5,G),
                  (-60,24,UP),(-8,24.2,UP),(69.4,24,G),(88,21.6,G),(97.6,16,G),(72,2.6,G)):
        lamp(m,x,y,z)


def build(m):
    substructure(m)
    paving(m)
    garden(m)
    sunset(m)
    belvedere(m)
    field(m)
    playground(m)
    edges_and_lights(m)
