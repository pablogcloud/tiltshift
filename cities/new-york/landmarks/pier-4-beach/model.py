"""Pier 4 Beach and Bird Island, Brooklyn Bridge Park.

A small sand spit runs from the park path to a planted island, built over the
sunken remains of a railroad float bridge. Rock armor holds both shores.
Local x runs east and y north, in metres. The map's shore is flat, so the
low beach is gently compressed while the island keeps nearly all its relief.
"""
from math import atan2, cos, floor, hypot, pi, sin, tau
from art import leaf, water
from details import sedge, shrub

# Ground in decimetres above NAVD88, 4 m apart from (-7, 25) east and south.
# Medians of classified 2017 lidar returns. Open water is held at -5.
RELIEF = [
    (-5, -5, -5, -5, -5, -5, -5, -5, -5, -5, -5, -5, -5, -5, -5, -5, -5, -5, -1),
    (-5, -5, -5, -5, -5, -5, 0, 3, 2, -5, -5, -5, -5, -5, -5, -5, -5, -5, 3),
    (-5, -5, -5, -3, -3, -2, 8, 9, 6, 3, -5, -5, -5, -5, -5, -5, -5, -5, 5),
    (-5, -5, -5, -3, 7, 7, 8, 9, 9, 5, -5, -5, -5, -5, -5, -5, -5, 3, 10),
    (-5, -5, -5, 7, 7, 8, 9, 12, 11, 5, -4, -5, -4, -4, -3, -2, 1, 5, 16),
    (-5, -5, 7, 8, 9, 10, 13, 20, 13, 2, 0, -1, -1, -1, 0, 1, 2, 8, 19),
    (-5, -2, 8, 12, 12, 21, 24, 22, 9, 6, 4, 3, 3, 3, 4, 5, 5, 15, 19),
    (-5, -1, 7, 12, 21, 24, 25, 20, 10, 8, 7, 7, 7, 7, 8, 9, 11, 16, 18),
    (-5, 5, 8, 9, 20, 25, 22, 18, 10, 10, 10, 11, 12, 12, 13, 14, 16, 17, 18),
    (-5, 7, 8, 10, 18, 21, 20, 10, 9, 10, 12, 13, 14, 14, 14, 16, 17, 17, 29),
    (-5, 8, 7, 10, 13, 18, 14, 7, 4, 5, 8, 11, 13, 13, 16, 17, 17, 29, 29),
    (-5, 0, 8, 10, 13, 13, 7, 1, 2, 5, 7, 10, 14, 14, 18, 18, 28, 28, 29),
    (-5, -5, 2, 11, 12, 9, 0, -1, 3, 7, 8, 12, 16, 18, 18, 27, 28, 29, 32),
    (-5, -5, 0, 3, 7, 2, -5, 3, 6, 8, 10, 19, 19, 19, 19, 27, 28, 32, 36),
    (-5, -5, -5, -2, -2, -5, 2, 5, 8, 10, 17, 20, 20, 20, 26, 27, 31, 36, 43),
    (-5, -5, -5, -5, -5, -2, 4, 8, 12, 21, 21, 21, 21, 25, 26, 29, 34, 44, 52),
    (-5, -5, -5, -5, -3, 0, 6, 11, 17, 22, 22, 22, 23, 25, 29, 32, 39, 50, 59),
    (-5, -5, -5, -5, -5, -5, -5, -5, -5, -5, -5, -5, -5, -5, -5, 31, 44, 53, 62),
]

SAND, WET, MUD = "ecd9ae", "cfb88d", "b7a27c"
SOIL, MEADOW, SCRUB = "bba877", "a3b065", "7f9a52"
STONES = ("a7a7a3", "8f9291", "bdb9ae", "9c958a")
GRANITE = ("d9d2c6", "cbc4b8")
WOOD, DARKWOOD, PICKET = "a98f72", "7c6853", "b7a48a"
CONCRETE = "b9b5aa"
PAVING = "d9d0c5"
COVE = water("2f8fb8")

