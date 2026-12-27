"""Pier I, Riverside Park South. A long skewed recreation pier at the foot of
West 70th Street: straight on the north, scalloped on the south, with a round
overlook near the outer end.

Local x runs east and y north. Heights are above the river. The deck climbs
in two short flights toward the river, each beside a ramp with low seat walls. The
last bay slopes up to meet the map's steeper shore.
"""
from math import atan2, cos, hypot, pi, sin, tau
import numpy as np
import shapely as sh
from shapely.geometry import LineString, Point, Polygon
from art import earcut, edges, lit, metal, pavers, water

# Survey outline of the deck, reduced from the city planimetric record.
RING = [
    (112.2,-0.7), (112.1,-0.7), (112,-0.7), (111.8,-0.7), (111.7,-0.7), (108.6,-0.9),
    (83.8,-2.9), (82.8,-2), (81.7,-1.2), (80.5,-0.6), (79.3,-0), (78,0.5), (76.8,0.9),
    (75.5,1.3), (74.2,1.6), (72.9,1.9), (71.6,2.1), (70.3,2.2), (69,2.3), (67.6,2.3),
    (66.3,2.3), (65,2.2), (63.7,2), (62.4,1.8), (61.4,1.4), (60,1), (58.6,0.6), (57.2,0.2),
    (55.8,-0.4), (54.5,-1), (53.6,-1.4), (53.2,-1.6), (51.8,-2.3), (50.5,-2.8), (49.1,-3.3),
    (47.8,-3.7), (46.4,-4.2), (44.9,-4.5), (43.5,-4.8), (42.1,-5), (40.7,-5.1), (39.2,-5.2),
    (37.7,-5.3), (36.8,-5.3), (36.3,-5.3), (34.8,-5.3), (33.4,-5.1), (32.3,-5.1), (32,-5.1),
    (31.7,-5), (30.5,-4.8), (29,-4.5), (27.7,-4.2), (26.3,-3.8), (24.9,-3.3), (23.9,-3.1),
    (23.4,-3), (22,-2.6), (20.6,-2.3), (19.1,-2.1), (17.7,-1.9), (16.1,-1.7), (14.7,-1.6),
    (13.2,-1.6), (11.8,-1.6), (10.3,-1.7), (8.8,-1.8), (7.3,-2), (5.9,-2.2), (5.3,-2.3),
    (4.4,-2.5), (3,-2.8), (1.6,-3.2), (0.1,-3.5), (-1.3,-4), (-2.6,-4.5), (-4,-4.9),
    (-5.4,-5.2), (-6.8,-5.6), (-8.2,-5.8), (-9.6,-6.1), (-11,-6.3), (-12.5,-6.5), (-13.9,-6.6),
    (-15,-6.6), (-15.3,-6.7), (-16.7,-6.7), (-18.2,-6.7), (-19.7,-6.7), (-21.1,-6.6),
    (-22.5,-6.4), (-23.9,-6.2), (-25.3,-6), (-26.8,-5.8), (-28.2,-5.6), (-29.7,-5.4),
    (-31.2,-5.3), (-32.1,-5.3), (-32.6,-5.2), (-34.2,-5.1), (-35.7,-5.1), (-37.1,-5.1),
    (-38.6,-5.2), (-40.1,-5.2), (-41.5,-5.3), (-43.1,-5.4), (-44.5,-5.6), (-46,-5.8),
    (-47.5,-6), (-48.9,-6.2), (-50.4,-6.5), (-51.9,-6.7), (-53.3,-7.1), (-54.7,-7.4),
    (-56.1,-7.8), (-57.6,-8.2), (-59,-8.4), (-60.4,-8.6), (-61.3,-8.7), (-61.8,-8.7),
    (-63.2,-8.8), (-64.7,-8.9), (-66.1,-8.9), (-67.5,-8.8), (-69,-8.6), (-70.3,-8.5),
    (-70.4,-8.5), (-71.9,-8.3), (-73.2,-8), (-74.6,-7.6), (-76,-7.1), (-77.4,-6.7),
    (-78.9,-6.5), (-80.3,-6.2), (-81.7,-5.9), (-83.2,-5.8), (-84.6,-5.7), (-86.2,-5.7),
    (-87.6,-5.7), (-89,-5.8), (-89,-6.1), (-89,-6.5), (-89,-6.7), (-89.1,-7.1), (-89.2,-7.4),
    (-89.3,-7.7), (-89.4,-8), (-89.6,-8.3), (-89.8,-8.5), (-89.9,-8.8), (-90.2,-9),
    (-90.4,-9.3), (-90.7,-9.5), (-91,-9.6), (-91.3,-9.8), (-91.6,-9.9), (-91.9,-10),
    (-92.2,-10.1), (-92.5,-10.1), (-92.9,-10.1), (-93.2,-10.1), (-93.5,-10), (-93.8,-10),
    (-94.1,-9.8), (-94.4,-9.7), (-94.7,-9.5), (-95.2,-10.4), (-97.8,-14.9), (-114,-16.1),
    (-103,2.9), (75,15.5), (107.6,17.8), (108.6,17.9), (108.8,17.9), (109.2,17.9), (109.8,17.9),
    (110.5,18), (111,18), (111.8,5.7), (112,2),
]
PIER = Polygon(RING).buffer(0)
DISC = (-92.72,-6.36,3.73)      # circle through the survey's round overlook

