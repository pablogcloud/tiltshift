"""East 34th Street Ferry Landing. A fabric canopy on a former fuel pier.

Local x runs along the pier from the bulkhead out to the river, y upstream
beside the shore. Heights are above the river. The deck outlines follow the
city's hydrography survey. The map's shore is flatter than the real one.
"""
from math import cos, pi, sin, sqrt, hypot, atan2
from art import clear_glass, lit, metal, pavers, washed

G = 1.5                 # walkway, entrance and pier head
UP = G+.42              # timber floor below the canopy
LAND = .72              # foot of the slope at the bulkhead
BARGE = .85             # floating decks
EAVE = G+6.35           # centre of the canopy's edge pipe

STONE = pavers("85898c")
STRIPE = "c9cac6"
IPE = ("80634f","755a48")
CURB = "c4bdae"
TIMBER = "a89a80"
PILE = "7d6f5e"
STEEL = metal("a7adae")
WHITE = "f0f1ec"
MEMBRANE = washed("dedfd9")
BELLY = washed("aeb0ae")
ZINC = metal("b1b7ba")
SLATS = "96694a"
HULL = metal("4b555a")
MONO = "56595a"
PLATE = pavers("a5a8a6")
RUST = "8b5c4c"
YELLOW = "d9a640"
FENDER = "75634d"

# City survey, source_id 12280000137.
WEST = [(-23.61,-12.88),(-19.55,-12.6),(-19.55,6.67),(-24.94,6.68),(-24.42,-4.43)]
HOLE = [(-19.55,-8.16),(16.45,-5.81),(16.45,-3.57),(-19.55,-3.68)]
OUTER = [(-19.55,-12.6),(-13.73,-12.2),(16.45,-10.26)]
HEAD = [(16.45,-10.26),(19.57,-10.06),(26.41,-10.19),(26.64,6.62),(16.45,6.66)]
NORTH = [(16.86,17.95),(27.61,18.15),(27.97,46.17),(21.58,46.45),(16.63,46.08),(16.93,38.41),
         (15.59,38.4),(15.6,36.69),(17.29,36.71)]
SMALL = [(.53,26.51),(6.86,26.59),(6.73,36.63),(.4,36.56)]
SOUTH = [(16.75,-56.7),(21.99,-56.46),(24.61,-55.54),(27.93,-56.83),(27.96,-22.07),(16.81,-22.15)]

# Canopy. Six arches carry the fabric and five pairs of raking pipes meet the walkway.
CX, CY, HALF, STRAIGHT, TURN = -5.6, 1.7, 5.6, 12.9, 5.1
FRAMES = [CX-15+6*i for i in range(6)]
FEET = [CX-12+6*i for i in range(5)]

PLACE = dict(name="East 34th Street Ferry Landing", at=[-73.97090315,40.74403602], angle=-30.5,
             group="attraction", anchor=[-5.6,1.7,9], view=[5,-6,3,18.4,52,25], detail=70,
             area=[(-24,-12.9),(19.6,-10.1),(26.4,-10.2),(26.6,6.6),(-24.9,6.7)],
             pierCut=[[(-24.1,-13),(26.5,-10.3),(26.75,6.75),(-25.05,6.8)],
                      [(19.3,6.6),(22.7,6.6),(22.7,18.7),(19.3,18.7)],
                      [(15.4,17.8),(28.2,17.8),(28.2,47.9),(15.4,47.9)],
                      [(.2,26.4),(17.4,26.4),(17.4,30.2),(6.95,36.8),(.2,36.8)],
                      [(19.4,-22.2),(22.6,-22.2),(22.6,-9.9),(19.4,-9.9)],
                      [(16.6,-57),(28.1,-57),(28.1,-21.9),(16.6,-21.9)]])


