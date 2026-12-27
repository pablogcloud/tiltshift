"""Pier 66a. The restored Baltimore and Ohio Railroad float transfer bridge.

Three timber Howe trusses carry two track bays from a plank apron at the
bulkhead out over the Hudson. Local x runs from the river to the shore, y
toward Pier 66. Heights are above the river. The map's shore is flatter than
the real one, so the deck sits a little low to meet it.
"""
from math import atan2, hypot, pi
from art import lit, metal

G = 1.15                    # apron, bays and side walks
WEST, EAST = -40.7, -10.5   # ends of the trusses
PANELS = 14
STEP = (EAST-WEST-1.6)/PANELS
RISE = 3.9                  # deck to the top of the upper chord
TRUSSES = (5.1, .4, -4.3)
BAYS = (2.75, -1.95)
WIDE = .96                  # thickness of one truss

PLANK = ("a49a8c", "978c7e", "ada395")
WORN = ("6f5f54", "66574d")
CHORD = "67594e"
TOP = "83776b"
POST = "74655a"
BRACE = ("a8947d", "978370")
COUNTER = "7f6d5e"
PILE = "4b433c"
FASCIA = "6d6257"
IRON = metal("4a4644")
RAIL = metal("6f5a50")
STEEL = metal("a9aeac")
PIPE = "c3c8c7"

SOUTH = [(-56.3,-11), (-25.5,-10.6), (EAST,-9.35)]
APRON = [(EAST,-9.35), (1.95,-8.3), (-1.7,8.4), (EAST,8.4)]
CUT = [(-55.1,-11.5), (2.3,-8.8), (-1.5,8.9), (-55.1,8.9)]

PLACE = dict(name="Pier 66a Float Bridge", at=[-74.0085118,40.7519487], angle=-28.75,
             group="attraction", order=60, anchor=[-25,.4,6], view=[-25,-1,1.5,19.45,61,58],
             detail=90, area=[(-56.3,-11),(-25.5,-10.6),(1.95,-8.3),(-1.7,8.4),(-81.6,8.4),
                              (-81.6,5.8),(-56.3,5.8)],
             clear=[CUT], pierCut=[CUT, [(-82,4.7),(-55.1,4.7),(-55.1,8.9),(-82,8.9)]])


