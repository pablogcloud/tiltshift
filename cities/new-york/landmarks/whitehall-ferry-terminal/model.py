"""Whitehall Terminal. A sloping glass waiting hall behind a long ferry headhouse,
three covered slips and the timber fender racks that guide the boats in.

Local x runs east and y north. Zero is street level, 2.5 m above the survey datum.
"""
from math import hypot
from art import circle, curtain, edges, glass, lit, metal, standing_seam, warm, washed, water

# Building footprint corners without the headhouse. The canopy roof wraps the plaza.
CANOPY = [(52.4,-30.3),(45,-5),(42.6,-5.8),(22.3,35.8),(21.3,40.1),(21,46.5),(20.2,48.4),(19,50.1),
          (16.9,52.2),(15.1,53.1),(11.9,53.7),(9.9,53.7),(7.4,53.1),(1.9,48.9),(5.2,45.4),(9.2,48.7),
          (11.3,49.1),(13.7,48.3),(15.4,47.1),(16.3,45.2),(16.4,43.6),(14.3,39.1),(12.6,37.3),
          (10.4,35.9),(7.4,35),(-13.5,36.2),(-15.4,36.7),(-17.5,38.1),(-19.1,40.9),(-19.3,42.8),
          (-19,44.7),(-15.2,49.7),(-13.1,52.5),(-11.6,55.7),(-10.7,59.1),(-10.4,64.8),(-11.1,68.2),
          (-12.2,71.3),(-15.3,76.1),(-48.7,105.4),(-52,101.6),(-19,72.6),(-16.4,68.6),(-15.2,64),
          (-15.3,61.1),(-15.9,58.8),(-18.4,53.5),(-47.9,14.6),(-48.9,11.8),(-48.6,9.5),(-37.5,-15.5),
          (-35.8,-20.8)]
CURVE = CANOPY[21:31]
HALL = [(-35,-52.3),(20.9,-46.6),(50.8,-37.6),(49.6,-34),(23.5,22.4),(-22.2,26.4),(-36.8,.2),(-37.9,-22)]
GROUND = [(-34.6,-52),(50,-38),(51.4,-30),(44.2,-6.4),(41.6,-5.9),(20.6,34.6),(14.8,33.1),(-17.5,34.4),
          (-23.5,39.4),(-45.4,11.6),(-45.2,8.8),(-36.6,-13),(-36.9,-30)]

W, K, E = (-38,-73.8), (19.8,-67.7), (60.9,-55.2)     # harbor front with its slight bend
DECK, ROOF, CREST, TOWER = 5.35, 19.35, 28.65, 23.85
BAYS = [(0,3.6,23.5),(0,34.6,54.4),(1,20.6,41)]       # wall, start and end of each slip awning
RACKS = [
    (1.2,[(-31.3,-73.3),(-31.6,-79.8),(-32.7,-103),(-36.5,-113.5),(-42.8,-124.4),(-49.4,-119.9),(-46.9,-115.3),
          (-43.8,-105.7),(-40.4,-106.9),(-39.7,-99),(-39.2,-80.8),(-38.3,-74.1)]),
    (1.95,[(-.9,-70.2),(-1.1,-76.8),(-1.8,-90.6),(-.1,-112.2),(2.6,-129.3),(8.1,-152.7),(6.1,-156.7),(2.1,-158.6),
           (-2.2,-157.5),(-3.7,-154.8),(-7.8,-126.9),(-10.9,-99.4),(-15.3,-78.2),(-15.9,-71.7)]),
    (1.55,[(44.2,-60.6),(42.7,-67),(42.6,-74.1),(49,-109.7),(48.2,-117),(45,-120.6),(40.4,-121.8),(36.1,-118.8),
           (24.1,-98.8),(19,-87.4),(16.7,-75.2),(15.9,-68.4)]),
    (1.75,[(67.1,-63.6),(78.4,-90.8),(87.6,-110.7),(97.4,-105.1),(103.1,-122.6),(101.7,-125.4),
           (98.9,-127.9),(93.7,-129),(89.4,-127.5),(80.2,-111.8),(74.3,-99.8),(60.2,-63.6),(59.4,-55.9)])]
