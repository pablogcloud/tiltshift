"""Pier 35. A small East River eco-park behind a pleated metal screen.

Local y runs along the pier toward the FDR Drive, x toward the Pier 36 shed.
Survey points set the deck, basin and screen foundation. The map's shore is
flatter than the real one, so the deck sits lower above the river.
"""
from math import atan2, cos, hypot, pi, sin
from art import floodlit, leaf, metal, washed
from details import boulder, sedge, shrub

G = .8                      # deck
DECK = "d8c8ad"
EDGE = "b3aa9b"
TIMBER = "7f7362"
FENDER = "655b4e"
WALK = "7d7f80"             # dark boardwalk beside the screen
WALK2 = "737577"
WOOD = "a98d70"
RISER = "77797a"
STEEL = metal("a9adab")
FRAME = metal("d3d9da")
STRUT = "8f989c"
MESH = floodlit("ad8019")   # pale by day, washed with warm light after dark
FOLD = "cdd3d2"
LID = "e3e8e9"
SOFFIT = washed("cfc4b1")
RUST = ("b5642f", "a95a2b", "bd6e38", "9c5029")
RUSTY = "a85a2c"
LAWN = "86ad58"
BED = "8a9857"
CONCRETE = "bdb9ae"

# Deck outline from the survey, from the root of the pier round the river end.
RIVER = [(-14.3,41.9),(-14.3,-33.6),(-13.7,-36),(-12.4,-38),(-10.4,-39.6),(-7.6,-40.4),(11.6,-40.4)]

# Upper and lower edges of the screen: y, height above the deck. The lower
# edge follows the surveyed foundation wall as far as y=-8.
TOP = [(57,3),(48,4.7),(40,6.1),(24,8.2),(4,10),(-10,10.7),(-31,10.3)]
FOOT = [(57,.6),(40,.7),(24,1),(16,1.35),(4,2),(-8,3.6)]
XT, XF = 10.5, 7.5

SIDE = (XF,-8,G+3.6)        # where the screen lets go of its wall
# Canopy corners are proportioned to survey lines: half the deck width, level
# with the shed's south face, then halfway from that face to the deck edge.
WEST = (-1.4,-30.3,G+9)
TIP = (0,-35.4,G+10.1)
CREASE = (XT,-25.25,G+10.45)
END = (XT,-31,G+10.3)

PLACE = dict(name="Pier 35", at=[-73.9883815,40.7095], angle=8.57, group="park", order=30,
             anchor=[4,-14,12], view=[0,2,3,18.75,57,52], detail=80,
             area=[(-14.3,41.9),(-14.3,-33.6),(-10.4,-39.6),(11.6,-40.4),(11.6,57),(-19,57),(-18.5,51.5),(-11,48)],
             clear=[[(-15,42),(-15,-41),(11.8,-41),(11.8,57),(-19.4,57),(-19.4,50)]])


def level(path, y):
    for (a,p),(b,q) in zip(path,path[1:]):
        if a>=y>=b:
            return G+p+(q-p)*(a-y)/(a-b)
    return G+(path[0] if y>path[0][0] else path[-1])[1]