def mix(a, b, t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def flat(m, x0, x1, y0, y1, z, tint):
    m.quad((x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z),tint)


def planks(m, a, b, c, d, z, step, tints):
    """Boards laid across a deck from edge a-d to edge b-c."""
    n = max(1,round(hypot(b[0]-a[0],b[1]-a[1])/step)) if m.detail else 1
    for i in range(n):
        p,q = i/n,(i+1)/n
        m.quad((*mix(a,b,p),z),(*mix(a,b,q),z),(*mix(d,c,q),z),(*mix(d,c,p),z),tints[i*7%5%len(tints)])


def stick(m, x0, z0, x1, z1, y, wide, deep, tint):
    """A squared timber leaning in the plane of a truss."""
    n = hypot(x1-x0,z1-z0)
    u,v = -(z1-z0)/n*deep/2,(x1-x0)/n*deep/2
    if v<0:
        u,v = -u,-v
    s,t = y-wide/2,y+wide/2
    lo,hi = ((x0-u,z0-v),(x1-u,z1-v)),((x0+u,z0+v),(x1+u,z1+v))
    if x1<x0:
        lo,hi = lo[::-1],hi[::-1]
    (a,b),(c,d) = lo,hi
    p = lambda q,w: (q[0],w,q[1])
    m.quad(p(a,s),p(b,s),p(d,s),p(c,s),tint)
    m.quad(p(b,t),p(a,t),p(c,t),p(d,t),tint)
    m.quad(p(c,s),p(d,s),p(d,t),p(c,t),tint)
    m.quad(p(a,t),p(b,t),p(b,s),p(a,s),tint)


def truss(m, y):
    mid = (WEST+EAST)/2
    low,high = G+.5,G+RISE-.48
    m.box(mid,y,G-.45,EAST-WEST,WIDE,.95,CHORD)
    m.box(mid,y,high,EAST-WEST+.5,WIDE+.06,.48,TOP)
    for x in (WEST+.42,EAST-.42):
        if m.detail:
            for s in (-.32,0,.32):
                m.box(x,y+s,low,.78,.28,high-low,POST,top=False,bottom=False)
        else:
            m.box(x,y,low,.78,WIDE,high-low,POST,top=False,bottom=False)
    for i in range(PANELS):
        a = WEST+.8+STEP*i
        b = a+STEP
        # Main braces lean up toward midspan, counters cross between them.
        foot,head = (a,b) if i<PANELS/2 else (b,a)
        d = .14 if head>foot else -.14
        if m.detail:
            for s in (-.33,.33):
                stick(m,foot+d,low,head-d,high,y+s,.25,.3,BRACE[(i+(s>0))%2])
            stick(m,head-d,low,foot+d,high,y,.24,.26,COUNTER)
            m.box(a,y,low,.34,WIDE-.04,.12,IRON,bottom=False)
            for s in (-.44,.44):
                m.beam((a,y+s,low),(a,y+s,high),.035,IRON,3)
            for s in (-.26,.26):
                m.box(a,y+s,G+RISE,.3,.16,.16,IRON,bottom=False)
        else:
            stick(m,foot+d,low,head-d,high,y,.8,.3,BRACE[i%2])
            stick(m,head-d,low,foot+d,high,y,.24,.26,COUNTER)


def bays(m):
    """Two track decks between the trusses, with one track in each."""
    for y in BAYS:
        half = 4.7/2-WIDE/2
        rows = ((-half,-.72),(-.72,-.24),(-.24,.24),(.24,.72),(.72,half)) if m.detail else ((-half,half),)
        for j,(p,q) in enumerate(rows):
            n = 6 if m.detail else 1
            for i in range(n):
                flat(m,mix((WEST,),(EAST,),i/n)[0],mix((WEST,),(EAST,),(i+1)/n)[0],y+p,y+q,G,PLANK[(i*2+j)%3 if m.detail else 0])
        for s in (-.72,.72):
            end = 1.2-(y+s+8.3)*.218
            m.box((WEST+end)/2,y+s,G+.005,end-WEST,.09 if m.detail else .13,.075,RAIL,bottom=False)
    # Underside, end beam and the floor beams that hang below the chords.
    m.quad((WEST,5.5,G-.5),(EAST,5.5,G-.5),(EAST,-4.7,G-.5),(WEST,-4.7,G-.5),PILE)
    m.box(WEST-.15,.4,G-.75,.4,10.6,.72,CHORD)
    if m.detail:
        for i in range(PANELS//2+1):
            m.box(WEST+.8+2*STEP*i,.4,G-.95,.36,11.9,.4,CHORD)


def bents(m, spots, r=.17):
    """Pile bents: x, south y, north y."""
    for x,a,b in spots:
        n = max(2,round((b-a)/2.6)+1) if m.detail else 2
        for i in range(n):
            y = a+(b-a)*i/(n-1)
            m.box(x,y,-1,2*r,2*r,G+.72,PILE,top=False,bottom=False)


def railing(m, path):
    """Raked pale posts with taut wires."""
    for a,b in zip(path,path[1:]):
        n = max(1,round(hypot(b[0]-a[0],b[1]-a[1])/(2.1 if m.detail else 6.3)))
        turn = atan2(b[1]-a[1],b[0]-a[0])
        for i in range(n+1):
            m.box(*mix(a,b,i/n),G,.07 if m.detail else .1,.12,1.1,STEEL,turn,bottom=False)
        for h in ((.3,.55,.8,1.05) if m.detail else (.6,1.05)):
            m.wire((*a,G+h),(*b,G+h),.012 if m.detail else .02,"9da3a1")


def deck_edge(m, ring, close=True):
    m.sides(ring,G-.42,ring,G,FASCIA)
    m.cap(ring[::-1],G-.42,PILE)


def walks(m):
    # South walk, with darker boards beside the trusses.
    inner = -7.9
    a,b,c = SOUTH
    deck_edge(m,[a,b,c,(EAST,inner),(-56.3,inner)])
    t = (-33.5+56.3)/(b[0]-a[0])
    j = mix(a,b,t)
    planks(m,a,j,(j[0],inner),(-56.3,inner),G,.95,PLANK)
    planks(m,j,b,(b[0],inner),(j[0],inner),G,.95,WORN)
    planks(m,b,c,(EAST,inner),(b[0],inner),G,.95,WORN)
    # North fender walk runs on past the end of the bridge.
    for x0,x1,y in ((-81.6,-41.4,5.95),(-41.4,EAST,6.7)):
        deck_edge(m,[(x0,y),(x1,y),(x1,8.4),(x0,8.4)])
        planks(m,(x0,y),(x1,y),(x1,8.4),(x0,8.4),G,1.05,PLANK)
    gap = 3.1 if m.detail else 6.2
    for i in range(int(45/gap)+1):
        x = -55.8+gap*i
        y = a[1]+(b[1]-a[1])*(x-a[0])/(b[0]-a[0]) if x<b[0] else b[1]+(c[1]-b[1])*(x-b[0])/(c[0]-b[0])
        bents(m,[(x,y+.12,inner-.2)])
    for i in range(int(70/gap)+1):
        x = -81.2+gap*i
        bents(m,[(x,6.2 if x<-41.4 else 6.95,8.25)])
    # Low walers tie the piles together at the waterline.
    for p,q in ((a,b),(b,c),(c,APRON[1])):
        m.beam((*p,.2),(*q,.2),.13,PILE,4)
        m.beam((p[0],p[1]-.1,G+.02),(q[0],q[1]-.1,G+.02),.11,PIPE,5 if m.detail else 3)
    m.beam((-81.6,8.35,.2),(-1.7,8.35,.2),.13,PILE,4)
    inset = [(x,y+.22) for x,y in SOUTH]
    railing(m,[(-56.1,-8.1),inset[0],inset[1],inset[2],(1.3,-8.1)])
    railing(m,[(-81.4,6.1),(-81.4,8.2),(-2.1,8.2)])


def apron(m):
    deck_edge(m,APRON)
    planks(m,APRON[0],APRON[1],APRON[2],APRON[3],G,.8,PLANK)
    # Sloping steel plates ease the deck down to the esplanade.
    m.quad((1.95,-8.3,G),(3.1,-8.05,.5),(-.55,8.65,.5),(-1.7,8.4,G),metal("8d9190"))
    bents(m,[(x,-8.9+(x+9)*.085,8.1) for x in ((-9,-5.8,-2.6) if m.detail else (-9,-3))])
    # Blank panel on its post and timber base.
    m.box(-7.6,-7.2,G,1.5,.7,.28,FASCIA,bottom=False)
    m.box(-7.6,-7.2,G+.28,.1,.1,1,STEEL,bottom=False)
    m.box(-7.6,-7.2,G+1.2,.95,.1,1.15,"80503f")


def gangways(m):
    """Two hinged ramps from the track bays to the mooring beyond."""
    for y in (3.35,-1.35):
        x0,x1,low = -55.4,WEST-.1,.35
        for s,t,z in ((-1,1,0),(1,-1,-.16)):
            m.quad((x0,y+s*.85,low+z),(x1,y+s*.85,G+.02+z),(x1,y+t*.85,G+.02+z),(x0,y+t*.85,low+z),"77696a" if z==0 else PILE)
        for s in (-.88,.88):
            for h in (.04,1.02):
                m.beam((x0,y+s,low+h),(x1,y+s,G+h),.05 if h>1 else .1,"868482",4 if m.detail else 3)
            for i in range(9 if m.detail else 0):
                p = mix((x0,low),(x1,G),i/8)
                m.box(p[0],y+s,p[1],.06,.06,1.02,STEEL,top=False,bottom=False)
    # Steel pipe piles that hold the moorings.
    for x,y,h in ((-45.5,-6.6,5.9),(-49.5,-6.7,6.3),(-44,5.0,5.7)):
        m.column(x,y,-1.2,.32,h+1.2,"6c6661",9 if m.detail else 5)


def lamps(m):
    """Caged work lights under the top chord of the north truss."""
    z = G+RISE-.62
    for i in range(1,PANELS,2):
        x = WEST+.8+STEP*(i+.5)
        for y,s in ((TRUSSES[0],-1),(TRUSSES[1],-1)):
            yy = y+s*(WIDE/2+.14)
            m.box(x,yy,z,.16,.16,.26,lit("ffd79a"))
            if m.detail:
                m.box(x,yy,z+.26,.22,.22,.08,IRON)
            if i%4==1:
                m.light(x,yy-.4,z,6.5,"ffc27c")
    if m.detail:
        for y in TRUSSES[:2]:
            m.beam((WEST,y-WIDE/2-.08,z+.4),(EAST,y-WIDE/2-.08,z+.4),.035,STEEL,3)
        # Slim ties across the bays near the river end.
        for x in (WEST+1.6,WEST+5.9):
            m.beam((x,TRUSSES[2],G+RISE+.05),(x,TRUSSES[0],G+RISE+.05),.045,IRON,4)


def build(m):
    apron(m)
    bays(m)
    for y in TRUSSES:
        truss(m,y)
    walks(m)
    gangways(m)
    lamps(m)