# Tidal edge from the city's shoreline, closed around the cove with lidar.
ISLAND = [(3,9.4),(-4.2,-4.7),(-5.2,-8.7),(-5,-12.5),(-4.7,-17.5),(.3,-22.9),(2.6,-24.8),
          (5,-27),(8.5,-28.4),(11.5,-26.5),(14,-24),(17,-20.5),(19.8,-17.5),(21.5,-14.5),
          (23.3,-10),(25,-5),(27.3,1),(28.8,6),(29.4,10.9),(29.5,12.5),(29.7,16.1),
          (28.9,18.3),(27.7,19.7),(24.5,21.5),(22.7,21.9),(20.1,21.7),(13.3,17.8),(8,13)]
BEACH = [(21.5,-14.5),(24,-14),(27,-16),(28,-19),(26.8,-22.5),(25.5,-26),(28,-28),(30.8,-34),
         (36,-26.6),(41,-21),(47,-16),(55.8,-6),(60.4,0),(57.5,3.4),(55,8.5),(52.4,15.1),(46.8,10.8),
         (45.3,9.6),(37.5,9.6),(29.4,10.9),(28.8,6),(27.3,1),(25,-5),(23.3,-10)]
WATER = [(7,-29.7),(9.4,-33.3),(10.6,-35.5),(14,-36),(18,-32),(25.5,-26),(26.8,-22.5),(28,-19),
         (27,-16),(24,-14),(21.5,-14.5),(19.8,-17.5),(17,-20.5),(14,-24),(11.5,-26.5),(8.5,-28.4),
         (5,-27),(4.6,-27.1)]
SOUTH = [(10.6,-35.5),(11.2,-39.7),(26.6,-39.7),(30.8,-34),(28,-28),(25.5,-26),(18,-32),(14,-36)]
NORTH = [(52.4,15.1),(55,8.5),(57.5,3.4),(60.4,0),(63.9,4.7),(68.8,13.4),(60.8,22.4)]
LANDING = [(36.3,-27.5),(39.2,-29.1),(57.7,-5),(55.8,-6),(47,-16),(41,-21),(36,-26.6)]
GRANITE_LINE = [(30.8,-34),(36,-26.6),(41,-21),(47,-16),(55.8,-6),(60.4,0)]

# Crown peaks in the 2017 lidar: x, y, tree height.
TREES = [(12.5,-6.5,5.5),(10.3,-9,5.4),(15,4.2,6),(17.9,-.4,5.5),(14.8,-7.8,5.1),(8,-5,5.3),
         (19.2,-2.8,5),(20.5,3.5,4.7),(18.7,6.9,4.8),(13.3,-10,3.9)]

PLACE = dict(name="Pier 4 Beach", at=[-73.99954,40.69665], angle=0, group="park", order=40,
             anchor=[16,-3,8], view=[24,-5,1,18.72,56,-42], detail=70,
             area=[(3,9.4),(-5.2,-8.7),(-4.7,-17.5),(9.4,-33.3),(11.2,-39.7),(26.6,-39.7),(30.8,-34),
                   (55.8,-6),(68.8,13.4),(60.8,22.4),(45.3,9.6),(29.4,10.9),(28.9,18.3),(22.7,21.9)],
             clear=[ISLAND,BEACH,WATER])


def land(x, y):
    """Surveyed ground, interpolated between the 4 m samples."""
    u,v = min(17.999,max(0,(x+7)/4)),min(16.999,max(0,(25-y)/4))
    i,j = int(u),int(v)
    a,b = u-i,v-j
    p,q = RELIEF[j],RELIEF[j+1]
    return ((p[i]*(1-a)+p[i+1]*a)*(1-b)+(q[i]*(1-a)+q[i+1]*a)*b)/10


def grade(x, y):
    """The map's gentle rise from the river to the park path."""
    bend = 31-y
    return .0137*min(x,bend)+.0041*max(0,x-bend)


def sand(x, y):
    return grade(x,y)+.27+.2*max(0,land(x,y)+.4)


def cove(x, y):
    return grade(x,y)+.23


def bank(x, y):
    return grade(x,y)+.27


def isle(x, y):
    t = max(0,land(x,y))
    # Meet the spit at its level along the eastern shore, then climb.
    return grade(x,y)+.27+.2*(min(t,.7)+.4)+.92*max(0,t-.7)