G = 2.6                 # landing below the first flight. See the description for the survey height.
RISE = .42              # each flight
STEPS = 3
SLOPE, FOOT = .0883, 80.4   # the map's ground climbs to the shore, so the last bay follows it
BASE = 2.0              # underside of the deck
FLIGHTS = (70.5,-28.3)  # where the deck steps up, measured along the skew
SKEW = 11/19            # x per y along the outer end of the pier
RAMP = 6.
TREAD = .6
BAND = 2.45             # concrete walk around the unit paving

CONCRETE = "cdc5b5"
EDGE = "e6e1d6"
RED = pavers("ab8c80")
GRAY = pavers("8f8580")
STAIR = "eeebe3"
WALL = "d2cab9"
FASCIA = "c2bcb0"
UNDER = "5f5b55"
PILE = "8a8379"
SHADE = water("2a7391")   # river in the shadow of the deck
ROCK = "8d887c"
STEEL = metal("aab0b2")
POST = metal("949b9e")
MESH = "a3a9aa"
SEAT = metal("c6cacb")
POLE = metal("666a6b")
DISH = metal("bdb9a8")
BLACK = "2b2e30"

HULL = [(-114.8,-16.7),(-97.6,-15.6),(112.3,-1.4),(111.2,18.6),(-103.3,3.5)]
PLACE = dict(name="Pier I", at=[-73.9902,40.77972], angle=0, group="park", order=30,
             anchor=[-30,1,7], view=[-6,0,3,17.75,57,24], detail=110,
             area=HULL, clear=[HULL], pierCut=[HULL])


def skew(x, y):
    return x-SKEW*y


def strip(u0, u1):
    """Everything between two lines parallel to the outer end."""
    return Polygon([(u+SKEW*y,y) for u,y in ((u0,-60),(u1,-60),(u1,60),(u0,60))])


def split(u):
    """Line dividing the stairs from the ramp, parallel to the pier."""
    mid = 8.6 if u>0 else 1.9
    x0 = u+SKEW*mid
    return lambda x, off=0: mid+off+.07*(x-x0)


def south(u):
    f = split(u)
    return Polygon([(-200,-90),(200,-90),(200,f(200)),(-200,f(-200))])


def level(x, y):
    """Height of the walking surface."""
    u = skew(x,y)
    if x>FOOT and u>FLIGHTS[0]+RAMP/2:
        return G+SLOPE*(x-FOOT)
    z = G
    for k in FLIGHTS:
        if u<=k:
            z += RISE
        elif y<split(k)(x) and u<k+RAMP:
            z += RISE*(1-(u-k)/RAMP)
        elif u<k+(STEPS-1)*TREAD-1e-6:
            z += RISE*(1-(int((u-k)/TREAD+1e-6)+1)/STEPS)
    return z


def polygons(shape):
    return [p for p in getattr(shape,"geoms",[shape]) if p.geom_type=="Polygon" and p.area>.004]