def mix(a, b, t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def lip(x):
    """Inner edge of the sloping walkway beside the open water slot."""
    return -8.16+(x+19.55)*2.35/36


def rim(x):
    """Outer edge of the walkway."""
    a,b,c = OUTER
    return mix(a,b,(x-a[0])/(b[0]-a[0]))[1] if x<b[0] else mix(b,c,(x-b[0])/(c[0]-b[0]))[1]


def railing(m, path, h=1.08, step=2.2):
    for a,b in zip(path,path[1:]):
        m.beam((*a[:2],a[2]+h),(*b[:2],b[2]+h),.045 if m.detail else .075,STEEL,4 if m.detail else 3)
        if not m.detail:
            continue
        for k in (.22,.5,.78):
            m.wire((*a[:2],a[2]+h*k),(*b[:2],b[2]+h*k),.013,"a7adaa")
        n = max(1,round(hypot(b[0]-a[0],b[1]-a[1])/step))
        for i in range(n+1):
            x,y,z = mix(a,b,i/n)
            m.box(x,y,z,.08,.08,h,STEEL,top=False,bottom=False)


def lamp(m, x, y, z, h=5.2, tip=(0,0)):
    n = 6 if m.detail else 3
    m.column(x,y,z,.08,h,STEEL,n,.055,cap=False)
    u,v = x+tip[0],y+tip[1]
    if tip!=(0,0):
        m.beam((x,y,z+h),(u,v,z+h+.35),.05,STEEL,4 if m.detail else 3)
    m.box(u,v,z+h+.28,.55,.3,.12,STEEL,bottom=False)
    m.box(u,v,z+h+.2,.45,.24,.08,lit("fff0d2"),top=False)
    m.light(u,v,z+h+.15,11,"ffdca6",True)


def bent(m, x, y0, y1, top):
    """A row of old timber piles below one cap beam."""
    m.box(x,(y0+y1)/2,top-.9,.55,abs(y1-y0),.42,TIMBER)
    n = max(2,round(abs(y1-y0)/(3 if m.detail else 6)))
    for i in range(n+1):
        y = y0+.35+(y1-y0-.7)*i/n
        m.column(x,y,-1.2,.24,top+.35,PILE,6 if m.detail else 4,cap=False)


def pier(m):
    # Stone apron at the bulkhead, walkway, timber floor and pier head. Each
    # light stripe is its own piece of the paving, so nothing overlaps.
    m.cap(WEST,G,STONE)
    m.sides(WEST,G-.45,WEST,G,CURB)
    # The map draws the bulkhead a little inland, so a short slope meets it.
    edge = [WEST[0],WEST[4],WEST[3]]
    land = [(-26.5,-13.02),(-26.7,-4.5),(-26.9,6.7)]
    for i in (0,1):
        m.quad((*land[i],LAND),(*edge[i],G),(*edge[i+1],G),(*land[i+1],LAND),STONE)
        m.quad((*land[i+1],-.6),(*land[i],-.6),(*land[i],LAND),(*land[i+1],LAND),CURB)
    for i,flip in ((0,False),(2,True)):
        f = (*land[i],-.6),(*edge[i],-.6),(*edge[i],G),(*land[i],LAND)
        m.quad(*(f[::-1] if flip else f),CURB)
    x0,x1 = -19.55,16.45
    n = 17 if m.detail else 1
    for i in range(n):
        a,b = x0+(x1-x0)*i/n, x0+(x1-x0)*(i+1)/n
        c = b-.24 if m.detail else b
        for p,q,paint in ((a,c,STONE),(c,b,STRIPE)):
            if q-p>.01:
                m.quad((p,rim(p),G),(q,rim(q),G),(q,lip(q)-.5,G),(p,lip(p)-.5,G),paint)
    for a,b in zip(OUTER,OUTER[1:]):
        m.quad((*a,G-.45),(*b,G-.45),(*b,G),(*a,G),TIMBER)
    # Concrete curb with a timber top, along the open slot.
    curb = [(x0,lip(x0)-.5),(x1,lip(x1)-.5),(x1,lip(x1)+.35),(x0,lip(x0)+.35)]
    m.prism(curb,G-.5,G+.42,CURB,cap=IPE[1])
    # Timber floor, with short slopes at each end.
    s,e = -16.6,13.4
    y0,y1 = -3.6,6.66
    k = 28 if m.detail else 1
    for i in range(k):
        a,b = s+(e-s)*i/k, s+(e-s)*(i+1)/k
        m.quad((a,y0,UP),(b,y0,UP),(b,y1,UP),(a,y1,UP),IPE[i%2 if m.detail else 0])
    m.quad((x0,y0,G),(s,y0,UP),(s,y1,UP),(x0,y1,G),STONE)
    m.quad((e,y0,UP),(x1,y0,G),(x1,y1,G),(e,y1,UP),STONE)
    for y,flip in ((y0,False),(y1,True)):
        for face in (((x0,y,G-.5),(s,y,G-.5),(s,y,UP),(x0,y,G)),((s,y,G-.5),(e,y,G-.5),(e,y,UP),(s,y,UP)),
                     ((e,y,G-.5),(x1,y,G-.5),(x1,y,G),(e,y,UP))):
            m.quad(*(face[::-1] if flip else face),CURB)
    # Pier head, striped the other way.
    if m.detail:
        ys = [-10.06+16.7*i/8 for i in range(9)]
        m.tri((16.45,-10.26,G),(19.57,-10.06,G),(16.45,-10.06,G),STONE)
        m.tri((19.57,-10.06,G),(26.41,-10.19,G),(26.41,-10.06,G),STONE)
        for a,b in zip(ys,ys[1:]):
            for p,q,paint in ((a,b-.24,STONE),(b-.24,b,STRIPE)):
                m.quad((16.45,p,G),(26.52,p,G),(26.52,q,G),(16.45,q,G),paint)
    else:
        m.cap(HEAD,G,STONE)
    m.sides(HEAD,G-.45,HEAD,G,TIMBER)
    for i in range(12 if m.detail else 6):
        x = -22.5+(4.15 if m.detail else 8.3)*i
        if x<16:
            bent(m,x,rim(max(x,-19.5))+.15,lip(max(x,-19.5))-.2,G)
            bent(m,x,-3.3,6.4,G)
        else:
            bent(m,x,-9.9,6.4,G)


def width(x):
    d = max(0,abs(x-CX)-STRAIGHT)/TURN
    return HALF*sqrt(max(0,1-d*d))


def arch(x):
    """Rise of the skin over the edge pipe. It crests on each arch and dips between."""
    d = (x-FRAMES[0])/6
    wave = .5+.5*cos(2*pi*d) if -.01<=d<=5.01 else 1
    return .8+.42*wave


def canopy(m):
    end = STRAIGHT+TURN
    curve = [sin(t*pi/2) for t in ((.18,.4,.62,.82,1) if m.detail else (.4,.75,1))]
    # Keep each crest exactly on its arch at both levels of detail.
    flat = sorted(set(round(v,3) for v in ([CX-STRAIGHT,CX+STRAIGHT]+
                  [f+d for f in FRAMES for d in ((-3,-1.5,0,1.5) if m.detail else (-3,0)) if abs(f+d-CX)<STRAIGHT])))
    xs = [CX-STRAIGHT-TURN*c for c in curve][::-1]+flat+[CX+STRAIGHT+TURN*c for c in curve]
    rows = [-1,-.8,-.4,0,.4,.8,1] if m.detail else [-1,-.55,0,.55,1]
    def skin(x,v,low):
        w = width(x)
        k = w/HALF
        rise = -1.45*k if low else arch(x)*min(1,k*1.15)
        return x,CY+v*w,EAVE+rise*(1-v*v)
    for low in (False,True):
        lines = rows if not low else rows[::2] if m.detail else [-1,0,1]
        paint = BELLY if low else MEMBRANE
        for a,b in zip(xs,xs[1:]):
            for u,v in zip(lines,lines[1:]):
                f = skin(a,u,low),skin(b,u,low),skin(b,v,low),skin(a,v,low)
                f = f[::-1] if low else f
                if width(a)<.01:
                    m.tri(f[0],f[1],f[2],paint)
                elif width(b)<.01:
                    m.tri(f[0],f[1],f[3],paint) if not low else m.tri(f[0],f[2],f[3],paint)
                else:
                    m.quad(*f,paint)
    # Seams where the fabric passes over each arch.
    for x in FRAMES:
        d = .09 if m.detail else .13
        for u,v in zip(rows,rows[1:]):
            a,b = [skin(x+s,t,False) for s,t in ((-d,u),(d,u))],[skin(x+s,t,False) for s,t in ((-d,v),(d,v))]
            m.quad(*[(*p[:2],p[2]+.05) for p in (a[0],a[1],b[1],b[0])],"a9adab")
    # Edge pipe all round.
    loop = [(x,CY-width(x),EAVE) for x in xs]+[(x,CY+width(x),EAVE) for x in xs[::-1]]
    keep = [p for i,p in enumerate(loop) if hypot(p[0]-loop[i-1][0],p[1]-loop[i-1][1])>.02]
    m.rail(keep,.17,WHITE,5 if m.detail else 3,True)
    # Lit rings frame the three round openings in the lower skin.
    for x in (CX-9,CX,CX+9):
        z = EAVE-1.45
        n = 16 if m.detail else 8
        a = [(x+1.75*cos(2*pi*i/n),CY+1.15*sin(2*pi*i/n)) for i in range(n)]
        m.cap(a[::-1],z-.12,lit("eee6f2"))
        m.sides(a,z-.12,a,z+.3,WHITE)
    # Raking pipes on the river-walk side.
    r,n = (.155,7) if m.detail else (.17,3)
    for x in FEET:
        foot = (x,lip(x)-.05,G+.42)
        for s in (-3,3):
            m.beam(foot,(x+s*.97,CY-HALF+.1,EAVE-.12),r,WHITE,n)
        if m.detail:
            m.box(*foot[:2],G+.42,.8,.4,.16,STEEL,bottom=False)
    for x in FRAMES:
        back = width(x)
        base = UP if -16.6<x<13.4 else G
        m.beam((x,-3.35,base),(x,CY-back+.12,EAVE-.1),r*.85,WHITE,n)
        m.column(x,6.35,base,.13,EAVE-.35-base,"4e5557",6 if m.detail else 3,cap=False)
        m.beam((x,6.35,EAVE-.4),(x,CY+back-.05,EAVE),.09,"4e5557",4 if m.detail else 3)
    for x in FRAMES[:-1]:
        m.light(x+3,CY,UP+1.6,5.5,"f4e8ff")


def ribbon(m, path, base, tops, thick, paint):
    """A freestanding curved sheet. Points run along the south face."""
    left = []
    for i,p in enumerate(path):
        a,b = path[max(0,i-1)],path[min(len(path)-1,i+1)]
        d = hypot(b[0]-a[0],b[1]-a[1])
        left.append((p[0]-(b[1]-a[1])/d*thick,p[1]+(b[0]-a[0])/d*thick))
    for i in range(len(path)-1):
        a,b,c,d = path[i],path[i+1],left[i+1],left[i]
        s,t = base+tops[i],base+tops[i+1]
        m.quad((*a,base),(*b,base),(*b,t),(*a,s),paint)
        m.quad((*c,base),(*d,base),(*d,s),(*c,t),paint)
        m.quad((*a,s),(*b,t),(*c,t),(*d,s),paint)
    for i,flip in ((0,False),(-1,True)):
        f = (*left[i],base),(*path[i],base),(*path[i],base+tops[i]),(*left[i],base+tops[i])
        m.quad(*(f[::-1] if flip else f),paint)


def shelter(m):
    # Metal wall that swells around the ticket counter and curls in at the river end.
    path = [(-19,3.6),(-14,3.9),(-9,4),(-6.6,4.6),(-3.6,5.7),(0,5.9),(4,5.4),(7.2,4.4),(9.6,2.7),(10.8,.7)]
    tops = [3.2,3.2,3.25,3.3,3.1,3,3.1,3.35,3.6,3.7]
    if not m.detail:
        path,tops = path[::3],tops[::3]
    ribbon(m,path,UP-.3,[t+.3 for t in tops],.3,ZINC)
    m.box(-14,5.15,UP,9.8,2.1,3,ZINC,bottom=False)
    # Timber counter below a blank fascia.
    m.box(-13.4,3.55,UP,8.2,.45,2.35,SLATS,bottom=False)
    m.box(-13.4,3.5,UP+2.4,8.4,.5,.45,"3a4043")
    for x in (-15.4,-11.2):
        m.box(x,3.29,UP+1,1.5,.08,1,lit("ffdfad"),bottom=False)
    if m.detail:
        for i in range(20):
            m.box(-17.4+.42*i,3.3,UP,.05,.06,.95,"7b543c",top=False,bottom=False)
        for i in range(5):
            a,b = path[4+i],path[5+i]
            if i<4:
                m.box((a[0]+b[0])/2,(a[1]+b[1])/2-.75,UP+.38,hypot(b[0]-a[0],b[1]-a[1])*.9,.6,.12,
                      SLATS,atan2(b[1]-a[1],b[0]-a[0]))
    # Seating island behind a bowed glass screen.
    glass = [(-1.2,-.9),(.6,-1.75),(2.8,-1.95),(4.8,-1.45),(6.4,-.35)]
    seat = glass+[(5.7,.5),(4.3,-.45),(2.6,-.85),(.8,-.7),(-.7,.1)]
    m.prism(seat,UP,UP+.46,CURB,cap=SLATS)
    for a,b in zip(glass,glass[1:]):
        p,q = (a[0],a[1]+.12),(b[0],b[1]+.12)
        m.quad((*p,UP+.46),(*q,UP+.46),(*q,UP+2.6),(*p,UP+2.6),clear_glass("a9cfd6"))
        if m.detail:
            m.quad((*q,UP+.46),(*p,UP+.46),(*p,UP+2.6),(*q,UP+2.6),clear_glass("a9cfd6"))
    if m.detail:
        for x,y in glass:
            m.column(x,y+.2,UP+.46,.06,2.2,STEEL,5)
        for i in range(13):
            x = -17.8+2.55*i
            m.box(x+1.1,lip(x+1.1)-.12,G+.6,1.35,.42,.09,SLATS)
            m.box(x+1.1,lip(x+1.1)-.12,G+.42,.12,.3,.2,HULL,top=False,bottom=False)


def fittings(m):
    z = G
    railing(m,[(-23.5,-12.7,z),(-13.7,-12.05,z),(19.4,-9.9,z)])
    railing(m,[(22.5,-10,z),(26.25,-10.05,z),(26.45,6.45,z),(22.7,6.5,z)])
    railing(m,[(19.2,6.5,z),(13.4,6.5,z)])
    railing(m,[(-19.3,-3.5,z),(-16.6,-3.45,UP),(13.4,-3.45,UP),(16.2,-3.45,z),(16.2,lip(16.2)+.2,z)])
    railing(m,[(-19.3,-3.5,z),(-19.3,lip(-19.3)+.2,z)])
    railing(m,[(-24.7,6.5,z),(-19.55,6.5,z)])
    # Blank entrance panel, ticket totems and the plain slip cabinets.
    m.box(-22.9,-10.7,z,.35,3.3,2.9,ZINC,bottom=False)
    m.box(-23.2,3.6,z,.35,2.6,2.9,ZINC,bottom=False)
    m.box(18.2,-8.7,z,1.5,.6,2.9,ZINC,bottom=False)
    m.box(24.6,5.4,z,1.5,.6,2.6,ZINC,bottom=False)
    if m.detail:
        for x,y in ((15.2,2.2),(15.2,.9),(-20.8,1.2)):
            m.box(x,y,z,.55,.5,1.7,"dfe3e2",bottom=False)
        for y in (-3,0,3):
            m.box(24.9,y,z+.42,.5,2,.1,SLATS)
            m.box(24.9,y,z,.2,1.4,.42,CURB,top=False,bottom=False)
    lamp(m,-21.6,-12.2,z,6.2,(0,.9))
    lamp(m,20.2,-3,z,5.6,(-1,0))
    lamp(m,25.8,-8.8,z,4.6)
    lamp(m,25.9,5.7,z,4.6)
    lamp(m,-4,-11.35,z,4.2)
    lamp(m,8,-10.6,z,4.2)


def gangway(m, a, b, wide, rail=1.15):
    """Hinged aluminium bridge from a to b, centreline points with heights."""
    dx,dy = b[0]-a[0],b[1]-a[1]
    d = hypot(dx,dy)
    u,v = -dy/d*wide/2,dx/d*wide/2
    def at(t,s,h=0):
        x,y,z = mix(a,b,t)
        return x+s*u,y+s*v,z+h
    m.quad(at(0,-1),at(1,-1),at(1,1),at(0,1),"b5b9b7")
    m.quad(at(0,1,-.16),at(1,1,-.16),at(1,-1,-.16),at(0,-1,-.16),HULL)
    n = max(4,round(d/1.5))
    for s in (-1,1):
        for h in (0,rail):
            m.beam(at(0,s,h),at(1,s,h),.075,STEEL,4 if m.detail else 3)
        for i in range(n if m.detail else 0):
            m.beam(at(i/n,s,0 if i%2 else rail),at((i+1)/n,s,rail if i%2 else 0),.04,STEEL,3)
            m.beam(at(i/n,s),at(i/n,s,rail),.04,STEEL,3)


def mono(m, x, y, top, r=.42):
    m.column(x,y,-1.2,r,top+1.2,MONO,9 if m.detail else 5,cap="8a8d8c")


def ramp(m, x, y, w, d, z):
    m.box(x,y,z,w,d,.3,YELLOW,bottom=False)
    for s in (-1,1):
        if d>w:
            railing(m,[(x+s*w/2,y-d/2,z+.3),(x+s*w/2,y+d/2,z+.3)],1)
        else:
            railing(m,[(x-w/2,y+s*d/2,z+.3),(x+w/2,y+s*d/2,z+.3)],1)


def barges(m):
    z = BARGE
    # North landing: steel float, timber fenders and one bow ramp at its upstream end.
    m.prism(NORTH,-.5,z,HULL,PLATE)
    gangway(m,(21,6.66,G+.02),(21,20.6,z+.14),2.6)
    ramp(m,23.8,42.3,2.6,8.6,z)
    railing(m,[(17.2,18.3,z),(19.3,18.3,z)])
    railing(m,[(22.7,18.4,z),(27.3,18.5,z),(27.4,22.5,z)])
    railing(m,[(27.5,28,z),(27.65,37.5,z)])
    railing(m,[(17.4,31,z),(17.5,36.4,z)])
    for y in (20.5,33,44.5):
        m.box(16.4,y,-.4,.5,3.2,2.1,FENDER)
    m.box(25.6,24.2,z,1.2,2.6,2.3,ZINC,bottom=False)
    # Small float for the third slip.
    m.prism(SMALL,-.5,z,HULL,PLATE)
    gangway(m,(17.6,28.8,z+.16),(6.4,28.8,z+.16),2)
    ramp(m,3.5,32.6,2.1,7.4,z)
    railing(m,[(.8,36.2,z),(.8,26.9,z),(6.3,26.9,z)])
    railing(m,[(6.5,30.3,z),(6.4,36.2,z)])
    # South landing: a longer, reddish deck with two side ramps.
    m.prism(SOUTH,-.5,z,HULL,RUST)
    gangway(m,(20.95,-10.06,G+.02),(20.95,-24.4,z+.14),2.4)
    for y in (-29,-46):
        ramp(m,25.4,y,4.6,2.6,z)
    railing(m,[(19.5,-22.5,z),(17.1,-22.5,z),(17.1,-56.2,z),(21.8,-56,z),(27.5,-56.2,z)])
    railing(m,[(22.4,-22.5,z),(27.6,-22.4,z),(27.6,-26.5,z)])
    railing(m,[(27.6,-32,z),(27.6,-43.2,z)])
    for y in (-26,-37,-51):
        m.box(28.15,y,-.4,.45,3.4,2.1,FENDER)
    m.box(18.6,-37,z,1.6,5.2,.5,SLATS,bottom=False)
    # Mooring piles. The northern set was renewed with taller ones in 2026.
    for x,y in ((16.2,24.2),(16.2,40.6),(28.5,20),(28.5,44.2),(-.2,28.4),(-.2,35),(7.4,35)):
        mono(m,x,y,6.4)
    for x,y in ((16.2,-24.4),(16.2,-41),(16.2,-54.4),(28.7,-23.4),(28.7,-55)):
        mono(m,x,y,5.2)
    # Four guide piles beside the third slip.
    for x in (-4,12):
        for y in (48,56):
            mono(m,x,y,5.6,.5)
    for x,y in ((18.2,34.5),(26.6,38.8),(18,-30),(18,-49)):
        lamp(m,x,y,z,4)


def build(m):
    pier(m)
    canopy(m)
    shelter(m)
    fittings(m)
    barges(m)