def clip(ring, axis, at, keep):
    out = []
    for a,b in zip(ring,ring[1:]+ring[:1]):
        da,db = (a[axis]-at)*keep,(b[axis]-at)*keep
        if da>=0:
            out.append(a)
        if da*db<0:
            t = da/(da-db)
            out.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t))
    return out


def between(tri, low, high):
    """Keep the part of a surveyed triangle between two contour levels."""
    for at,keep in ((low,1),(high,-1)):
        out = []
        for a,b in zip(tri,tri[1:]+tri[:1]):
            da,db = (a[2]-at)*keep,(b[2]-at)*keep
            if da>=0:
                out.append(a)
            if da*db<0:
                t = da/(da-db)
                out.append(tuple(u+(v-u)*t for u,v in zip(a,b)))
        tri = out
    return tri


def ground(m, ring, level, tint, step):
    """Drape a flat outline over the relief, one grid cell at a time.
    A list of (height, color) pairs changes color along smooth contours.
    """
    from art import earcut, np
    xs,ys = zip(*ring)
    for i in range(floor(min(xs)/step),floor(max(xs)/step)+1):
        strip = clip(clip(ring,0,i*step,1),0,(i+1)*step,-1)
        for j in range(floor(min(ys)/step),floor(max(ys)/step)+1):
            cell = clip(clip(strip,1,j*step,1),1,(j+1)*step,-1) if len(strip)>2 else []
            if len(cell)<3:
                continue
            ids = earcut.triangulate_float64(np.array(cell),np.array([len(cell)],dtype=np.uint32))
            for a,b,c in ids.reshape(-1,3):
                p = [cell[k] for k in (a,b,c)]
                if abs((p[1][0]-p[0][0])*(p[2][1]-p[0][1])-(p[1][1]-p[0][1])*(p[2][0]-p[0][0]))<.02:
                    continue
                bands = tint if isinstance(tint,list) else [(99,tint)]
                low = -99
                for high,color in bands:
                    part = between([(*q,land(*q)) for q in p],low,high) if len(bands)>1 else p
                    low = high
                    for k in range(1,len(part)-1):
                        m.tri(*[(*q[:2],level(*q[:2])) for q in (part[0],part[k],part[k+1])],color)


def inset(ring, d):
    """Move a counterclockwise outline inward by about d metres."""
    out = []
    for p,q,r in zip(ring[-1:]+ring[:-1],ring,ring[1:]+ring[:1]):
        a,b = atan2(q[1]-p[1],q[0]-p[0]),atan2(r[1]-q[1],r[0]-q[0])
        nx,ny = -sin(a)-sin(b),cos(a)+cos(b)
        k = max(.8,hypot(nx,ny))
        out.append((q[0]+d*nx/k,q[1]+d*ny/k))
    return out


def walk(path, step, loop=False):
    """Even stations along a path, with the local direction."""
    path = path+path[:1] if loop else path
    total = sum(hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(path,path[1:]))
    n = max(1,round(total/step))
    want,done,out = [total*(i+.5)/n for i in range(n)],0,[]
    for a,b in zip(path,path[1:]):
        size = hypot(b[0]-a[0],b[1]-a[1])
        while want and want[0]<=done+size:
            t = (want.pop(0)-done)/size
            out.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,atan2(b[1]-a[1],b[0]-a[0])))
        done += size
    return out


def inside(ring, x, y):
    hit = False
    for (a,b),(c,d) in zip(ring,ring[1:]+ring[:1]):
        if (b>y)!=(d>y) and x<(c-a)*(y-b)/(d-b)+a:
            hit = not hit
    return hit


def chance(i, k=1):
    return (sin(i*127.1+k*311.7)*43758.5453)%1