# Open water beyond the work platform between slips 2 and 3.
BASIN = [(26.6,-90.2),(43.9,-84.9),(47.2,-105),(38.8,-112),(33,-111)]

# Lidar groups on the hall roof: x, y, width, depth, height above the slope.
VENTS = [(-24.1,-17.5,1.5,3.2,1.2),(-25.6,-12.9,.8,.8,.6),(-18.4,-7.6,1.1,1.4,1.4),(-16.2,-4.5,.9,1.1,1.8),
         (8.9,-5.2,1.6,.9,1),(14.1,-6.1,2.4,3,2.2),(16.6,-16.7,1.3,1.2,1.1),(14,-12.4,1,.9,.9),
         (17.8,-10.5,.9,.8,.8),(24,-24,.8,.6,1.5),(25.5,-10.9,1.8,1.8,1.4),(21.1,-2.2,1.6,1.8,1.9)]

# Water between the racks, out past the mapped shore edge.
MOUTHS = [[(-31.6,-82),(-15,-80.5),(-15.9,-71.6),(-31.3,-73.2)],
          [(-1.3,-81),(17.9,-81),(15.9,-68.2),(-.9,-70)],
          [(42.7,-70),(62.6,-70),(59.4,-55.8),(44.2,-60.4)]]

STEEL = metal("c4c8c7")
WALL = "c3c7c6"           # corrugated panels, matte so they stay quiet at night
FOLD = "d9dcd9"
RIB = metal("dfe2df")
SHADOW = metal("9ba2a3")
WHITE = "e9eae5"
SEAM = standing_seam("b4b2a8")
PAVING = "bdbbb3"
TEAL = glass("5f9d9b")
SOLAR = glass("263b78")
PANEL = glass("5b7188")
ORANGE = "cf5a34"
DARK = metal("30383c")
PLANKS = ("948d81","847d72","a29b8e")

PLACE = dict(name="Whitehall Terminal", at=[-74.0131,40.7012], angle=0, group="building", order=46,
             detail=95, view=[8,-42,8,17.75,58,24], anchor=[4,-30,30],
             replace=[HALL, [(-37,-75),(60,-60),(52,-32),(-36,-50)]])


def slope(x, y):
    """Least squares plane through the hall roof returns."""
    return 20.08+.01373*x+.13077*y


def front(d, west=0, east=0):
    """Line parallel to the harbor front, d metres inland, mitred at the bend."""
    u, v = [((b[0]-a[0])/hypot(b[0]-a[0],b[1]-a[1]),(b[1]-a[1])/hypot(b[0]-a[0],b[1]-a[1]))
            for a,b in ((W,K),(K,E))]
    k = d/(1+u[0]*v[0]+u[1]*v[1])
    return [(W[0]+u[0]*west-u[1]*d, W[1]+u[1]*west+u[0]*d),
            (K[0]-(u[1]+v[1])*k, K[1]+(u[0]+v[0])*k),
            (E[0]-v[0]*east-v[1]*d, E[1]-v[1]*east+v[0]*d)]


