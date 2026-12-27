"""Pier 51 playground. A raised timber prow looks over the Hudson at the
north-west corner and a painted river winds from its steps to a splash basin.

Local x runs along the pier toward the esplanade, y toward its planted north side.
The deck outline is surveyed. Everything standing on it is placed by eye.
"""
from math import atan2, cos, hypot, sin, tau
from art import circle, leaf, lit, metal, pavers, water
from details import boulder, shrub

D = .8                  # deck, a little above the map's low shoreline
PLAY = D+.07            # safety surface
RUN = D+.13             # river run and basin
PROW = D+1.05           # timber lookout

CONCRETE = pavers("cfc9bd")
BAND = pavers("8f8b88")
EDGE = "ddd7ca"
FASCIA = "8e8a84"
PILE = "6c645b"
SHADE = water("2f7f9b")
SAFETY = "d9b57f"
BLUE = "6d9fc4"
DEEP = "4d92c8"
SAND = "d8c7a4"
WALL = "e2dacb"
HULL = metal("3d6796")
BOARDS = ("a08f7f", "937f70")
STEEL = metal("a9b2b5")
SILVER = metal("c6cccd")
SAIL = "f5f3ea"
REED = metal("3f8265")
TIPS = "7a4f39"
BED = "7f9553"
TIMBER = "a98d6e"

# Survey outline, counterclockwise from the south-west corner.
BOW = [(-23.9,6.79),(-26.12,8.57),(-27.46,9.96),(-28.6,11.51),(-29.52,13.2),(-30.22,15),(-30.48,15.93)]
DECK = [(-23.9,-16.38),(27.44,-16.45),(27.23,16.3),(-23.9,16.31),(-23.9,15.93),
        (-26.49,16.06),(-29.14,16.02)]+BOW[::-1]
INLAND = 23.4           # the last metres slope down to the esplanade
SHORE = .55

LOOKOUT = [(-21.7,5),(-19.8,3.3),(-14.2,9.2),(-17,12),(-20,14),(-23.4,15.4),(-26.5,15.95)]+BOW[::-1]
SURFACE = [(-19.2,2.6),(-19,-4),(-18.2,-10),(-13,-11.2),(-5,-11.3),(1,-10.2),(6,-10),(11,-9.8),
           (13.4,-10.6),(16.3,-11.2),(19.6,-10.2),(21.8,-7.8),(22.6,-4.6),(21.8,-1),(20,2.4),
           (19.5,5.4),(20.3,8.4),(16,9.4),(11,9.9),(8.6,9.7),(3,9.2),(-2.6,8.2),(-7.5,6.6),(-12.6,9.4),(-14.4,8.7)]
BEDS = [[(-12.4,9.7),(-7.5,6.9),(-2.6,8.5),(3,9.5),(8.5,10),(8.5,11.7),(4,12.7),(-2,13),(-7.5,12.1)],
        [(11.4,10.2),(16,9.7),(20.4,8.7),(22.8,12.2),(18,13),(12.8,12.7)]]
RIVER = [(-13.4,5.6),(-11.9,3),(-11.7,-.4),(-9.8,-4),(-5.6,-5.9),(-1.2,-4.8),(2.6,-2.6),(6.6,-2.3),(9.5,-4.3),(11.6,-6.6),(14,-7.2)]
BASIN = (16.3,-4.7)
FORT = (-4.9,1.1)
LAMPS = [(-13.5,13.6),(10,11),(-.4,.6),(-7.2,-10.9),(8.8,-9.6),(-22.8,-9),(22.2,13.8)]
TREES = [(-9.4,9.9,6),(-6.8,10.4,6.6),(-3.6,10.6,6),(-.4,11,6.4),(2.6,11,5.8),(6.3,11,6.8),
         (14.6,11.2,6.6),(18.8,11,6.9)]

PLACE = dict(name="Pier 51 Playground", at=[-74.01079,40.73823], angle=-3.5, group="park",
             order=30, anchor=[-4,0,5], view=[-1.5,0,1.5,19.15,54,32], detail=62,
             area=DECK, clear=[DECK],
             pierCut=[[(-24.4,-16.9),(27.38,-16.9),(27.2,16.8),(-24.4,16.8)],
                      [(-24.4,6),(-24.4,16.8),(-31,16.8),(-31,15),(-28.9,10.6)]])