def rock(m, x, y, z, r, seed):
    """One angular armor stone with a tilted top."""
    n = 5 if m.detail else 4
    turn = chance(seed,1)*tau
    long,tall = 1.05+.4*chance(seed,2),r*(.62+.4*chance(seed,3))
    low,high = [],[]
    for i in range(n):
        a = tau*(i+.34*chance(seed*7+i,4))/n
        u,v = r*long*cos(a),r*.82*sin(a)
        px,py = u*cos(turn)-v*sin(turn),u*sin(turn)+v*cos(turn)
        low.append((x+px,y+py,z-.3))
        k = .6+.2*chance(seed*5+i,5)
        high.append((x+px*k,y+py*k,z+tall*(.86+.26*cos(a))))
    tint = STONES[int(chance(seed,6)*4)]
    for i in range(n):
        k = (i+1)%n
        m.quad(low[i],low[k],high[k],high[i],tint)
    for i in range(1,n-1):
        m.tri(high[0],high[i],high[i+1],STONES[2] if seed%3 else tint)


def island(m):
    step = 6 if m.detail else 8
    core = [(4.3,-1.5),(2.6,-8),(4.6,-16.5),(9.5,-21.5),(14.8,-17),(19.5,-9),(23,0),(25.3,8),(22.5,12.5),
            (16,9.5),(9,4)]
    ground(m,ISLAND,isle,[(.35,MUD),(99,SOIL)],step)
    # Close planting covers the crown and follows the same relief.
    ground(m,core,lambda x,y:isle(x,y)+.09,[(1.5,MEADOW),(99,SCRUB)],step)
    for (a,b),(c,d) in zip(ISLAND,ISLAND[1:]+ISLAND[:1]):
        m.quad((a,b,-.5),(c,d,-.5),(c,d,isle(c,d)),(a,b,isle(a,b)),STONES[1])
    # Armor stones follow the shore. The far version keeps fewer, larger ones.
    for i,(x,y,_) in enumerate(walk(inset(ISLAND,.75),1.65 if m.detail else 3.7,True)):
        big = 1.02+.4*chance(i,8) if m.detail else 1.7
        rock(m,x,y,isle(x,y)-.05,big,i+1)
    if m.detail:
        for i,(x,y,_) in enumerate(walk(inset(ISLAND,2.1),5.5,True)):
            if chance(i,9)>.3:
                rock(m,x,y,isle(x,y)-.12,.62+.3*chance(i,10),i+200)
    # Broken bulkhead along the river side, from the hydrography record.
    face = [(-4.3,-14.6),(2.9,7.9)]
    turn = atan2(22.5,7.2)
    for k,(p,q) in enumerate(((.02,.3),(.33,.55),(.6,.97))):
        s = (p+q)/2
        x,y = face[0][0]+7.2*s,face[0][1]+22.5*s
        m.box(x,y,-.4,23.6*(q-p),1.15,.4+isle(x+1.5,y)+.62-.1*k,CONCRETE,turn,bottom=False)
    # Old cap timber still lying across the southern tip.
    m.box(6.8,-22.9,isle(6.8,-22.9)+.1,9.2,.55,.5,DARKWOOD,-.42,top=WOOD,bottom=False)
    # Three cast tide pools in the rocks at the waterline.
    for x,y,a in ((23.9,-12,1.2),(18.2,-20.6,.9),(27.2,18.9,2.3)):
        z = isle(x,y)
        m.column(x,y,z-.3,.95,.95,CONCRETE,7 if m.detail else 5,.85,cap=COVE if not m.detail else CONCRETE,phase=a)
        if m.detail:
            m.column(x,y,z+.66,.62,.02,COVE,7,phase=a)
    for x,y,h in TREES:
        m.tree(x,y,isle(x,y)-.05,h,("serviceberry","oak","cherry")[round(x*10)%3])
    # Bayberry, sumac and rose crowd the crown of the island.
    tones = ("87994f","6f8f49","98a659","5f8447","8d9a5c")
    count = 0
    for i in range(12):
        for j in range(12):
            x = 2.5+2.15*i+(chance(i*13+j,11)-.5)*1.3
            y = -20+2.75*j+(chance(i*13+j,12)-.5)*1.5
            if not inside(core,x,y):
                continue
            count += 1
            if m.detail or count%2:
                r = .75+.75*chance(count,13)
                shrub(m,x,y,isle(x,y)-.3*r,r*(1 if m.detail else 1.3),leaf(tones[count%5]),6 if m.detail else 5)
    for i,(x,y,a) in enumerate(walk([(-1.4,-15),(1.5,-19.5),(6,-20.6)],1.6)+
                               walk([(3.2,-1),(8.5,6.5),(14.5,11.5),(21,14.5)],2.2)):
        off = 2.6*(chance(i,19)-.5)
        x,y = x-off*sin(a),y+off*cos(a)
        if m.detail or i%2:
            sedge(m,x,y,isle(x,y)-.05,1.15+.6*chance(i,14),i)
    # Slatted sand fence keeps people off the preserve.
    if m.detail:
        line = [(3.5,-20.8),(9.5,-22),(14.6,-18.2),(18.6,-12),(21,-6),(23.6,1),(25.6,7.5)]
        for i,(x,y,a) in enumerate(walk(line,1.05)):
            z = isle(x,y)
            lean = .1*sin(i*.7)
            u,v = .09*cos(a),.09*sin(a)
            for s in (1,-1):
                m.quad((x-s*u,y-s*v,z-.1),(x+s*u,y+s*v,z-.1),(x+s*u+lean,y+s*v,z+1.05),(x-s*u+lean,y-s*v,z+1.05),PICKET)
        for a,b in zip(line,line[1:]):
            for h in (.35,.8):
                m.wire((*a,isle(*a)+h),(*b,isle(*b)+h),.012,DARKWOOD)