def inset(ring, d):
    """Move every edge of a counterclockwise ring inward."""
    out = []
    for i,(x,y) in enumerate(ring):
        (a,b),(c,e) = ring[i-1],ring[(i+1)%len(ring)]
        p,q = hypot(x-a,y-b),hypot(c-x,e-y)
        n1,n2 = (-(y-b)/p,(x-a)/p),(-(e-y)/q,(c-x)/q)
        k = d/(1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((x+(n1[0]+n2[0])*k,y+(n1[1]+n2[1])*k))
    return out


def parapet(m, ring, z, roof, top, tint, cap, thick=.35):
    """Walls that stand above a recessed roof."""
    inner = inset(ring,thick)
    m.sides(ring,z,ring,top,tint)
    m.sides(ring,top,inner,top,WHITE)
    m.sides(inner[::-1],roof,inner[::-1],top,tint)
    m.cap(inner,roof,cap)


def ribs(w, a, b, z, top, out=.05, step=1.5):
    """Raised strips on the corrugated steel."""
    n = max(1,round((b-a)/step))
    for i in range(n):
        w.panel(a+(b-a)*(i+.5)/n,z,(b-a)/n*.42,top-z,FOLD,out)


def hall(m):
    top = [(x,y,slope(x,y)) for x,y in HALL]
    for i in range(1,len(top)-1):
        m.tri(top[0],top[i],top[i+1],SEAM)
    pane = curtain("4f8583")
    for i,(a,b) in enumerate(edges(HALL)):
        if i in (0,1):
            continue        # hidden behind the headhouse
        za,zb = slope(*a),slope(*b)
        foot = -3 if i in (6,7) else DECK-.05
        m.quad((*a,foot),(*b,foot),(*b,zb-.7),(*a,za-.7),pane)
        w = m.wall(a,b)
        L = w.length
        # Pale eave on the roof slope.
        m.quad(w.pt(0,za-.75,.28),w.pt(L,zb-.75,.28),w.pt(L,zb+.22,.28),w.pt(0,za+.22,.28),WHITE)
        m.quad(w.pt(0,za+.22,.28),w.pt(L,zb+.22,.28),w.pt(L,zb+.22,-.4),w.pt(0,za+.22,-.4),WHITE)
        if L < 5:
            continue
        n = max(2,round(L/6.4))
        for j in range(n+1):
            s = .15+(L-.3)*j/n
            h = za+(zb-za)*s/L-.75
            m.quad(w.pt(s-.15,foot,.12),w.pt(s+.15,foot,.12),w.pt(s+.15,h,.12),w.pt(s-.15,h,.12),RIB)
            if m.detail and j<n:
                s += (L-.3)/n/2
                h = za+(zb-za)*s/L-.75
                m.quad(w.pt(s-.06,foot,.08),w.pt(s+.06,foot,.08),w.pt(s+.06,h,.08),w.pt(s-.06,h,.08),RIB)
        z = DECK+1.95
        while z < max(za,zb)-1.2:
            # Stop the level rails where the falling roof cuts them off.
            lo,hi = 0,L
            if min(za,zb)-.9 < z:
                t = L*(z+.9-za)/(zb-za)
                lo,hi = (0,t) if za>zb else (t,L)
            if hi-lo > .5 and (m.detail or round((z-DECK)/1.95)%3==0):
                w.panel((lo+hi)/2,z-.05,hi-lo,.13 if m.detail else .22,RIB,.06)
            z += 1.95
    for x,y,a,b,h in VENTS:
        if m.detail or a*b>2.5:
            m.box(x,y,slope(x,y)-.3,a,b,h+.3,STEEL,.1,top=WHITE,bottom=False)


def concourse(m):
    m.cap(CANOPY,DECK,PAVING)
    m.sides(CANOPY,DECK-1,CANOPY,DECK,STEEL)
    m.cap(CANOPY[::-1],DECK-1,"b4b7b3")
    m.sides(GROUND,-3,GROUND,DECK-1,SHADOW)
    # Entrance doors under the curved edge.
    w = m.wall(GROUND[6],GROUND[7])
    bay = (w.length-1.2)/7
    for i in range(7):
        w.panel(.6+bay*(i+.5),.05,bay,2.7,warm("5d726e") if i in (1,3,4) else glass("4f6664"),.05)
    w.panel(w.length/2,2.85,w.length-1,1.2,TEAL,.05)
    for i in range(8):
        w.box(.6+(w.length-1.2)*i/7,0,.45,.3,DECK-1,STEEL,.12,top=False)
    if m.detail:
        for i in range(35):
            if i%5:
                w.panel(.6+(w.length-1.2)*i/35,.05,.14,2.7,SHADOW,.09)
        # Shop windows along both street sides.
        for i in (4,8):
            v = m.wall(GROUND[i],GROUND[i+1])
            n = round(v.length/4.6)
            for j in range(n):
                v.panel(v.length*(j+.5)/n,.7,3.2,2.5,warm("56696a") if j%4==1 else glass("4b6163"),.05)
    # Blank stainless sign carrier along the curve. No letters are modeled.
    for a,b in zip(CURVE,CURVE[1:]):
        m.quad((*b,DECK),(*a,DECK),(*a,DECK+.55),(*b,DECK+.55),RIB)
        m.quad((*a,DECK),(*b,DECK),(*b,DECK+.55),(*a,DECK+.55),RIB)
    # Slim supports below the long tail, hook and west overhang.
    for x,y in [(-46.6,99.9),(-38.5,92.8),(-30.3,85.6),(-22,78.3),(-14.9,69.4),(-13.2,60.2),(-17.6,49.5),
                (4.4,48.1),(11,51.3),(17.8,47.5),(18.5,40),(-28.8,37.7),(-36.4,27.6),(-44,17.6)]:
        m.column(x,y,-2,.24,DECK+1.1,STEEL,8 if m.detail else 4,cap=False)
    if m.detail:
        for x,y in [(-34.4,89.2),(-18.2,73.7),(-13.9,55.6),(14.8,50),(-9,34.9),(4,34.3)]:
            m.box(x,y,DECK-1.07,1.3,.3,.05,lit("fff0cf"))
        # Terrace rail, clear of the glass hall.
        for a,b in list(edges(CANOPY))[:3]+list(edges(CANOPY))[47:51]:
            v = m.wall(a,b)
            v.panel(v.length/2,DECK+.98,v.length,.09,RIB,-.2)
            m.wire(v.pt(0,DECK+.5,-.2),v.pt(v.length,DECK+.5,-.2),.02,SHADOW)
            for j in range(round(v.length/3)+1):
                v.box(v.length*j/round(v.length/3+.5),DECK,.08,.08,1,RIB,-.2,top=False)


def slip(m, w, s, t, mouth):
    """Awning, door band and the working bay with its raised passenger aprons."""
    mid,width = (s+t)/2,t-s
    half = width/2-2.6
    z = 11.2
    # Pocket panels sit just behind the main face.
    for a,b in ((s,mid-half),(mid+half,t)):
        w.panel((a+b)/2,-3,b-a,z+3,SHADOW,-.8)
        if m.detail:
            ribs(w,a,b,-1,z,-.74,.9)
    for x,near,far in ((s,-.8,0),(t,0,-.8),(mid-half,-15,-.8),(mid+half,-.8,-15)):
        m.quad(w.pt(x,-3,near),w.pt(x,-3,far),w.pt(x,14.9,far),w.pt(x,14.9,near),WALL)
    m.quad(w.pt(mid-half,z,-15),w.pt(mid+half,z,-15),w.pt(mid+half,z,0),w.pt(mid-half,z,0),SHADOW)
    w.panel(mid,-3,half*2,z+3,washed("77756a"),-15)
    w.panel(mid,z,width,.4,WHITE,.02)
    w.panel(mid,z+.4,width,2.9,DARK,0)
    w.panel(mid,z+3.3,width,.4,WHITE,.02)
    def slab(u,v,za,zb,a,b,tint,depth=.4):
        """Sloping deck across the bay between two distances from the front."""
        p = [w.pt(u,za,a),w.pt(v,za,a),w.pt(v,zb,b),w.pt(u,zb,b)]
        q = [(x,y,h-depth) for x,y,h in p]
        m.quad(*p[::-1],tint)
        m.quad(*q,DARK)
        m.quad(q[0],q[1],p[1],p[0],tint)
        m.quad(q[3],q[0],p[0],p[3],tint)
        m.quad(q[1],q[2],p[2],p[1],tint)
    # Water in the bay, the lower transfer bridge and two hinged upper aprons.
    m.quad(w.pt(mid-half,.12,0),w.pt(mid+half,.12,0),w.pt(mid+half,.12,-6),w.pt(mid-half,.12,-6),water("1d5f8f"))
    m.cap(MOUTHS[mouth],.12,water("1d70b4"))
    slab(mid-half,mid+half,.95,1.2,-5,-15,"77746a",1)
    w.panel(mid,.3,half*2,.35,ORANGE,-4.95)
    for side in (-1,1):
        u = mid+side*half*.5
        slab(u-1.7,u+1.7,6.1,5.2,-3,-15,"65717a")
        for e in (-1.7,1.7):
            for face in (1,-1):
                p,q = (w.pt(u+e,6.1,-3),w.pt(u+e,5.2,-15))[::face]
                m.quad(p,q,(*q[:2],q[2]+1.15),(*p[:2],p[2]+1.15),"40536e")
        if m.detail:
            for e in (-1.5,1.5):
                m.wire(w.pt(u+e,7.2,-3.4),w.pt(u+e,z,-3.4),.05,DARK)
            for d in (-3.2,-8.5):
                w.box(u,5.05,.55,.3,.3,lit("ffc05c"),d)
    # Awning lifts away from the wall. Bright edge, plain steel roof.
    a,b = 14.85,15.5
    m.quad(w.pt(s,a,0),w.pt(t,a,0),w.pt(t,b,6),w.pt(s,b,6),SEAM)
    m.quad(w.pt(s,b,6),w.pt(t,b,6),w.pt(t,b-.55,6),w.pt(s,b-.55,6),ORANGE)
    m.faces[-2:] = [(p,r,q,c) for p,q,r,c in m.faces[-2:]]
    m.faces[-4:-2] = [(p,r,q,c) for p,q,r,c in m.faces[-4:-2]]
    m.quad(w.pt(s,a-1,0),w.pt(t,a-1,0),w.pt(t,b-.55,6),w.pt(s,b-.55,6),DARK)
    m.quad(w.pt(s,b-.55,6),w.pt(s,b,6),w.pt(s,a,0),w.pt(s,a-1,0),DARK)
    m.quad(w.pt(t,a-1,0),w.pt(t,a,0),w.pt(t,b,6),w.pt(t,b-.55,6),DARK)
    m.light(*w.pt(mid,5,-1),13,"ffb75a")


def headhouse(m):
    walls = [m.wall(W,K),m.wall(K,E)]
    for k,w in enumerate(walls):
        cuts = [(s,t) for i,s,t in BAYS if i==k]
        ends = [0]+[x for c in cuts for x in c]+[w.length]
        for a,b in zip(ends[::2],ends[1::2]):
            w.panel((a+b)/2,-3,b-a,17.9,WALL,0)
            if m.detail:
                ribs(w,a,b,-1,14.6)
        for s,t in cuts:
            slip(m,w,s,t,BAYS.index((k,s,t)))
    # Side and rear walls below the roof terrace.
    back = front(21.3)
    ring = [E,(54.4,-29.9),(50.4,-31.1),(52.2,-37.2),back[1],(-34.7,-52.2),(-34.4,-55.9),(-39.6,-56.4),W]
    for a,b in zip(ring,ring[1:]):
        w = m.wall(a,b)
        w.panel(w.length/2,-3,w.length,ROOF+3,WALL,0)
        if m.detail and a in (E,(-39.6,-56.4)):
            ribs(w,0,w.length,-1,ROOF)
    m.cap([W,K]+ring[:-1],ROOF,"aaa9a3")
    # Low coping where the headhouse rises over the hall.
    for a,b in ((ring[3],ring[4]),(ring[4],ring[5])):
        v = m.wall(a,b)
        v.box(v.length/2,ROOF,v.length,.4,1.35,WHITE,-.2)
    # Office glazing and the photovoltaic band beneath the open terrace.
    rim = front(-.45)
    line = front(.1)
    for i in (0,1):
        a,b = rim[i:i+2]
        w = m.wall(a,b)
        L = w.length
        w.panel(L/2,14.95,L,2.45,TEAL,0)
        w.panel(L/2,17.4,L,2.7,SOLAR,0)
        for z,h in ((14.8,.18),(17.32,.16),(20.02,.16)):
            w.panel(L/2,z,L,h,RIB,.05)
        n = round(L/2.05)
        for j in range(n):
            s = L*(j+.5)/n
            # A few occupied offices, the same ones from afar.
            if (j*7+i*3)%11 in (2,5):
                w.panel(s,15.05,L/n*.92,2.2,warm("6fa6a0"),.03)
            if m.detail:
                w.panel(L*j/n,14.95,.12,5.1,RIB,.06)
        c,d = line[i:i+2]
        m.quad((*b,20.18),(*d,20.18),(*c,20.18),(*a,20.18),WHITE)
        m.quad((*d,ROOF),(*c,ROOF),(*c,20.18),(*d,20.18),SHADOW)
        m.quad((*a,14.8),(*c,14.8),(*d,14.8),(*b,14.8),SHADOW)
    for p,q in ((line[0],rim[0]),(rim[2],line[2])):
        m.quad((*p,14.8),(*q,14.8),(*q,20.18),(*p,20.18),TEAL)
    # End towers.
    parapet(m,[(-38.4,-69.8),(-33,-69.3),(-34.4,-55.9),(-39.6,-56.4)],ROOF,TOWER,24.85,WALL,PAVING)
    parapet(m,[(55.9,-49.8),(60.4,-50.4),(54.4,-29.9),(50.4,-31.1)],ROOF,TOWER,24.85,WALL,PAVING)
    m.column(-34.15,-63.4,TOWER,.07,6.75,WHITE,5,.04)
    canopy(m)
    plant(m)


def canopy(m):
    """Folded roof over the terrace. The inland leaf carries the solar panels."""
    lines = [(front(0,.1,.9),24.65),(front(3.3,.1,.9),24.4),(front(8.6,.1,.9),CREST)]
    for (a,za),(b,zb),tint in ((*lines[:2],SEAM),(*lines[1:],PANEL)):
        for i in (0,1):
            p = [(*a[i],za),(*a[i+1],za),(*b[i+1],zb),(*b[i],zb)]
            m.quad(*p,tint)
            m.quad(*[(x,y,z-.38) for x,y,z in p[::-1]],"cfd1cc")
            if tint is PANEL:
                # Pale ribs between panels.
                n = 17 if i==0 else 13
                for j in range(n+1):
                    if not m.detail and j%3:
                        continue
                    s = min(.996,max(.004,j/n))
                    h = .09/hypot(p[1][0]-p[0][0],p[1][1]-p[0][1])*(1 if m.detail else 2)
                    def on(t,k):
                        lo = [u+(v-u)*t for u,v in zip(p[0],p[1])]
                        hi = [u+(v-u)*t for u,v in zip(p[3],p[2])]
                        return tuple(u+(v-u)*k+(.07 if q==2 else 0) for q,(u,v) in enumerate(zip(lo,hi)))
                    m.quad(on(s-h,.02),on(s+h,.02),on(s+h,.98),on(s-h,.98),WHITE)
        for e in (0,2):
            p,q = (*a[e],za),(*b[e],zb)
            if e==0:p,q = q,p
            m.quad((*p[:2],p[2]-.38),(*q[:2],q[2]-.38),q,p,WHITE)
    for (a,z),turn in ((lines[0],1),(lines[2],-1)):
        for p,q in zip(a,a[1:]):
            p,q = (p,q)[::turn]
            m.quad((*p,z-.38),(*q,z-.38),(*q,z),(*p,z),WHITE)
    # Round columns on the terrace edge and at the high side.
    for d,top,count in ((1.7,24.15,(8,6)),(7.9,27.7,(8,6))):
        path = front(d,2,2.4)
        for i in (0,1):
            for j in range(count[i]):
                t = (j+(.5 if i else 0))/count[i]
                x,y = [u+(v-u)*t for u,v in zip(path[i],path[i+1])]
                m.column(x,y,ROOF,.27,top-ROOF,WHITE,8 if m.detail else 4,cap=False)
                if m.detail and d<2:
                    m.box(x,y+1.1,23.98,1.1,.25,.08,lit("ffe2ad"))


def plant(m):
    """Open plant enclosure at the center of the headhouse roof."""
    ring = [(-5.3,-59.7),(21.3,-57),(21.4,-46.4),(-6.6,-49.3)]
    parapet(m,ring,ROOF,ROOF+.05,26,WHITE,"8d8f8d",.4)
    m.box(-.8,-54,ROOF,6.2,8,3.45,STEEL,.1,bottom=False)
    m.box(8,-53,ROOF,7.6,6.8,5.3,SHADOW,.1,bottom=False)
    m.box(16.4,-52.4,ROOF,3.2,8.6,4.95,WHITE,.1,bottom=False)
    for x,y in ((6.15,-53.2),(9.85,-52.8)):
        n = 14 if m.detail else 6
        m.column(x,y,24.65,1.6,.35,WHITE,n,cap=False)
        m.cap(circle(x,y,1.6,n),24.85,DARK)
        if m.detail:
            m.box(x,y,24.9,2.9,.3,.06,STEEL,.6)
            m.box(x,y,24.97,2.9,.3,.06,STEEL,2.17)


def piles(m):
    """Clustered timber piles between the walls. Their exact positions are illustrative."""
    rows = [((-35.5,-82),(-36,-104),1.7,.7),((-40.5,-110),(-45.4,-118.5),2.1,.7),
            ((-8.4,-79),(-5.4,-99),4.2,1.3),((-5.2,-101),(-1,-128),3.1,1.3),((-.7,-130),(2.2,-154),3,1.3),
            ((38.2,-113.5),(42.3,-118.6),3.4,1),((66.5,-73),(77,-96.5),2,1.1),((78.5,-99.5),(84.2,-111.5),2.1,1.1),
            ((86.5,-114),(95.5,-125),3.6,1.1)]
    for (x,y),(u,v),half,top in rows:
        L = hypot(u-x,v-y)
        n = round(L/2.5)
        for i in range(n):
            for j in (-1,0,1):
                if (i*5+j*3)%7==0:
                    continue
                t = (i+.5+.18*j)/n
                m.column(x+(u-x)*t-(v-y)/L*half*j*.8,y+(v-y)*t+(u-x)/L*half*j*.8,-.4,.34,
                         top+.4+((i*3+j)%4)*.12,PLANKS[1],5,cap=PLANKS[(i+j)%3])


def racks(m):
    """Timber fender walls. Plank lengths follow the surveyed dolphin outline."""
    m.cap(BASIN[::-1],.16,water("1d70b4"))
    # Planks fill the gap between two racks and the headhouse.
    for ring in ([(-38.9,-81.5),(-32,-80.6),(-31.6,-73.3),(-38.2,-74)],
                 [(-15.4,-79),(-1.4,-77.6),(-1.2,-70.2),(-15.6,-71.7)]):
        m.cap(ring,.14,PLANKS[1])
    if m.detail:
        piles(m)
    for k,(top,path) in enumerate(RACKS):
        lit_at = path[len(path)//2]
        for i,(a,b) in enumerate(zip(path,path[1:])):
            v = m.wall(b,a)
            L = v.length
            n = max(1,round(L/1.9)) if m.detail else 1
            for j in range(n):
                s,t = L*j/n,L*(j+1)/n
                tint = PLANKS[(j*5+i+k)%3]
                h = top+(((j*7+i*3)%5)*.07-.14 if m.detail else 0)
                m.quad(v.pt(s,-2,0),v.pt(t,-2,0),v.pt(t,h,0),v.pt(s,h,0),tint)
                m.quad(v.pt(s,h,0),v.pt(t,h,0),v.pt(t,h,-.9),v.pt(s,h,-.9),PLANKS[2])
                m.quad(v.pt(t,-.5,-.9),v.pt(s,-.5,-.9),v.pt(s,h,-.9),v.pt(t,h,-.9),PLANKS[1])
        # River at the foot of the wall, over the uneven mapped pier edge.
        ring = path[::-1]
        outer = inset(ring,-(1.7,.9,.9,3.3)[k])
        for i in range(1,len(ring)-2):
            m.quad((*ring[i],.12),(*outer[i],.12),(*outer[i+1],.12),(*ring[i+1],.12),water("1d70b4"))
        # Navigation light on the outer end.
        x,y = lit_at
        cx,cy = [sum(c)/len(path) for c in zip(*path)]
        d = hypot(cx-x,cy-y)
        x,y = x+(cx-x)*2/d,y+(cy-y)*2/d
        m.column(x,y,-.5,.12,top+2.6,DARK,6 if m.detail else 3)
        m.box(x,y,top+2.1,.4,.4,.45,lit("ffb45a"))


def build(m):
    hall(m)
    concourse(m)
    headhouse(m)
    racks(m)