def mix(a, b, t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def smooth(path, n):
    """Points on a soft curve through the given stops."""
    out = []
    for i in range(len(path)-1):
        a,b,c,d = (path[max(0,min(len(path)-1,i+k))] for k in (-1,0,1,2))
        for j in range(n):
            t = j/n
            out.append(tuple(.5*(2*q+(r-p)*t+(2*p-5*q+4*r-s)*t*t+(3*q-p-3*r+s)*t**3)
                             for p,q,r,s in zip(a,b,c,d)))
    return out+[path[-1]]


def ribbon(m, path, lo, hi, z, tint):
    """Flat band between two offsets to the left of a path."""
    rows = []
    for i,(x,y) in enumerate(path):
        a,b = path[max(0,i-1)],path[min(len(path)-1,i+1)]
        k = hypot(b[0]-a[0],b[1]-a[1])
        nx,ny = -(b[1]-a[1])/k,(b[0]-a[0])/k
        rows.append(((x+nx*lo,y+ny*lo,z),(x+nx*hi,y+ny*hi,z)))
    for (a,b),(c,d) in zip(rows,rows[1:]):
        m.quad(a,c,d,b,tint)


def arc(x, y, r, a, b, n):
    return [(x+r*cos(a+(b-a)*i/n),y+r*sin(a+(b-a)*i/n)) for i in range(n+1)]


def curb(m, path, z, h, w, tint):
    """Low wall following a path, with a flat top."""
    for a,b in zip(path,path[1:]):
        k = hypot(b[0]-a[0],b[1]-a[1])
        m.box((a[0]+b[0])/2,(a[1]+b[1])/2,z,k+w*.35,w,h,tint,atan2(b[1]-a[1],b[0]-a[0]),bottom=False)


def railing(m, path, z, h=1.1, step=2.6, tint=STEEL, end=None):
    """Posts and rails at height z. The last point can sit at another height."""
    for j,(a,b) in enumerate(zip(path,path[1:])):
        k = hypot(b[0]-a[0],b[1]-a[1])
        e = end if end is not None and j==len(path)-2 else z
        m.beam((*a,z+h),(*b,e+h),.05 if m.detail else .08,tint,4 if m.detail else 3)
        if m.detail:
            for u in (.3,.57,.84):
                m.wire((*a,z+h*u),(*b,e+h*u),.014,tint)
        n = max(1,round(k/(step if m.detail else step*3)))
        for i in range(n):
            x,y = mix(a,b,i/n)
            m.box(x,y,z+(e-z)*i/n,.09,.09,h,tint,atan2(b[1]-a[1],b[0]-a[0]),top=False,bottom=False)


def deck(m):
    # Dark water below, piles at the edge, then one slab that eases down to the shore.
    m.cap([(-24.2,-16.8),(27.3,-16.8),(27.1,16.7),(-29.5,16.5),(-30.9,16.2),(-28.9,11),(-24.2,6.5)],.06,SHADE)
    flat = [(INLAND,p[1]) if p[0]>27 else p for p in DECK]
    m.sides(flat,D-.5,flat,D,FASCIA)
    m.cap(flat,D,CONCRETE)
    def z(x): return D+(SHORE-D)*(x-INLAND)/(27.4-INLAND)
    for a,b,tint in ((INLAND,24.6,CONCRETE),(24.6,26.2,BAND),(26.2,27.4,CONCRETE)):
        m.quad((a,-16.44,z(a)),(b,-16.44,z(b)),(b,16.3,z(b)),(a,16.3,z(a)),tint)
    # A sloping lip crosses the seam, above the map's shoreline glow.
    m.quad((27.4,-16.44,SHORE),(28.9,-16.44,.24),(28.9,16.3,.24),(27.4,16.3,SHORE),CONCRETE)
    for y,s in ((-16.44,1),(16.3,-1)):
        face = [(INLAND,y,-.3),(27.4,y,-.3),(27.4,y,SHORE),(INLAND,y,D)]
        m.quad(*(face if s>0 else face[::-1]),FASCIA)
    n = 12 if m.detail else 6
    spots = [(-22.9+45.4*i/(n-1),y) for i in range(n) for y in (-15.9,15.8)]
    k = 1 if m.detail else 2
    spots += [(-23.4,-11.6+4.3*i) for i in range(0,5,k)]+[(-25.8,9.2),(-28,12),(-29.3,14.9)]
    for x,y in spots:
        m.column(x,y,-.8,.24,D+.4,PILE,7 if m.detail else 4,cap=False)
    railing(m,[(-23.65,5.9),(-23.65,-16.15),(INLAND,-16.2),(27,-16.2)],D,end=z(27))
    railing(m,[(-19.6,16.05),(INLAND,16.05),(26.8,16.05)],D,end=z(26.8))


def prow(m):
    # Timber lookout inside a blue steel hull that climbs toward the tip.
    m.sides(LOOKOUT,D,LOOKOUT,PROW,WALL)
    m.cap(LOOKOUT,PROW,BOARDS[0])
    if m.detail:
        # Boards run parallel to the steps.
        for i in range(7):
            a,b = mix((-19.4,4.4),(-26.6,11.3),i/7),mix((-15,9),(-24.6,14.7),i/7)
            c,d = mix((-19.4,4.4),(-26.6,11.3),(i+.5)/7),mix((-15,9),(-24.6,14.7),(i+.5)/7)
            m.quad((*a,PROW+.03),(*b,PROW+.03),(*d,PROW+.03),(*c,PROW+.03),BOARDS[1])
    tip = BOW[-1]
    path = [(-21.7,5)]+(BOW if m.detail else [BOW[0],BOW[2],BOW[4],tip])+[(-26.5,15.95),(-23.4,15.4),(-20,14)]
    far = max(hypot(p[0]-tip[0],p[1]-tip[1]) for p in path)
    def top(p): return PROW+.75+.75*(1-hypot(p[0]-tip[0],p[1]-tip[1])/far)
    for a,b in zip(path,path[1:]):
        k = hypot(b[0]-a[0],b[1]-a[1])
        nx,ny = (b[1]-a[1])/k*.16,-(b[0]-a[0])/k*.16      # inward
        c,d = (a[0]+nx,a[1]+ny),(b[0]+nx,b[1]+ny)
        ox,oy = -nx*.25,-ny*.25                            # clear of the slab face
        p,q = (a[0]+ox,a[1]+oy),(b[0]+ox,b[1]+oy)
        m.quad((*q,.35),(*p,.35),(*p,top(a)),(*q,top(b)),HULL)
        m.quad((*c,PROW),(*d,PROW),(*d,top(b)),(*c,top(a)),HULL)
        m.quad((*p,top(a)),(*c,top(a)),(*d,top(b)),(*q,top(b)),SILVER)
    # Mast in a round bench.
    m.column(-23.4,11.1,PROW,1.05,.45,TIMBER,14 if m.detail else 7)
    m.column(-23.4,11.1,PROW+.45,.11,6.6,SILVER,7 if m.detail else 4,.06)
    m.beam((-24.5,10.1,PROW+4.9),(-22.3,12.1,PROW+4.9),.06,SILVER,4)
    m.column(-23.4,11.1,PROW+7.05,.14,.2,lit("ffe6b4"),6)
    m.light(-23.4,11.1,PROW+6.9,12,"ffd59a",True)
    # Broad steps down to the scalloped landing.
    dx,dy = .725,-.689
    x,y = mix((-19.8,3.3),(-14.2,9.2),.5)
    for i in range(3):
        m.box(x+dx*(.4+.75*i),y+dy*(.4+.75*i),D,7.4,.78,.8-.26*i,EDGE,atan2(5.9,5.6),bottom=False)
    if m.detail:
        m.prism([(-18.5,1.6),(-17.3,.9),(-16.3,1.5),(-15.5,1.2),(-14.6,1.9),(-14.7,3),(-13.4,3.6),(-13.4,4.8),
                 (-12.3,5.6),(-12.6,7.1),(-13.2,7.4)],D+.06,D+.19,EDGE)


def ground(m):
    m.prism(SURFACE,D,PLAY,EDGE,cap=SAFETY)
    path = smooth(RIVER,4 if m.detail else 2)
    ribbon(m,path,-1.55,-.45,RUN,BLUE)
    ribbon(m,path,-.45,.45,RUN,SAND)
    ribbon(m,path,.45,1.55,RUN,BLUE)
    # Splash basin with a deeper crescent on its east side.
    x,y = BASIN
    k = 28 if m.detail else 14
    m.cap(circle(x,y,5.5,k),RUN+.05,BLUE)
    m.cap(circle(x-.5,y-.1,4,k),RUN+.1,SAND)
    m.cap(arc(x-.5,y-.1,4,-1.9,1.5,k//2)+arc(x-1.35,y,3.7,1.35,-1.75,k//2),RUN+.15,DEEP)
    # Yellow spray mast with three arms.
    z = RUN+.1
    yellow = "f0b52e"
    n = 5 if m.detail else 3
    m.column(x-1,y+.1,z,.1,2.9,yellow,7 if m.detail else 4)
    for i,h in enumerate((2.5,2.8,2.2)):
        a = .5+i*tau/3
        p = (x-1+cos(a),y+.1+sin(a),z+h+.1)
        m.beam((x-1,y+.1,z+h-.2),p,.07,yellow,n)
        m.beam(p,(p[0]+.15*cos(a),p[1]+.15*sin(a),p[2]+.55),.07,yellow,n)
    # Pale seat wall wraps the basin and turns north to the planted entry.
    wall = smooth([(13.2,-10.8),(16.3,-11.4),(19.8,-10.4),(22,-7.9),(22.8,-4.6),(22,-.9),(20.2,2.5),(19.7,5.4),(20.6,8.6)],
                  3 if m.detail else 1)
    curb(m,wall,D,.62,.42,WALL)
    railing(m,wall[::3] if m.detail else wall[::2],D+.6,1.05,1.7,SILVER)


def cattails(m, path, step, seed=0):
    """Perimeter fence of green reeds with brown heads and a slanting band."""
    for a,b in zip(path,path[1:]):
        k = hypot(b[0]-a[0],b[1]-a[1])
        n = max(1,round(k/(step if m.detail else step*4)))
        r = .045 if m.detail else .09
        for i in range(n):
            x,y = mix(a,b,(i+.5)/n)
            h = 1.55+.38*((i*5+seed)%4)
            m.column(x,y,D,r,h,REED,3,cap=False)
            m.column(x,y,D+h,r*1.35,.5,TIPS,4 if m.detail else 3)
        m.beam((*a,D+.75),(*b,D+.95),.05 if m.detail else .08,REED,3)


def planting(m):
    for j,ring in enumerate(BEDS):
        m.prism(ring,D,D+.34,WALL,cap=BED)
        if m.detail:
            c = tuple(sum(p[k] for p in ring)/len(ring) for k in (0,1))
            for i,(a,b) in enumerate(zip(ring,ring[1:]+ring[:1])):
                for t in (.2,.6):
                    x,y = mix(mix(a,b,t),c,.24+.2*((i+j)%2))
                    shrub(m,x,y,D+.28,.5+.12*((i*3+j)%3),leaf(("8f9f55","b5a868","6f9150")[(i+int(t*5))%3]),5)
    cattails(m,[(-12.6,9.9),(-7.5,12.3),(-2,13.2),(4,12.9),(8.6,11.9)],.42)
    cattails(m,[(11.3,10.5),(12.8,12.9),(18,13.2),(23,12.4)],.42,2)
    cattails(m,[(-19.5,1.4),(-19.4,-1.4)],.42,1)
    for x,y,h in TREES:
        m.tree(x,y,D+.3,h,"honeylocust")
    # Broken ledge of rock along the west edge of the playground.
    n = 9 if m.detail else 5
    for i in range(n):
        t = i/(n-1)
        boulder(m,-19.6+.35*sin(i*2.3)+.5*t,-1.8-8.2*t,D,.75+.16*(i%3),.62+.12*(i%2),.75+.22*((i*2)%3),i,
                "9b958b","b3aca0")


def fort(m):
    # Round white fort, rising in low rings with paths between them.
    x,y = FORT
    n = 24 if m.detail else 10
    m.cap(circle(x,y,3.7,n),PLAY+.05,"aaa5a0")
    for j,(r,s,h) in enumerate(((3.7,3.25,.5),(2.6,2.15,.85))):
        a = 1.2+j*2.2
        g = a+1.1/r             # doorway through the ring
        m.prism(arc(x,y,r,g,a+tau,n)+arc(x,y,s,a+tau,g,n),PLAY,PLAY+h,WALL,cap="f0ebe0")
    m.column(x,y,PLAY,1.5,1.2,WALL,n//2,cap="c9c3b9")
    if m.detail:
        for i in range(12):
            a = tau*i/12+.1
            for r,h in ((3.47,.5),(2.37,.85)):
                m.box(x+r*cos(a),y+r*sin(a),PLAY+h,.3,.5,.22,"f7f3e9",a,bottom=False)
        railing(m,[(x+1.3*cos(tau*i/8),y+1.3*sin(tau*i/8)) for i in range(9)],PLAY+1.2,.8,1.1,SILVER)


def climber(m, x, y, turn, towers, main, accent):
    """Generic linked play platforms. The replacement units are not documented yet."""
    def at(u, v):
        return x+u*cos(turn)-v*sin(turn), y+u*sin(turn)+v*cos(turn)
    n = 4 if m.detail else 3
    nx,ny = -sin(turn)*.45,cos(turn)*.45
    for i,(u,v,h) in enumerate(towers):
        for s in (-.85,.85):
            for t in (-.85,.85):
                m.box(*at(u+s,v+t),PLAY,.16,.16,h+1.35,TIMBER,turn,bottom=False)
        m.box(*at(u,v),PLAY+h-.12,1.8,1.8,.12,"8d7f72",turn)
        for t in (-.85,.85):
            if m.detail:
                for k in range(4):
                    m.box(*at(u-.55+.37*k,v+t),PLAY+h,.2,.06,.85,main,turn,bottom=False)
            m.box(*at(u,v+t),PLAY+h+.85,1.75,.09,.12,main,turn)
        if i:
            p = towers[i-1]
            a,b = at(p[0]+.9,p[1]),at(u-.9,v)
            za,zb = PLAY+p[2]+.01,PLAY+h+.01
            w = [(a[0]-nx,a[1]-ny,za),(b[0]-nx,b[1]-ny,zb),(b[0]+nx,b[1]+ny,zb),(a[0]+nx,a[1]+ny,za)]
            m.quad(*w,accent)
            m.quad(*w[::-1],accent)
            for s in (-1,1):
                m.beam((a[0]+nx*s,a[1]+ny*s,za+.85),(b[0]+nx*s,b[1]+ny*s,zb+.85),.05,main,n)


def slide(m, a, b, tint):
    """Straight chute between two points, with raised lips and a level runout."""
    k = hypot(b[0]-a[0],b[1]-a[1])
    nx,ny = -(b[1]-a[1])/k*.32,(b[0]-a[0])/k*.32
    c = (*mix(a[:2],b[:2],.82),b[2])
    for p,q in ((a,c),(c,b)):
        w = [(p[0]-nx,p[1]-ny,p[2]),(q[0]-nx,q[1]-ny,q[2]),(q[0]+nx,q[1]+ny,q[2]),(p[0]+nx,p[1]+ny,p[2])]
        m.quad(*w,tint)
        m.quad(*w[::-1],tint)
        for s in (-1,1):
            m.beam((p[0]+nx*s,p[1]+ny*s,p[2]+.12),(q[0]+nx*s,q[1]+ny*s,q[2]+.12),.08,tint,4 if m.detail else 3)


def ladder(m, x, y, turn, tint):
    """Overhead bars between two pairs of posts."""
    def at(u, v, h):
        return x+u*cos(turn)-v*sin(turn), y+u*sin(turn)+v*cos(turn), PLAY+h
    n = 4 if m.detail else 3
    for t in (-.45,.45):
        for s in (-1.4,1.4):
            m.beam(at(s,t,0),at(s,t,2.1),.06,tint,n)
        m.beam(at(-1.4,t,2.1),at(1.4,t,2.1),.06,tint,n)
    for i in range(7 if m.detail else 0):
        m.beam(at(-1.2+.4*i,-.45,2.1),at(-1.2+.4*i,.45,2.1),.035,tint,3)


def play(m):
    navy,red = "3f6fb5","b5483f"
    climber(m,9.6,5.4,0,[(-3.4,0,1.2),(0,.5,1.7),(3.2,0,1.4)],navy,"8aa9cf")
    slide(m,(9.6,5,PLAY+1.7),(9.2,1.4,PLAY+.3),"f0c64f")
    slide(m,(13.7,5.4,PLAY+1.4),(16.9,5.1,PLAY+.3),"efe6cf")
    ladder(m,3.6,6.2,0,navy)
    climber(m,-14.9,-5,1.45,[(-1.7,0,1.1),(1.6,0,1.6)],red,"d49a80")
    slide(m,(-14.1,-6.7,PLAY+1.1),(-10.9,-7.7,PLAY+.25),"efe6cf")
    ladder(m,-17,-.6,1.45,red)
    # Sand circle with a small boat hull.
    x,y = 3.4,-7.2
    m.column(x,y,PLAY,2.1,.2,WALL,20 if m.detail else 8,cap="ecd9ac")
    m.prism([(x-1.3,y-.45),(x+.5,y-.55),(x+1.5,y),(x+.5,y+.55),(x-1.3,y+.45)],PLAY+.2,PLAY+.7,"9b6a48",cap="c9a377")


def sail(m, x, y, turn, width):
    """Two-bay white fabric canopy on steel posts and outriggers."""
    def at(u, v):
        return x+u*cos(turn)-v*sin(turn), y+u*sin(turn)+v*cos(turn)
    half,low,high = width/2,D+3.1,D+4.3
    for s in (-1,1):
        apex = (*at(s*half*.5,.1),high)
        # The middle seam sits lower, so each bay reads as its own peak.
        ring = [(*at(0,-1.9),low+.1),(*at(s*half*.5,-1.6),low+.45),(*at(s*half,-2),low),(*at(s*half*.95,.1),low+.4),
                (*at(s*half,1.5),low+.2),(*at(s*half*.5,1.5),low+.55),(*at(0,1.7),low+.35),(*at(0,0),low+.45)]
        if s<0: ring = ring[::-1]
        for a,b in zip(ring,ring[1:]+ring[:1]):
            m.tri(a,b,apex,SAIL)
            m.tri(b,a,(*apex[:2],apex[2]-.05),"dcd8cc")
    n = 4 if m.detail else 3
    for u in (-half,0,half):
        foot = at(u,2.1)
        m.box(*foot,D,.24,.24,3.6,SILVER,turn,bottom=False)
        m.beam((*foot,D+3.5),(*at(u,-1.9),low-.06+(0 if u else .1)),.07,SILVER,n)
        if m.detail:
            m.beam((*foot,D+2.5),(*at(u,.2),low+.18),.05,SILVER,4)
    m.box(*at(0,2.1),D,width+.6,.42,.55,WALL,turn,bottom=False)
    if m.detail:
        for u in (-half*.5,half*.5):
            m.box(*at(u,-.2),D+.42,half*.75,.5,.1,TIMBER,turn)
            for s in (-1,1):
                m.box(*at(u+s*half*.28,-.2),D,.1,.42,.42,STEEL,turn,bottom=False)


def lamps(m):
    n = 6 if m.detail else 4
    for x,y in LAMPS:
        m.column(x,y,D,.1,6.6,SILVER,n,.085)
        m.column(x,y,D+6.6,.15,.75,lit("ffe9c0"),n,cap=SILVER)
        m.light(x,y,D+6.6,13,"ffd59a",True)


def build(m):
    deck(m)
    prow(m)
    ground(m)
    planting(m)
    fort(m)
    play(m)
    sail(m,-10.2,-13.3,0,11)
    sail(m,6.4,-12.6,.05,10)
    for path in ([(-18.4,-10.4),(-16.3,-11.1)],[(-4.2,-11.2),(.9,-10.6)],[(12,-10.4),(13.2,-10.8)]):
        railing(m,path,D,1.2,1.5,SILVER)
    lamps(m)