def beach(m):
    step = 6 if m.detail else 8
    ground(m,BEACH,sand,[(.12,MUD),(.62,WET),(99,SAND)],step)
    ground(m,WATER,cove,COVE,8)
    for a,b in (((52.4,15.1),(46.8,10.8)),((46.8,10.8),(45.3,9.6)),((45.3,9.6),(37.5,9.6)),((37.5,9.6),(29.4,10.9))):
        m.quad((*a,-.5),(*b,-.5),(*b,sand(*b)),(*a,sand(*a)),MUD)
    # The landing joins the park path, which stays on the map.
    ground(m,LANDING,lambda x,y:grade(x,y)+.3,PAVING,8)
    # Two courses of salvaged granite step down to the sand.
    for i,(x,y,a) in enumerate(walk(GRANITE_LINE,1.75 if m.detail else 5.2)):
        w = 1.62 if m.detail else 5.1
        m.box(x,y,grade(x,y)-.2,w,.85,1.08+(.1*chance(i,15) if m.detail else .05),GRANITE[i%2],a,bottom=False)
        if 1<x-30 and x<56:
            m.box(x-.85*sin(a),y+.85*cos(a),grade(x,y)-.2,w,.85,.86,GRANITE[(i+1)%2],a,bottom=False)
    # Washed-up timbers.
    for x,y,a,w,d in ((34.5,-3.2,.25,6.2,1.5),(41.5,-8.4,.5,7.4,.6),(43.2,-10,.62,5.4,.5),(50.5,-3.6,.95,6.6,.55)):
        m.box(x,y,sand(x,y)-.05,w,d,.48,DARKWOOD,a,top=WOOD,bottom=False)


def armor(m):
    """Sloping rock shore on either side of the sand."""
    for ring,first in ((SOUTH,400),(NORTH,700)):
        ground(m,ring,bank,STONES[3],8)
        for a,b in zip(ring,ring[1:]+ring[:1]):
            m.quad((*a,-.5),(*b,-.5),(*b,bank(*b)),(*a,bank(*a)),STONES[1])
        xs,ys = zip(*ring)
        step = 2.4 if m.detail else 4.1
        k = first
        for i in range(int((max(xs)-min(xs))/step)+1):
            for j in range(int((max(ys)-min(ys))/step)+1):
                k += 1
                x = min(xs)+step*(i+.5*(j%2))+(chance(k,16)-.5)*.6
                y = min(ys)+step*(j+.3)+(chance(k,17)-.5)*.6
                gap = min(abs((b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0]))/hypot(b[0]-a[0],b[1]-a[1])
                          for a,b in zip(ring,ring[1:]+ring[:1]))
                if gap>.5 and inside(ring,x,y):
                    rock(m,x,y,bank(x,y)+.12*max(0,land(x,y)),(.95+.45*chance(k,18)) if m.detail else 1.75,k)


def build(m):
    island(m)
    beach(m)
    armor(m)
