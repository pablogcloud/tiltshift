"""Brooklyn Bridge Park Pier 2. A cargo shed cut open into sports shelters,
with a turf field and three basketball courts where its roof used to be.

Local x runs along the pier toward Furman Street, y toward the Brooklyn Bridge.
The old shed sets the grid: 26 frames long and five gabled bays wide.
Heights are above the river. G is the deck. The map's water and shore rise to
about 2.1 m beside the pier, so the deck uses the higher of two survey values.
"""
from math import cos, hypot, pi, sin
from art import circle, clear_glass, edges, floodlit, glass, lit, metal, standing_seam

G = 2.74                         # deck, 9 ft ground elevation in the city footprint record
HALF, SIDE = 80.3, 44.1          # half length and half width of the shed
P, BAY = HALF/13, SIDE*2/5       # frame spacing and gable width
EAVE, RIDGE = G+7.1, G+10.0      # ridge from the city roof height
OPEN, SHED = -26.46, 8.82        # column lines on either side of the open courts

DECK = "cfc6b6"
FASCIA = "a39a8c"
PILE = "6d6055"
UNDER = "4c4a47"
ROOF = standing_seam("a6cbe4")
TRIM = "eef3f4"
SOFFIT = floodlit("c3c9c9")
SKY = glass("a9bdc9")
STEEL = metal("bcd6df")
CONCRETE = "c2bdb2"
COURT = "4a5160"
FIELD = "4f8552"
AQUA = "9fd6d3"
ORANGE = "ee8a45"
LINE = "eef0ea"
RAIL = metal("5d6466")
WOOD = "9b7b5c"
YELLOW = "f0bb3c"
POLE = metal("a9c3cd")

# City pier survey, with the gangway and float drawn separately.
PIER = [(-83.9,-53.7),(56.5,-54.1),(64,-54.1),(63.9,-56.9),(83.7,-60.9),(83.1,-51),(83.5,8),(83.7,42),
        (83.7,51.9),(52.6,52),(-83.3,52.6),(-86.1,49.5),(-87.8,-49.9)]
NORTH = [(83.7,42),(98.3,41.9),(98.3,51.9),(83.7,51.9)]
SOUTH = [(83.7,-60.9),(104.3,-65),(104.3,-55.8),(83.1,-51)]

# Gabled bays from north to south: centre line, first frame, last frame.
GABLES = [(2*BAY,6,26),(BAY,6,26),(0,18,26),(-BAY,18,26),(-2*BAY,0,22)]


def fx(i):
    """Position of a frame, counted from the river end."""
    return -HALF+P*i


PLACE = dict(name="Brooklyn Bridge Park Pier 2", at=[-73.99881901,40.69957594], angle=-24.2223,
             group="park", order=20, anchor=[0,0,14], view=[-7,-8,3,17.85,52,66], detail=100,
             area=PIER[:3]+[(63.9,-56.9),(104,-65),(104,-55.8),(83.1,-51),(83.7,42),(98,42),(98,52)]+PIER[9:],
             replace=[[0,0,158,86]],
             pierCut=[[(-89,-55),(84.2,-55),(84.2,53.5),(-89,53.5)],
                      [(84,41),(98.2,41),(98.2,53),(84,53)],
                      [(45,52),(63.5,52),(63.5,71),(45,71)],
                      [(63,-57.4),(104.3,-65.4),(104.3,-55.4),(84,-50.5),(63,-50.5)]])


def flat(m, x0, y0, x1, y1, z, tint):
    m.quad((x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z),tint)


def stripe(m, a, b, z, tint, w=.13):
    n = hypot(b[0]-a[0],b[1]-a[1])
    u,v = (b[1]-a[1])/n*w/2, (a[0]-b[0])/n*w/2
    m.quad((a[0]+u,a[1]+v,z),(b[0]+u,b[1]+v,z),(b[0]-u,b[1]-v,z),(a[0]-u,a[1]-v,z),tint)


def railing(m, path):
    for a,b in zip(path,path[1:]):
        m.beam((*a[:2],a[2]+1.1),(*b[:2],b[2]+1.1),.06 if m.detail else .1,RAIL,3)
        if m.detail:
            n = max(1,round(hypot(b[0]-a[0],b[1]-a[1])/P*2))
            for h in (.3,.57,.84):
                m.wire((*a[:2],a[2]+h),(*b[:2],b[2]+h),.018,RAIL)
            for i in range(n):
                x,y,z = (p+(q-p)*i/n for p,q in zip(a,b))
                m.box(x,y,z,.13,.13,1.1,RAIL,top=False,bottom=False)