def mix(a, b, t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def sheet(m, pts, front, back=None):
    """A thin panel. Its rear face stands clear of the front by 16 cm."""
    rear = [(x+.16,y,z) for x,y,z in pts]
    for i in range(1,len(pts)-1):
        m.tri(pts[0],pts[i],pts[i+1],front)
        if back:
            m.tri(rear[0],rear[i+1],rear[i],back)


def slab(m, ring, z, side, top, base=-.6):
    m.prism(ring,base,z,side,cap=top)


def rail(m, path, h=1.08, step=2.4):
    for a,b in zip(path,path[1:]):
        top = [(*p[:2],p[2]+h) for p in (a,b)]
        m.beam(*top,.05 if m.detail else .08,STEEL,4 if m.detail else 3)
        n = max(1,round(hypot(b[0]-a[0],b[1]-a[1])/step))
        if m.detail:
            for t in (.2,.42,.64,.86):
                m.wire((*a[:2],a[2]+h*t),(*b[:2],b[2]+h*t),.011,"b5bab8")
        turn = atan2(b[1]-a[1],b[0]-a[0])
        for i in range(0,n,1 if m.detail else 6):
            m.box(*mix(a,b,i/n),.12,.06,h,STEEL,turn,top=False,bottom=False)


def deck(m):
    ring = RIVER+[(11.6,41.9)]
    slab(m,ring,G,EDGE,DECK)
    # Ease the promenade down to the neighboring pier apron.
    m.quad((11.6,-40.4,G),(15.5,-39.9,.24),(15.5,-31.6,.24),(11.6,-31.6,G),DECK)
    m.tri((11.6,-40.4,0),(15.5,-39.9,0),(15.5,-39.9,.24),EDGE)
    m.tri((11.6,-40.4,0),(15.5,-39.9,.24),(11.6,-40.4,G),EDGE)
    # Timber fender: two walings and closely spaced piles.
    for a,b in zip(RIVER,RIVER[1:]):
        w = m.wall(a,b)
        w.box(w.length/2,G-.34,w.length+.1,.3,.3,TIMBER,.17)
        if m.detail:
            n = max(1,round(w.length/2.5))
            for i in range(n):
                w.box((i+.5)*w.length/n,-.7,.34,.36,G+.62,FENDER,.36)
    if not m.detail:
        for y in range(-30,42,12):
            m.box(-14.7,y,-.7,.4,.5,G+.6,FENDER,bottom=False)
    inner = [(-14,41.6),(-14,-33.5),(-13.4,-35.8),(-12.2,-37.7),(-10.3,-39.2),(-7.6,-40.1),(11.5,-40.1)]
    rail(m,[(*p,G) for p in inner])


def crossing(m):
    """Footbridge, screen-side walk, planted banks and the mussel habitat."""
    bridge = [(-10.6,41.9),(-4,41.9),(-4,50.4),(-6.4,53.8),(-6.4,57),(-13,57),(-12.3,52.4),(-10.6,49)]
    slab(m,bridge,G+.02,EDGE,WALK,.25)
    m.quad((-13,57,G+.02),(-6.4,57,G+.02),(-6.4,59.2,.5),(-13,59.2,.5),WALK)
    if m.detail:
        for i in range(8):
            y = 42.6+1.05*i
            m.box(-7.3,y,G+.02,6.5,.5,.025,WALK2,bottom=False)
    slab(m,[(4.3,41.9),(11.6,41.9),(11.6,57),(4.3,57)],G+.02,EDGE,WALK)
    m.quad((4.3,57,G+.02),(7.4,57,G+.02),(7.4,59.2,.55),(4.3,59.2,.55),WALK)
    bank = [(-19,56.4),(-18.4,51.6),(-17,50),(-14,47.7),(-10.9,49.1),(-12.6,52.5),(-13.3,56.8)]
    slab(m,bank,G+.25,CONCRETE,BED)
    north = [(-6.1,57),(-6.1,54),(-4,51.2),(4.2,54.9),(4.2,57)]
    slab(m,north,G+.2,CONCRETE,BED)
    # Precast slopes fold down through the tide line.
    a,b = (-4,51.2,G+.05),(4.2,54.9,G+.05)
    c,d = (4.2,49.6,-.15),(-4,46.4,-.15)
    e,f = (.4,53.2,G+.05),(-.6,47.4,.1)
    for tri,tint in (((a,d,f),CONCRETE),((a,f,e),"a8a69c"),((e,f,c),"c6c2b7"),((e,c,b),"aeaba0")):
        m.tri(*tri,tint)
    for i,(x,y,r) in enumerate(((-2.9,48.7,.8),(-1.4,49.9,.65),(.6,50.1,.9),(2.4,50.8,.75),(3.3,52.3,.6),
                                (-.2,47.3,.7),(1.9,48.6,.6),(-2.6,46.5,.55),(-3.1,50.5,.5))[:9 if m.detail else 4]):
        boulder(m,x,y,.05,r,r*.8,.6,i,"77756f","92908a")
    rail(m,[(-10.4,42.1,G),(-10.4,49,G),(-12.2,52.5,G),(-12.9,56.8,G)])
    rail(m,[(-6.5,56.8,G),(-6.5,53.8,G),(-4.2,50.3,G),(-4.2,42,G),(4.4,42,G),(4.4,56.8,G)])


# South and north y, river-side x at each end, walk-side x at each end, planted.
BEDS = [(29,35.2,-5.4,-6.8,3.9,3.2,True),(22.4,28.4,-4.6,-5.7,4.4,3.2,True),
        (16.6,21.8,-6.2,-5,4.3,3.7,False),(6.2,16,-4.4,-6.4,4.6,3.7,False),
        (.6,5.6,-4,-3.3,4.9,4.1,True),(-13.6,0,-4.4,-5.4,5.2,4.5,False)]


def garden(m):
    # Beds tilt like folded paper. Each high south edge doubles as a bench.
    for y0,y1,a,b,c,d,wild in BEDS:
        lo,hi = G+.14,G+.62
        p,q,r,s = (a,y0,hi),(c,y0,hi),(d,y1,lo),(b,y1,lo)
        for u,v in ((p,q),(q,r),(r,s),(s,p)):
            m.quad((*u[:2],G),(*v[:2],G),v,u,RISER)
        m.quad(p,q,r,s,BED if wild else LAWN)
        w = m.wall((a,y0),(c,y0))
        w.box(w.length/2,hi-.05,w.length,.5,.13,WOOD,-.2)
    # Dark boardwalk between the beds and the vine planter.
    west = [(3.4,41.9),(3.4,28.6),(4.6,22.2),(4,16.2),(4.9,6),(5.3,0),(5.4,-6.5)]
    ring = west+[(6.3,-6.5),(6.3,41.9)]
    m.cap(ring,G+.03,WALK)
    # Folded rusted-steel edge with a timber top, then the vines.
    for i,(y0,y1) in enumerate(((36,55),(27,36),(18,27),(9,18),(0,9),(-7,0))):
        ring = [(6.9,y0),(7.45,y0),(7.45,y1),(6,y1-.4)]
        m.prism(ring,G,G+.45,RUSTY,cap=WOOD if i%2 else BED)
    vines = ("5f8b47","7a9c4c","527d42","8c9f4e")
    for i in range(22 if m.detail else 9):
        y = 54-(2.8 if m.detail else 7)*i
        if m.detail:
            shrub(m,7.1,y,G+.35,.55+.16*(i*7%4),leaf(vines[i%4]),5)
        if i%3!=1:
            # Climbers gather on the lower part of the mesh.
            z,t = level(FOOT,y),level(TOP,y-3)
            for k in range(1+i%3 if m.detail else 1):
                u = .1+.1*k
                shrub(m,XF-.05+3*u,y-.3-.62*k,z+(t-z)*u-.45,.84-.13*k,leaf(vines[(i+k)%4]),5 if m.detail else 4)
    for x,y,h,kind in ((-3.8,33.4,3.4,'sumac'),(-.6,31.2,4,'serviceberry'),(2.3,33.6,3.2,'sumac'),
                       (-2.6,26.4,3.2,'juniper'),(1,24.6,3.8,'serviceberry'),(3.1,27,3,'sumac'),
                       (-1.8,3.4,3.3,'sumac'),(1.6,2.3,4.1,'serviceberry'),(3.6,4.2,3,'sumac'),
                       (2.8,-1.8,4,'serviceberry'),(-16.4,53.5,3.6,'juniper'),(-14.4,50.7,3,'sumac'),
                       (-4.2,55.2,3.3,'juniper'),(-.6,55.4,2.9,'juniper'),(2.8,56,3.4,'sumac')):
        m.tree(x,y,G+.2,h,kind)
    if m.detail:
        for i in range(24):
            y0,y1,a,b,c,d,_ = [BEDS[0],BEDS[1],BEDS[4]][i%3]
            t,u = (i*.618)%1*.8+.1,(i*.377)%1*.86+.07
            y = y0+(y1-y0)*t
            left,right = a+(b-a)*t,c+(d-c)*t
            sedge(m,left+(right-left)*u,y,G+.6-.46*t,.95+.14*(i%4),i)
        for i in range(8):
            sedge(m,(-17.4+1.05*i) if i<5 else (-5.2+2.5*(i-5)),52.6+(i*3%4)*.8 if i<5 else 56.3,G+.2,.9,i+40)


def furniture(m):
    # Loungers along the river rail, cafe tables and seats at the end.
    seats = [(-12.7,38.2-1.95*i,pi/2) for i in range(9)]+[(1.6+1.35*i,-38.7,pi) for i in range(6)]
    for x,y,a in seats:
        m.box(x,y,G+.28,.95,.8,.12,"6d6a66",a+pi/2,bottom=False)
        if m.detail:
            m.box(x+.42*cos(a-pi/2),y+(.42*(1 if a==pi else 0)),G+.2,.12,.8,.75,"6d6a66",a+pi/2)
    for x in (-3,1):
        for y in (37,39.8):
            m.box(x,y,G+.68,1.15,1.15,.07,"5d6265",bottom=m.detail)
            if m.detail:
                m.column(x,y,G,.09,.68,"5d6265",5,cap=False)
                for u,v in ((1,0),(-1,0),(0,1),(0,-1)):
                    m.box(x+u,y+v,G+.4,.5,.5,.07,"5d6265")


def steps(m):
    """Raised porch: three deep timber-topped tiers around a dark platform."""
    for i in range(3):
        d = .95*i
        x0,y0,h = -10+d,-33.4+d,.45*(i+1)
        ring = [(x0,y0),(5.9,y0),(5.9,-14.4),(x0,-14.4)]
        z = G+.45*i
        m.sides(ring,z,ring,G+h,RISER)
        if i<2:
            m.quad((x0,y0,G+h),(5.9,y0,G+h),(5.9,y0+.95,G+h),(x0,y0+.95,G+h),WOOD)
            m.quad((x0,y0+.95,G+h),(x0+.95,y0+.95,G+h),(x0+.95,-14.4,G+h),(x0,-14.4,G+h),WOOD)
        else:
            m.cap(ring,G+h,"85888a")
            m.quad((x0,y0,G+h+.02),(5.9,y0,G+h+.02),(5.9,y0+.8,G+h+.02),(x0,y0+.8,G+h+.02),WOOD)
            m.quad((x0,y0+.8,G+h+.02),(x0+.8,y0+.8,G+h+.02),(x0+.8,-14.4,G+h+.02),(x0,-14.4,G+h+.02),WOOD)
    top = G+1.35
    m.quad((5.9,-31.4,top),(9.4,-31.4,top),(8,-14.4,top),(5.9,-14.4,top),"85888a")
    m.quad((5.9,-14.4,G),(5.9,-14.4,top),(8,-14.4,top),(8,-14.4,G),RISER)
    # Stair against the steel wall.
    n = 8 if m.detail else 3
    for i in range(n):
        y = -31.4-2.8*i/n
        z = top-1.35*(i+1)/(n+1)
        m.box(7.65,y-1.4/n,G,3.5,2.8/n,z-G,RISER,bottom=False)
    if m.detail:
        for x in (6,9.2):
            m.beam((x,-31.2,top+.95),(x,-34.3,G+.95),.035,STEEL,4)
            for y,z in ((-31.2,top),(-32.75,G+.68),(-34.3,G)):
                m.beam((x,y,z),(x,y,z+.95),.03,STEEL,4)


def on(a, b, c, x, y):
    """Height of the plane through three points."""
    ux,uy,uz = (b[i]-a[i] for i in range(3))
    vx,vy,vz = (c[i]-a[i] for i in range(3))
    d = ux*vy-uy*vx
    s,t = ((x-a[0])*vy-(y-a[1])*vx)/d,(ux*(y-a[1])-uy*(x-a[0]))/d
    return a[2]+s*uz+t*vz


def rust(m):
    # Low foundation wall under the mesh.
    ys = [57,40,24,16,4,-8]
    for y0,y1 in zip(ys,ys[1:]):
        sheet(m,[(XF,y0,G),(XF,y1,G),(XF,y1,level(FOOT,y1)),(XF,y0,level(FOOT,y0))],RUSTY,RUSTY)
    # Overlapping weathering-steel panels fill the triangle under the canopy.
    a,b = (XF,-8),(9.7,-31)
    w = m.wall(a,b)
    def roof(s):
        x,y = w.xy(s)
        z = on(SIDE,WEST,CREASE,x,y) if y>CREASE[1] else min(on(SIDE,WEST,CREASE,x,y),on(CREASE,TIP,END,x,y))
        return min(z,G+10.2)-.12
    n = 8
    for i in range(n):
        s,t = w.length*i/n,w.length*(i+1)/n
        sheet(m,[w.pt(s,G),w.pt(t,G),w.pt(t,roof(t)),w.pt(s,roof(s))],RUSTY,RUSTY)
    m.quad((9.7,-31,G),(12.1,-31,G),(12.1,-31,G+9.6),(9.7,-31,G+9.6),RUSTY)
    if m.detail:
        for row in range(16):
            z = G+.08+.61*row
            s = .15+.7*(row%2)+.35*(row%3)
            k = 0
            while s<w.length-.4:
                size = min(1.5+.55*((row*5+k*3)%4),w.length-s-.1)
                if min(roof(s),roof(s+size))>z+.6 and (row*7+k*5)%9<6:
                    out = .06+.05*((row+k)%2)
                    w.panel(s+size/2,z,size-.1,.55,RUST[(row*3+k)%4],out)
                    w.model.quad(w.pt(s+.05,z,0),w.pt(s+size-.05,z,0),w.pt(s+size-.05,z,out),w.pt(s+.05,z,out),"6d3a1f")
                s += size
                k += 1


def screen(m):
    # Pleats: a broad facet, then a narrow triangle folding back to the next rib.
    n = 13
    feet = [57-65*i/n for i in range(n+1)]
    tops = [57-73.5*(i/n)**1.08 for i in range(n+1)]
    for i in range(n):
        f0,f1,t0,t1 = feet[i],feet[i+1],tops[i],tops[i+1]
        v = f0+(f1-f0)*.66
        a = (XF-.05,f0,level(FOOT,f0))
        b = (XF+.6,v,level(FOOT,v))
        c = (XF-.05,f1,level(FOOT,f1))
        p,q = (XT,t0,level(TOP,t0)),(XT,t1,level(TOP,t1))
        sheet(m,[a,b,q,p],MESH,STRUT)
        sheet(m,[b,c,q],FOLD,STRUT)
        if i or m.detail:
            m.beam(a,p,.1 if m.detail else .13,FRAME,4 if m.detail else 3)
        if m.detail:
            m.beam(b,q,.07,FRAME,3)
        m.beam(p,q,.12,FRAME,4 if m.detail else 3)
        # Rear posts between the screen and the neighboring shed.
        if i%2==0:
            m.beam((XT+.3,t0,.3),(XT+.12,t0,p[2]),.12,STRUT,4)
            if m.detail:
                m.beam((XT+.3,t0,.5),(XF+.5,f0,level(FOOT,f0)+.2),.08,STRUT,3)
    last = (XT,tops[-1],level(TOP,tops[-1]))
    canopy(m,last)


def canopy(m, last):
    # The mesh peels off its wall and lifts toward the river as two planes.
    drop = lambda p:(p[0],p[1],p[2]-.38)
    up = ((SIDE,CREASE,last),(SIDE,WEST,CREASE),(WEST,TIP,CREASE),(TIP,END,CREASE))
    for i,t in enumerate(up):
        m.tri(*t,LID if i<2 else "f0f3f3")
        a,b,c = map(drop,t)
        m.tri(a,c,b,SOFFIT if i<2 else washed("dbd1bf"))
    for a,b in ((SIDE,WEST),(WEST,TIP),(TIP,END)):
        m.quad(drop(a),drop(b),b,a,FRAME)
    for a,b in ((last,CREASE),(CREASE,END)):
        m.beam(a,b,.12,FRAME,4 if m.detail else 3)
        m.quad(drop(b),drop(a),a,b,FRAME)
    if m.detail:
        for i in range(1,9):
            t = i/9
            a,b = mix(SIDE,WEST,t),mix(last,CREASE,t)
            # Seams stay on the two folded planes.
            z = lambda x,y:(on(SIDE,CREASE,last,x,y) if (y-SIDE[1])*(CREASE[0]-SIDE[0])>(x-SIDE[0])*(CREASE[1]-SIDE[1]) else on(SIDE,WEST,CREASE,x,y))
            c = mix(SIDE,CREASE,t)
            m.beam((*a[:2],a[2]+.03),(*c[:2],c[2]+.03),.05,FRAME,3)
            m.beam((*c[:2],c[2]+.03),(*b[:2],b[2]+.03),.05,FRAME,3)
            low = [(*p[:2],p[2]-.45) for p in (a,c)]
            m.beam(*low,.07,"70787b",3)
        for i in range(1,5):
            a,b = mix(END,TIP,i/5),mix(END,CREASE,i/5)
            m.beam((*a[:2],a[2]+.06),(*b[:2],b[2]+.06),.05,FRAME,3)
        for a,b in ((WEST,CREASE),(TIP,CREASE)):
            a,b = mix(a,b,.05),mix(a,b,.96)
            m.beam((*a[:2],a[2]-.45),(*b[:2],b[2]-.45),.11,"685247",4)
    # One tapering steel column carries the river end.
    m.beam((4.8,-34.6,G),(4.2,-33.2,on(WEST,TIP,CREASE,4.2,-33.2)-.5),.23,metal("90979a"),6 if m.detail else 4,.17)


def swings(m):
    floor = G+1.35
    for y in (-20,-22.8,-25.6,-28.4):
        x = 4.7
        for s in (-1,1):
            v = y+s*.95
            roof = min(on(SIDE,WEST,CREASE,x,v),on(WEST,TIP,CREASE,x,v))-.42
            m.beam((x,v,floor+3.1),(x,v,roof),.07,STEEL,4 if m.detail else 3)
            if m.detail:
                m.beam((x,v,floor+3.1),(x-.3,v,floor+.55),.03,FRAME,3)
                m.beam((x,v,floor+3.1),(x+.35,v,floor+.55),.03,FRAME,3)
        if m.detail:
            m.beam((x,y-.95,floor+3.1),(x,y+.95,floor+3.1),.05,STEEL,4)
        m.box(x,y,floor+.5,.62,1.9,.09,WOOD)
        m.box(x+.33,y,floor+.62,.07,1.9,.5,WOOD)


def lights(m):
    # Concealed uplights wash the folds. Low lights follow the river rail.
    for y in (50,38,26,14,2,-6):
        m.light(6.6,y,G+.5,6.5,"ffcf8e")
    for x,y in ((3.2,-20),(3.2,-27)):
        m.light(x,y,G+4.4,8,"ffc583")
    for y in (36,24,12,0,-12,-24):
        m.light(-13.6,y,G+.7,4.5,"ffcb8c")
    for x in (-6,3):
        m.light(x,-39.6,G+.7,4.5,"ffcb8c")


def build(m):
    deck(m)
    crossing(m)
    garden(m)
    furniture(m)
    steps(m)
    rust(m)
    screen(m)
    swings(m)
    lights(m)