def surface(m, shape, z, paint):
    """Top face of a region. z is a height or a planar function."""
    for p in polygons(shape):
        p = sh.geometry.polygon.orient(p)
        rings = [list(r.coords)[:-1] for r in (p.exterior,*p.interiors)]
        pts = [q for r in rings for q in r]
        out = [(*q,z(*q) if callable(z) else z) for q in pts]
        for i,j,k in earcut.triangulate_float64(np.array(pts,dtype=np.float64),
                np.cumsum([len(r) for r in rings],dtype=np.uint32)).reshape(-1,3):
            a,b,c = pts[i],pts[j],pts[k]
            if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])<0:
                j,k = k,j
            m.tri(out[i],out[j],out[k],paint)


def deck(m, pier):
    # Material zones share edges, so no two top faces overlap.
    inner = pier.buffer(-.38,join_style="mitre")
    paving = pier.buffer(-BAND,join_style="mitre")
    round_ = Point(DISC[:2]).buffer(DISC[2]-.1,quad_segs=8 if m.detail else 3)
    paving = paving.difference(round_)
    zones = [(EDGE,pier.difference(inner)),(CONCRETE,inner.difference(paving))]
    if m.detail:
        field = paving.buffer(-.32,join_style="mitre")
        # Dark courses cross the outer two sections at the skew of the pier end.
        lines = sh.union_all([strip(u,u+.3) for i in range(24)
                              for u in (-97+7.1*i,-94.6+7.1*i) if u<FLIGHTS[0]-3])
        zones += [(GRAY,paving.difference(field).union(field.intersection(lines))),
                  (RED,field.difference(lines))]
    else:
        zones += [(RED,paving)]
    lo = -200
    for n,u in enumerate((FLIGHTS[1],FLIGHTS[0],200)):
        plate = strip(lo,u)
        z = G+RISE*(2-n)
        if n:                                     # leave room for the flight above
            below = FLIGHTS[2-n]
            slope = strip(below,below+RAMP).intersection(south(below))
            flight = strip(below,below+(STEPS-1)*TREAD).difference(south(below))
            plate = plate.difference(slope).difference(flight)
            ramp = lambda x,y,k=below,z=z: z+RISE*(1-(skew(x,y)-k)/RAMP)
            surface(m,pier.intersection(slope),ramp,CONCRETE)
            for i in range(STEPS-1):
                tread = strip(below+i*TREAD,below+(i+1)*TREAD).difference(south(below))
                surface(m,pier.intersection(tread),z+RISE*(STEPS-1-i)/STEPS,STAIR)
            for i in range(STEPS):
                k = below+i*TREAD
                line = LineString([(k+SKEW*y,y) for y in (-60,60)]).intersection(pier.difference(south(below)))
                a,b = sorted(line.coords,key=lambda p:p[1])
                hi = z+RISE*(STEPS-i)/STEPS
                m.quad((*a,hi-RISE/STEPS),(*b,hi-RISE/STEPS),(*b,hi),(*a,hi),STAIR)
        for paint,zone in zones:
            if n==2:
                near = sh.box(FOOT,-60,200,60)
                surface(m,zone.intersection(plate).intersection(near),
                        lambda x,y: G+SLOPE*(x-FOOT),paint)
                surface(m,zone.intersection(plate).difference(near),z,paint)
            else:
                surface(m,zone.intersection(plate),z,paint)
        lo = u


def flight_walls(m):
    """Low concrete seat walls on each side of the ramps."""
    for k in FLIGHTS:
        f = split(k)
        turn = atan2(.07,1)
        z = G if k>0 else G+RISE
        for off,start in ((0,0),(-4.3,-.4)):
            x = k+SKEW*f(k+SKEW*8,off)+start+RAMP/2
            m.box(x,f(x,off),z,RAMP+.6,.42,RISE+.42,WALL,turn,bottom=False)