def deck(m):
    m.sides(PIER,G-1,PIER,G,FASCIA)
    # Paving stops at the turf and the basketball courts, so no two faces overlap.
    a,b,c,n = fx(.3),fx(6),fx(25.6),43
    m.cap([(-83.9,-53.7),(56.5,-54.1),(64,-54.1),(63.9,-56.9),(83.7,-60.9),(83.1,-51),(83.28,OPEN),
           (c,OPEN),(b,OPEN),(a,OPEN),(-87.4,OPEN),(-87.8,-49.9)],G,DECK)
    m.cap([(-87.4,OPEN),(a,OPEN),(a,n),(-86.21,n)],G,DECK)
    m.cap([(c,OPEN),(83.28,OPEN),(83.5,8),(83.5,SHED),(c,SHED)],G,DECK)
    m.cap([(b,SHED),(c,SHED),(83.5,SHED),(83.7,42),(83.7,n),(b,n)],G,DECK)
    m.cap([(-86.21,n),(a,n),(b,n),(83.7,n),(83.7,51.9),(52.6,52),(-83.3,52.6),(-86.1,49.5)],G,DECK)
    flat(m,a,OPEN,b,n,G,FIELD)
    flat(m,b,OPEN,c,SHED,G,COURT)
    inner = [(-82,-51.5),(81.5,-51.5),(81.5,50),(-81.5,50)]
    m.sides(inner,-.6,inner,G-1,UNDER)
    m.cap(PIER[::-1],G-1,UNDER)
    # The two landward bridges ease onto the park paths.
    for ring,end in ((NORTH,1.34),(SOUTH,2.04)):
        z = [G if x<84 else end for x,y in ring]
        top = [(*p,h) for p,h in zip(ring,z)]
        m.quad(*top,DECK)
        for (p,q) in edges(top):
            if not (p[0]<84 and q[0]<84):
                m.quad((*p[:2],p[2]-.9),(*q[:2],q[2]-.9),q,p,FASCIA)
    step = P/2 if m.detail else P*2
    for a,b in edges(PIER):
        run = hypot(b[0]-a[0],b[1]-a[1])
        if run<30:
            continue
        ux,uy = (b[0]-a[0])/run,(b[1]-a[1])/run
        n = round(run/step)
        for i in range(n):
            t = run*(i+.5)/n
            m.box(a[0]+ux*t-uy*.55,a[1]+uy*t+ux*.55,-.8,.55,.55,G-.2,PILE,top=False,bottom=False)
    s = .25
    railing(m,[(103.8,-55.9-s,2.04),(83.1-s,-51.2,G),(83.5-s,8,G),(83.7-s,42+s,G),(98,42+s,1.34)])
    railing(m,[(98,51.9-s,1.34),(83.7,51.9-s,G),(53.2,52-s,G)])
    railing(m,[(50.8,52-s,G),(-83.2,52.6-s,G),(-86.1+s,49.4,G),(-87.8+s,-49.8,G),(-83.8,-53.7+s,G),
               (64+s,-54.1+s,G),(64+s,-56.9+s,G),(83.7,-60.9+s,G),(104,-65+s,2.04)])


def dock(m):
    """Boat float and gangway on the north side."""
    m.box(56.4,67.1,-.3,12.6,6.2,.9,FASCIA,top=DECK,bottom=False)
    a,b = (52,52,G+.02),(52,64.9,.68)
    m.quad((51.2,52,G),(52.8,52,G),(52.8,65,.66),(51.2,65,.66),"b8bab5")
    for s in (-.8,.8):
        for h in (.05,1.1):
            m.beam((a[0]+s,a[1],a[2]+h),(b[0]+s,b[1],b[2]+h),.07,POLE,3)
        if m.detail:
            for i in range(8):
                y0,y1 = 52+13*i/8,52+13*(i+1)/8
                z0,z1 = G+(.68-G)*i/8,G+(.68-G)*(i+1)/8
                m.beam((52+s,y0,z0+(1.1 if i%2 else 0)),(52+s,y1,z1+(0 if i%2 else 1.1)),.04,POLE,3)
    for x in (49.6,63.2):
        m.column(x,67,-.8,.28,4.6,PILE,8 if m.detail else 4)