def boundary(pier):
    """Deck edge with extra corners wherever its height changes."""
    ring = list(sh.geometry.polygon.orient(pier).exterior.coords)[:-1]
    cuts = [k+d for k in FLIGHTS for d in (0,TREAD,2*TREAD,RAMP)]
    out = []
    for a,b in edges(ring):
        ua,ub = skew(*a),skew(*b)
        ts = sorted((c-ua)/(ub-ua) for c in cuts if (c-ua)*(c-ub)<0)
        if (FOOT-a[0])*(FOOT-b[0])<0:
            ts = sorted(ts+[(FOOT-a[0])/(b[0]-a[0])])
        out += [a]+[tuple(p+(q-p)*t for p,q in zip(a,b)) for t in ts]
    return out


def structure(m, pier):
    ring = boundary(pier)
    for a,b in edges(ring):
        # Sample just inside each end so a riser stays vertical.
        za,zb = (level(p[0]+(q[0]-p[0])*.001,p[1]+(q[1]-p[1])*.001) for p,q in ((a,b),(b,a)))
        m.quad((*a,BASE),(*b,BASE),(*b,zb),(*a,za),FASCIA)
    if m.detail:
        for p in polygons(pier):
            m.cap(list(sh.geometry.polygon.orient(p).exterior.coords)[:-1][::-1],BASE,UNDER)
    # The map paints park lawn below the pier. Show river and a stone bank instead.
    foot = pier.simplify(.4).buffer(1.3,join_style="mitre")
    with m.drape():
        surface(m,foot.intersection(sh.box(-120,-60,56,60)),.4,SHADE)
        surface(m,pier.buffer(.35,join_style="mitre").intersection(sh.box(56,-60,78,60)),.4,ROCK)
    n = 30 if m.detail else 8
    for i in range(n):
        u = -100+178*i/(n-1)
        line = LineString([(u+SKEW*y,y) for y in (-60,60)]).intersection(pier)
        lo,hi = line.bounds[1],line.bounds[3]
        for y in ((lo+1,(lo+hi)/2,hi-1) if m.detail else (lo+1,hi-1)):
            m.column(u+SKEW*y,y,-1.4,.36,BASE+1.45,PILE,7 if m.detail else 3,cap=False)


def railing(m, pier):
    """Pipe rail on flat posts with a mesh panel in every bay."""
    line = list(sh.geometry.polygon.orient(pier.buffer(-.2,join_style="mitre")).exterior.coords)[:-1]
    # Leave the landward end open. Start at its north corner, finish at the south one.
    start = max(range(len(line)),key=lambda i:line[i][0]*.3+line[i][1])
    stop = max(range(len(line)),key=lambda i:line[i][0]-line[i][1]*1.4)
    path = [line[(start+i)%len(line)] for i in range((stop-start)%len(line)+1)]
    # Keep real corners, then space posts between them.
    corners = [0]
    for i in range(1,len(path)-1):
        a,b,c = path[i-1:i+2]
        t = atan2(c[1]-b[1],c[0]-b[0])-atan2(b[1]-a[1],b[0]-a[0])
        if abs((t+pi)%tau-pi)>.5:
            corners.append(i)
    corners.append(len(path)-1)
    for i,j in zip(corners,corners[1:]):
        run = LineString(path[i:j+1])
        straight = run.length-hypot(path[j][0]-path[i][0],path[j][1]-path[i][1])<.05
        step = 2.4 if m.detail else 30 if straight else 7.5
        n = max(1,round(run.length/step))
        pts = [run.interpolate(k/n,normalized=True).coords[0] for k in range(n+1)]
        posts = [(*p,level(*p)) for p in pts]
        for a,b in zip(posts,posts[1:]):
            top = [(*p[:2],p[2]+1.1) for p in (a,b)]
            m.beam(*top,.065 if m.detail else .1,STEEL,4 if m.detail else 3)
            turn = atan2(b[1]-a[1],b[0]-a[0])
            if m.detail:
                m.box(*a,.1,.2,1.06,POST,turn,top=False,bottom=False)
                for h,r in ((.2,.022),(.36,.009),(.5,.009),(.64,.009),(.8,.028)):
                    m.wire((*a[:2],a[2]+h),(*b[:2],b[2]+h),r,MESH)
            else:
                m.box(*a,.14,.14,1.05,POST,turn,top=False,bottom=False)