def roof(m):
    for k,(y,i,j) in enumerate(GABLES):
        x0,x1 = fx(i)-.35,fx(j)+.35
        for s in (-1,1):
            # A narrow slot runs between the third and fourth bays.
            reach = BAY/2-.06-(.75 if (k,s) in ((2,-1),(3,1)) else 0)
            def pt(x,t,dz=0):
                return (x,y+s*t,RIDGE-(RIDGE-EAVE)*t/(BAY/2)+dz)
            def sheet(t0,t1,tint,dz=0,up=True):
                q = [pt(x0,t1,dz),pt(x1,t1,dz),pt(x1,t0,dz),pt(x0,t0,dz)]
                m.quad(*(q if (s<0)==up else q[::-1]),tint)
            sheet(0,1.95,SKY)
            sheet(1.95,reach,ROOF)
            sheet(0,1.95,SKY,-.24,False)
            sheet(1.95,reach,SOFFIT,-.24,False)
            q = [pt(x0,reach,-.42),pt(x1,reach,-.42),pt(x1,reach),pt(x0,reach)]
            m.quad(*(q if s<0 else q[::-1]),TRIM)
            for x,out in ((x0,-1),(x1,1)):
                q = [pt(x,0,-.42),pt(x,reach,-.42),pt(x,reach),pt(x,0)]
                m.quad(*(q if out*s>0 else q[::-1]),TRIM)
            m.beam(pt(x0,1.95,.03),pt(x1,1.95,.03),.07,TRIM,3)
            if m.detail:
                n = (j-i)*3
                for h in range(1,n):
                    x = x0+(x1-x0)*h/n
                    stripe3(m,pt(x,.12,.03),pt(x,1.9,.03),.1,TRIM,s)
        m.box((x0+x1)/2,y,RIDGE-.02,x1-x0,.26,.1,TRIM,bottom=False)


def stripe3(m, a, b, w, tint, s):
    q = [(a[0]-w/2,*a[1:]),(a[0]+w/2,*a[1:]),(b[0]+w/2,*b[1:]),(b[0]-w/2,*b[1:])]
    m.quad(*(q if s>0 else q[::-1]),tint)


def post(m, x, y, top=EAVE-.4, wide=.34):
    if m.detail:
        m.box(x,y,G,.95,.95,1.75,CONCRETE,bottom=False)
        m.box(x,y,G+1.75,wide,wide,top-G-1.75,STEEL,top=False,bottom=False)
    else:
        m.box(x,y,G,.62,.62,top-G,STEEL,top=False,bottom=False)


def frame(m):
    every = 1 if m.detail else 2
    for i in range(0,27,every):
        post(m,fx(i),SIDE-.3)
        post(m,fx(i),-SIDE+.3)
    lines = [(1.5*BAY,6,26),(.5*BAY,6,26),(-.5*BAY,18,26),(-1.5*BAY,0,26)]
    for y,i,j in lines:
        for k in range(i,j+1,2 if m.detail else 4):
            post(m,fx(k),y)
    # Three posts to a bay at both ends. Only the river end lost its roof.
    for k in range(1,15):
        if k%3:
            y = SIDE-k*BAY/3
            if m.detail or k%3==1:
                if y<-1.5*BAY:
                    post(m,-HALF,y)
                else:
                    post(m,-HALF,y,EAVE-.4)
                    post(m,HALF,y)
    r,n = (.17,4) if m.detail else (.24,3)
    z = EAVE-.4
    for y,i,j in ((SIDE-.3,0,6),(-SIDE+.3,22,26)):
        m.beam((fx(i),y,z),(fx(j),y,z),r+.05,TRIM,n)
    # Pairs of old posts still joined along the river end.
    for k in (0,4,8):
        m.beam((-HALF,SIDE-k*BAY/3,z),(-HALF,SIDE-(k+2)*BAY/3,z),r,STEEL,n)
    m.beam((HALF,SIDE,z),(HALF,-1.5*BAY,z),r,STEEL,n)
    for y,i,j in GABLES:
        for k in range(i,j+1,2):
            if not m.detail and k not in (i,j):
                continue
            x = fx(k)
            m.beam((x,y-BAY/2,z),(x,y+BAY/2,z),.13 if m.detail else .2,STEEL,n)
            if m.detail:
                for s in (-1,1):
                    apex = (x,y,RIDGE-.5)
                    for t0,t1 in ((3,5.6),(3,2.9)):
                        m.beam((x,y+s*t0,z),(x,y+s*t1,RIDGE-(RIDGE-EAVE)*t1/(BAY/2)-.35),.075,STEEL,3)
                    m.beam((x,y+s*3,z),apex,.075,STEEL,3)
                    # Light strips follow the upper chords.
                    a = (x,y+s*.6,RIDGE-.68)
                    b = (x,y+s*7.8,EAVE-.12)
                    m.beam(a,b,.1,lit("fff1d6"),3)
            else:
                m.beam((x,y-BAY/2,z),(x,y,RIDGE-.5),.12,STEEL,3)
                m.beam((x,y+BAY/2,z),(x,y,RIDGE-.5),.12,STEEL,3)
    # Lattice girders carry the valleys between columns.
    for y,i,j in lines:
        j = 22 if i==0 else j
        for h in ((-1.25,0) if m.detail else (0,)):
            m.beam((fx(i),y,z+h),(fx(j),y,z+h),.11 if m.detail else .3,STEEL,3)
        if m.detail:
            for k in range(i,j):
                a,b = (0,-1.25) if k%2 else (-1.25,0)
                m.beam((fx(k),y,z+a),(fx(k+1),y,z+b),.07,STEEL,3)


def mast(m, x, y, turn):
    """Court floodlight with two raised arms. They stand above the roofs."""
    top = G+11.4
    m.column(x,y,G,.17,top-G,POLE,6 if m.detail else 3,.11,cap=False)
    c,s = cos(turn),sin(turn)
    for side in (-1,1):
        u,v = x+c*1.1-s*side*1.9,y+s*1.1+c*side*1.9
        m.beam((x,y,G+9),(u,v,G+12.5),.09,POLE,4 if m.detail else 3)
        m.box(u,v,G+12.45,.55,.75,.35,lit("fff0cf"),turn,top=RAIL)
        if m.detail:
            m.beam((x,y,G+11),(x-s*side*1.2,y+c*side*1.2,G+11),.05,POLE,3)
    m.light(x+c*1.1,y+s*1.1,G+12.6,4.5,"ffe2b4",True)


def hoop(m, x, y, d):
    """Basket at a baseline, facing along y in direction d."""
    m.beam((x,y-d*1.2,G),(x,y-d*1.2,G+2.7),.11,POLE,4)
    m.beam((x,y-d*1.2,G+2.7),(x,y+d*.75,G+3.35),.08,POLE,3)
    m.box(x,y+d*.95,G+2.9,1.83,.07,1.07,"f4f7f6")
    ring = [(*p,G+3.05) for p in circle(x,y+d*1.35,.24,6)]
    m.rail(ring,.03,"e4633a",3,True)


def court(m, x, y, key, line):
    """Full basketball court, 15.24 by 28.65 m, running across the pier."""
    w,h,z = 7.62,14.325,G+.05
    for d in (-1,1):
        end = y-d*h
        a,b = sorted((end,end+d*5.8))
        flat(m,x-2.44,a,x+2.44,b,z,key)
        if m.detail:
            hoop(m,x,end,d)
            arc = [(x+7*cos(t),end+d*(1.6+7*sin(t))) for t in (pi*i/12 for i in range(13))]
            arc = [(arc[0][0],end)]+arc+[(arc[-1][0],end)]
            for p,q in zip(arc,arc[1:]):
                stripe(m,p,q,z+.02,line)
    if m.detail:
        ring = [(x-w,y-h),(x+w,y-h),(x+w,y+h),(x-w,y+h)]
        for p,q in edges(ring):
            stripe(m,p,q,z,line)
        stripe(m,(x-w,y),(x+w,y),z,line)
        for p,q in edges(circle(x,y,1.83,14)):
            stripe(m,p,q,z,line)


def table(m, x, y):
    m.box(x,y,G+.7,1.9,.8,.08,YELLOW,bottom=False)
    m.box(x,y,G,.9,.12,.7,RAIL,top=False,bottom=False)
    for s in (-.8,.8):
        m.box(x,y+s,G+.4,1.9,.28,.07,YELLOW,bottom=False)