def lamp(m, x, y):
    """Dark pole with a tilted reflector over a small upturned light."""
    z = level(x,y)
    n = 12 if m.detail else 6
    m.column(x,y,z,.1,5.15,POLE,6 if m.detail else 3,cap=False)
    m.column(x,y,z+4.72,.17,.3,lit("ffe6bd"),6 if m.detail else 4)
    rim = [(x+.8*cos(tau*i/n),y+.8*sin(tau*i/n),z+5.32+.14*sin(tau*i/n)) for i in range(n)]
    for a,b in edges(rim):
        m.tri((x,y,z+5.42),a,b,DISH)
        m.tri((x,y,z+5.24),b,a,DISH)
    m.light(x,y,z+4.8,12.5,"ffc98d",True)


def seats(m, x, y, n, turn=0):
    """A row of separate wire-mesh seats on one bar."""
    z = level(x,y)
    cs,sn = cos(turn),sin(turn)
    def at(u,v,h):
        return x+u*cs-v*sn,y+u*sn+v*cs,z+h
    w = n*.62
    if not m.detail:
        m.quad(at(-w/2,-.25,.45),at(w/2,-.25,.45),at(w/2,.25,.45),at(-w/2,.25,.45),SEAT)
        return
    m.box(*at(0,.05,.28),w,.08,.08,POST,turn)
    for u in (-w*.36,w*.36):
        m.box(*at(u,.05,0),.09,.09,.3,POST,turn,top=False,bottom=False)
    for i in range(n):
        u = (i-(n-1)/2)*.62
        m.box(*at(u,-.03,.42),.52,.46,.04,SEAT,turn)
        lo,hi = [at(u+s,.2,.44) for s in (-.26,.26)],[at(u+s,.36,.92) for s in (-.26,.26)]
        m.quad(lo[0],lo[1],hi[1],hi[0],SEAT)
        m.quad(lo[1],lo[0],hi[0],hi[1],SEAT)


def bin_(m, x, y):
    z = level(x,y)
    m.column(x,y,z,.28,.82,BLACK,8,cap=False)
    m.column(x,y,z+.82,.36,.1,BLACK,8)
    m.column(x,y,z+.92,.27,.18,BLACK,8,.2)


def bollard(m, x, y):
    z = level(x,y)
    m.box(x,y,z,.42,.42,.03,STEEL,bottom=False)
    m.column(x,y,z+.03,.13,.72,POST,8,cap=False)
    m.column(x,y,z+.75,.11,.16,lit("ffe2b0"),8,cap=False)
    m.column(x,y,z+.91,.15,.1,STEEL,8,.05)
    m.light(x,y,z+.8,4,"ffc98d")


def furnish(m):
    a,b = (-103,2.9),(108.6,17.9)          # north corners from the survey
    ang = atan2(b[1]-a[1],b[0]-a[0])
    def north(t, off):
        return a[0]+(b[0]-a[0])*t+off*sin(ang), a[1]+(b[1]-a[1])*t-off*cos(ang)
    def clear(x, y):
        return all(not k-1.6<skew(x,y)<k+3.2 for k in FLIGHTS)
    for i in range(15):
        t = (i+.5)/15
        lamp(m,*north(t,.95))
        if i<13:                           # the landward bays stay open
            for s in (-1,1):
                p = north(t+s*.0125,1.45)
                if clear(*p):
                    seats(m,*p,4 if i in (6,7,8,9,10,1) else 2,ang)
        if m.detail and i in (1,3,5,8,10,13):
            bin_(m,*north(t+.031,1.5))
    end = atan2(-19,-11)                   # outer end, facing back along the pier
    for t in (.36,.62):
        x,y = -114+11*t+1.75,-16.1+19*t
        seats(m,x,y,6,end+pi)
    for x,y in ((-62,-5.6),(-18,-3.4)):
        seats(m,x,y,4,pi)
    if m.detail:
        for x,y in ((-108.9,-13.3),(-104.6,-13),(-99.6,-12.6)):
            bollard(m,x,y)


def build(m):
    pier = PIER.simplify(.05 if m.detail else .3)
    deck(m,pier)
    structure(m,pier)
    flight_walls(m)
    railing(m,pier)
    furnish(m)