def play(m):
    mid = (OPEN+SHED)/2
    for i in (8,12,16):
        court(m,fx(i),mid,AQUA,"b9dfdf")
    for i in (20,23.6):
        court(m,fx(i),mid,ORANGE,ORANGE)
    # Floodlights stand at every other frame round the turf and open courts.
    for i in range(2,17,2):
        mast(m,fx(i),OPEN+.9,pi/2)
    for i in range(8,17,2):
        mast(m,fx(i),SHED-.9,-pi/2)
    for i in (2,4):
        mast(m,fx(i),SIDE-1.2,-pi/2)
    mast(m,fx(6)-.9,1.5*BAY,pi)
    mast(m,fx(6)-.9,.5*BAY,pi)
    mast(m,fx(0)+.9,.75*BAY,0)
    # Low walls where people sit beside the turf.
    for k in range(5):
        m.box(fx(0),SIDE-9-13*k,G,.6,6,.5,CONCRETE,bottom=False)
    # Orange lockers and restroom block, tucked under the north roofs.
    m.box(fx(18.5),.98*BAY+4,G,18.4,12,3.5,standing_seam(ORANGE),top="c9834f",bottom=False)
    # Handball walls.
    for i in (21.3,23.3,25.3):
        for y in (2*BAY,BAY):
            m.box(fx(i),y,G,.35,6.1,4.9,CONCRETE,bottom=False)
    # Roller rink: pale floor, white boards and a clear screen above them.
    x,y,w,d = fx(11.5),24,27.4,11.4
    flat(m,x-w,y-d,x+w,y+d,G+.05,"a9bcc6")
    c = 4
    ring = [(x+sx*(w-c)+c*cos(t),y+sy*(d-c)+c*sin(t)) for sx,sy,t0 in ((1,-1,-pi/2),(1,1,0),(-1,1,pi/2),(-1,-1,pi))
            for t in ((t0+pi/2*i/3 for i in range(4)) if m.detail else (t0,t0+pi/2))]
    m.sides(ring,G,ring,G+1.1,"f5f7f5")
    m.sides(ring[::-1],G,ring[::-1],G+1.1,"e6ebeb")
    if m.detail:
        m.sides(ring,G+1.1,ring,G+2.3,clear_glass("cfe6ec"))
    # South shelter: fitness, swings on a bright surface, pickleball and tables.
    y = -2*BAY
    for k,tint in enumerate(("e9774d","f0b94a","5fb3b5","e9774d","6b9fd0")):
        flat(m,fx(6)+5.4*k,y-6.5,fx(6)+5.4*(k+1),y+6.5,G+.05,tint)
    for k in range(3):
        x = fx(12.6)+8*k
        flat(m,x-3.05,y-6.7,x+3.05,y+6.7,G+.05,"4d86a8")
        if m.detail:
            stripe(m,(x-3.05,y),(x+3.05,y),G+.08,LINE)
            m.box(x,y,G+.1,6.6,.05,.85,"e8ecec",bottom=False)
            for s in (-1,1):
                stripe(m,(x-3.05,y+s*2.13),(x+3.05,y+s*2.13),G+.08,LINE)
                stripe(m,(x,y+s*2.13),(x,y+s*6.7),G+.08,LINE)
    # Table tennis in the open corner by the bridge.
    for k in range(3):
        m.box(fx(23.2)+4.1*k,-33,G+.68,1.53,2.74,.09,AQUA)
        if m.detail:
            m.box(fx(23.2)+4.1*k,-33,G,.5,1.6,.68,RAIL,top=False,bottom=False)
    # Long timber benches on the river promenade.
    for k in range(4):
        m.box(-83.9,33-19.5*k,G+.08,.6,12.5,.42,WOOD,bottom=False)
    if not m.detail:
        return
    for k in range(4):
        x = fx(6.8)+5.6*k
        m.beam((x-2,y,G+2.5),(x+2,y,G+2.5),.06,POLE,4)
        for u in (-2,2):
            for v in (-1,1):
                m.beam((x+u,y,G+2.5),(x+u,y+v,G),.05,POLE,3)
        for u in (-1,0,1):
            m.wire((x+u,y,G+2.5),(x+u,y,G+.5),.02,RAIL)
            m.box(x+u,y,G+.45,.42,.2,.06,RAIL)
    for i in (1.2,2.4,3.6,4.8):
        x = fx(i)
        for s in (-1,1):
            m.box(x,y+s*3,G,.12,.12,2.4,ORANGE,bottom=False)
        m.beam((x,y-3,G+2.35),(x,y+3,G+2.35),.05,ORANGE,4)
    for i in (17.5,18.6,19.7,20.8):
        for s in (-3.5,1.5):
            table(m,fx(i),y+s)
    for i in range(8,17):
        table(m,fx(i)+P/2,SHED+1.9)
    for i in range(5):
        m.box(fx(17.4)+3.7*i,21.3,G+3.5,1.5,1.5,.8,metal("ccd2d2"),bottom=False)


def build(m):
    deck(m)
    dock(m)
    frame(m)
    roof(m)
    play(m)
