"""Pier 42 recreation deck on the East River, Lower East Side.

A concrete wharf with a synthetic soccer field, four tennis courts, four half
courts and the red steel frame kept from the old cargo shed.

Local x runs upriver along the wharf, y runs inland. Heights are above the
park lawn beside the deck.
"""
from math import asin, atan2, cos, hypot, pi, sin
from art import circle, metal

G = .85                     # concrete deck
F = G+.22                   # field on its raised curb

# City survey: river faces, yard boundary and the field.
WEST, EAST, RIVER, INLAND = -101, 92.6, -25.35, 28.7
DECK = [(WEST,-24.95),(-64.5,-25.2),(13.2,-25.35),(92.35,-24.95),(93.4,4.1),(94.1,19.25),
        (104.7,19.25),(104.7,32.2),(93.2,32.2),(93.2,INLAND),(WEST,INLAND)]
FIELD = [(-16.6,-23.35),(82.8,-22.9),(83.05,28.2),(-16.2,28)]

# Estimated divisions of the western half.
SHED = -75.6                # river-to-park line where the frame ends
SPLIT = -9.8                # fence between tennis and basketball
COURTS = [-67+13.9*i for i in range(4)]     # tennis, equal gaps between regulation courts
HOOPS = [-68.4+14.7*i for i in range(4)]    # half courts, filling the same width
NET = 9.2

CONCRETE = "cfd0d0"
COATING = "b4b6bb"          # gray coating round the courts
WALL = "a5a29b"
PILE = "817d76"
GREEN = "62ab58"
KEY = "5d7567"
PITCH_GREEN = "4b9450"       # plain paint: the turf material is floodlit at night
LINE = "f4f5ee"
RED = "b3262d"
SAFETY = "c4574d"
BLACK = metal("30363a")
MESH = "4a5255"
SLAT = "a39b8c"
STEEL = metal("b9bfc1")

PLACE = dict(name="Pier 42", at=[-73.98236,40.70994], angle=7.3, group="park", order=205,
             anchor=[0,0,5], view=[-1,3,1,17.72,54,-36], detail=100, area=DECK)


def stripe(m, a, b, z, w=.13):
    """Painted line. Ends run half a width past the points so corners meet."""
    length = hypot(b[0]-a[0],b[1]-a[1])
    x,y = (b[0]-a[0])/length*w/2,(b[1]-a[1])/length*w/2
    a,b = (a[0]-x,a[1]-y),(b[0]+x,b[1]+y)
    m.quad((a[0]+y,a[1]-x,z),(b[0]+y,b[1]-x,z),(b[0]-y,b[1]+x,z),(a[0]-y,a[1]+x,z),LINE)


def frame(m, x0, y0, x1, y1, z, w=.13):
    # Side lines stop short of the end lines, so no paint is laid twice.
    for y in (y0,y1):
        stripe(m,(x0,y),(x1,y),z,w)
    for x in (x0,x1):
        stripe(m,(x,y0+w),(x,y1-w),z,w)


def arc(m, x, y, r, a, b, n, z, w=.13):
    ring = [(a+(b-a)*i/n) for i in range(n+1)]
    for p,q in zip(ring,ring[1:]):
        m.quad(*[(x+k*cos(t),y+k*sin(t),z) for k,t in ((r-w/2,p),(r+w/2,p),(r+w/2,q),(r-w/2,q))],LINE)


def rect(m, x0, y0, x1, y1, z, tint):
    m.quad((x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z),tint)


def fence(m, path, h, z=G, step=3.05):
    """Black chain link: posts, three rails and a few hairlines for the mesh."""
    for a,b in zip(path,path[1:]):
        length = hypot(b[0]-a[0],b[1]-a[1])
        turn = atan2(b[1]-a[1],b[0]-a[0])
        rails = (h,h/2,.12) if m.detail else (h,h/2)
        for r in rails:
            m.beam((*a,z+r),(*b,z+r),.035 if m.detail else .06,BLACK,4 if m.detail else 3)
        if m.detail:
            n = round(h/.32)
            for i in range(1,n):
                if abs(i/n-.5)>.03:
                    m.wire((*a,z+h*i/n),(*b,z+h*i/n),.009,MESH)
        k = max(1,round(length/(step if m.detail else 12.2)))
        for i in range(k+1):
            x,y = a[0]+(b[0]-a[0])*i/k,a[1]+(b[1]-a[1])*i/k
            m.box(x,y,z,.09,.09,h+.06,BLACK,turn,bottom=False)


def bench(m, x, y, turn=0, w=2.3):
    """Backed park bench. It faces local -y before turning."""
    def at(u,v):
        return x+u*cos(turn)-v*sin(turn),y+u*sin(turn)+v*cos(turn)
    if not m.detail:
        m.box(*at(0,0),G+.3,w,.5,.16,SLAT,turn,bottom=False)
        return
    for u in (-.4,.4):
        m.box(*at(u*w,0),G,.07,.5,.42,STEEL,turn,bottom=False)
    for v in (-.15,.13):
        m.box(*at(0,v),G+.42,w,.22,.06,SLAT,turn,bottom=False)
    m.box(*at(0,.3),G+.6,w,.06,.3,SLAT,turn)


def table(m, x, y, turn=0):
    def at(u,v):
        return x+u*cos(turn)-v*sin(turn),y+u*sin(turn)+v*cos(turn)
    m.box(*at(0,0),G+.68,1.9,.75,.08,SLAT,turn,bottom=False)
    for s in (-1,1):
        m.box(*at(0,s*.72),G+.4,1.9,.28,.07,SLAT,turn,bottom=False)
        if m.detail:
            m.box(*at(s*.68,0),G,.09,1.5,.4,BLACK,turn,bottom=False)
            m.box(*at(s*.68,0),G+.4,.09,.12,.28,BLACK,turn,bottom=False)


def wharf(m):
    m.prism(DECK,-3,G,WALL,CONCRETE)
    # Pale coping over a shadowed wall with projecting bents on both river faces.
    south = DECK[:4]
    for a,b in list(zip(south,south[1:]))+[(DECK[3],DECK[4]),(DECK[4],DECK[5]),(DECK[5],DECK[6])]:
        w = m.wall(a,b)
        w.box(w.length/2,G-.38,w.length,.34,.4,CONCRETE,.1)
    for i in range(48 if m.detail else 24):
        x = WEST+2+(4 if m.detail else 8)*i
        m.box(x,RIVER-.12,-3,.7,.75,3.12,PILE,bottom=False)
    for i in range(10 if m.detail else 5):
        y = -22+(4.4 if m.detail else 8.8)*i
        m.box(92.6+max(0,(y+25)/29),y,-3,.8,.7,3.12,PILE,bottom=False)
    # Mooring bollards stand outside the fence.
    for i in range(10):
        x = -92+19.6*i
        m.column(x,RIVER+.35,G,.2,.42,BLACK,7 if m.detail else 4)
        if m.detail:
            m.column(x,RIVER+.35,G+.42,.31,.14,BLACK,7)
    # Two ramps lead down to the park paths.
    for x0,x1 in ((-81.6,-77.2),(84.6,89.4)):
        y0,y1 = INLAND,INLAND+7
        m.quad((x0,y0,G),(x1,y0,G),(x1,y1,.05),(x0,y1,.05),CONCRETE)
        m.quad((x1,y0,-.4),(x1,y1,-.4),(x1,y1,.05),(x1,y0,G),WALL)
        m.quad((x0,y1,-.4),(x0,y0,-.4),(x0,y0,G),(x0,y1,.05),WALL)


def soccer(m):
    m.prism(FIELD,G-.05,F,CONCRETE,PITCH_GREEN)
    z,cx,cy,l,w = F+.035,33.2,2.45,42.8,22
    x0,x1,y0,y1 = cx-l,cx+l,cy-w,cy+w
    frame(m,x0,y0,x1,y1,z)
    stripe(m,(cx,y0+.13),(cx,y1-.13),z)
    arc(m,cx,cy,9.15,0,2*pi,40 if m.detail else 20,z)
    for x,s in ((x0,1),(x1,-1)):
        for depth,half in ((16.5,20.15),(5.5,9.16)):
            for y in (cy-half,cy+half):
                stripe(m,(x+s*.13,y),(x+s*(depth-.13),y),z)
            stripe(m,(x+s*depth,cy-half),(x+s*depth,cy+half),z)
        # The arc shows only where it leaves the penalty area.
        reach = pi/2-asin(5.5/9.15)
        mid = 0 if s>0 else pi
        arc(m,x+s*11,cy,9.15,mid-reach,mid+reach,12 if m.detail else 6,z)
        goal(m,x-s*.1,cy,s)


def goal(m, x, y, s):
    r,n = (.07,5) if m.detail else (.09,3)
    ends = [(x,y+k*3.66) for k in (-1,1)]
    for e in ends:
        m.beam((*e,F),(*e,F+2.44),r,"f8f8f4",n)
        back = (e[0]-s*1.9,e[1])
        m.beam((*e,F+.06),(*back,F+.06),.045,"f8f8f4",3)
        m.beam((e[0]-s*.7,e[1],F+2.4),(*back,F+.06),.045,"f8f8f4",3)
        m.beam((*e,F+2.44),(e[0]-s*.7,e[1],F+2.4),.045,"f8f8f4",3)
    m.beam((*ends[0],F+2.44),(*ends[1],F+2.44),r,"f8f8f4",n)
    if m.detail:
        for i in range(13):
            v = y-3.66+.61*i
            m.wire((x-s*.7,v,F+2.4),(x-s*1.9,v,F+.06),.008,"eef0ec")
        for i in range(5):
            t = i/4
            u = x-s*(.7+1.2*t)
            m.wire((u,y-3.66,F+2.4-2.34*t),(u,y+3.66,F+2.4-2.34*t),.008,"eef0ec")


def tennis(m, x):
    """Regulation doubles court, 10.97 by 23.77 m, with the net across x."""
    z = G+.055
    a,b,half = 5.485,4.115,11.885
    rect(m,x-a-.25,NET-half-.25,x+a+.25,NET+half+.25,z,GREEN)
    z += .035
    frame(m,x-a+.06,NET-half+.06,x+a-.06,NET+half-.06,z)
    for s in (-1,1):
        stripe(m,(x+s*b,NET-half+.26),(x+s*b,NET+half-.26),z)
        stripe(m,(x-b+.2,NET+s*6.4),(x+b-.2,NET+s*6.4),z)
    stripe(m,(x,NET-6.2),(x,NET+6.2),z)
    # Dark net with its white tape.
    m.box(x,NET,G+.1,12.6,.05,.82,"4a5557",bottom=False,top=False)
    m.box(x,NET,G+.92,12.6,.07,.09,LINE)
    for s in (-1,1):
        m.box(x+s*6.35,NET,G,.12,.12,1.1,BLACK,bottom=False)


def hoops(m, x):
    """Half court with its hoop on the park side and the arc opening to the river."""
    z,w,top,low = G+.055,6.95,SPLIT-.65,-20.5
    rect(m,x-w,low,x+w,top,z,GREEN)
    rim = top-1.6
    line = z+.07
    # Key and free throw circle in darker paint.
    rect(m,x-1.83,top-5.8,x+1.83,top-.2,z+.035,KEY)
    n = 12 if m.detail else 6
    m.cap([(x+1.83*cos(pi+pi*i/n),top-5.8+1.83*sin(pi+pi*i/n)) for i in range(n+1)],z+.035,KEY)
    frame(m,x-w+.06,low+.06,x+w-.06,top-.06,line,.12)
    for s in (-1,1):
        stripe(m,(x+s*1.83,top-5.65),(x+s*1.83,top-.25),line,.1)
    stripe(m,(x-1.7,top-5.8),(x+1.7,top-5.8),line,.1)
    arc(m,x,top-5.8,1.83,pi,2*pi,n,line,.1)
    reach = 6.02
    for s in (-1,1):
        stripe(m,(x+s*reach,rim-.1),(x+s*reach,top-.25),line,.1)
    arc(m,x,rim,reach,pi,2*pi,24 if m.detail else 12,line,.1)
    # Post on the fence line with a clear board and orange rim.
    m.box(x,SPLIT-.3,G,.2,.2,3.95,BLACK,bottom=False)
    for h in (2.9,3.7):
        m.beam((x,SPLIT-.3,G+h),(x,rim+.42,G+h+.05),.06,BLACK,4 if m.detail else 3)
    m.box(x,rim+.38,G+2.9,1.83,.05,1.07,"dfe6e6")
    if m.detail:
        m.edge([(x-.3,rim+.34),(x+.3,rim+.34)],G+3.35,.03,"d6532f",3)
        ring = circle(x,rim,.23,10)
        m.edge(ring,G+3.05,.025,"e0562c",3)
        for p in ring[::2]:
            m.wire((*p,G+3.05),(x+(p[0]-x)*.55,rim+(p[1]-rim)*.55,G+2.62),.008,"f3f3ee")


def shed(m):
    """Open steel frame of the old cargo shed: four bents under a shallow gable."""
    eave,ridge = G+7.6,G+9.6
    y0,y1 = -22,27.6
    mid = (y0+y1)/2
    bents = [-100.2+8.05*i for i in range(4)]
    def roof(y):
        return ridge-(ridge-eave)*abs(y-mid)/(mid-y0)
    for x in bents:
        for y in (y0,mid,y1):
            m.box(x,y,G,.42,.5,roof(y)-G-.3,RED,bottom=False,top=False)
            for s in (-1,1):
                if y0<y+s<y1:
                    m.beam((x,y,roof(y)-2.3),(x,y+s*2.4,roof(y+s*2.4)-.5),.13,RED,4 if m.detail else 3)
        for a,b in ((y0-.4,mid),(mid,y1+.4)):
            za,zb = roof(a),roof(b)
            p = [(a,za-.75),(b,zb-.75),(b,zb),(a,za)]
            for s in (-1,1):
                f = [(x+s*.17,y,z) for y,z in p]
                m.quad(*(f if s>0 else f[::-1]),RED)
            for i,j in ((0,1),(3,2)):
                f = [(x-.17,*p[i]),(x+.17,*p[i]),(x+.17,*p[j]),(x-.17,*p[j])]
                m.quad(*(f if i else f[::-1]),RED)
    # Purlins carry past the end bents. The roof sheeting is gone.
    n = 26 if m.detail else 14
    for i in range(n+1):
        y = y0-.2+(y1-y0+.4)*i/n
        m.box((bents[0]+bents[-1])/2,y,roof(y)+.01,bents[-1]-bents[0]+1,.16 if m.detail else .2,.2,RED,bottom=m.detail)
    for y in (y0,mid,y1):
        for a,b in zip(bents,bents[1:]):
            m.box((a+b)/2,y,roof(y)-1,b-a-.36,.2,.32,RED)
            if m.detail:
                for x,s in ((a,1),(b,-1)):
                    m.beam((x+s*.15,y,roof(y)-2.4),(x+s*1.7,y,roof(y)-.95),.09,RED,4)


def fitness(m):
    m.prism([(-99.6,8.5),(-82.8,8.5),(-82.8,23.6),(-99.6,23.6)],G-.02,G+.06,CONCRETE,SAFETY)
    z = G+.06
    r,n = (.05,5) if m.detail else (.08,3)
    # Plain pull-up frames, parallel bars and a sit-up bench.
    for x in (-96.5,-93.9,-91.3):
        m.beam((x,20.8,z),(x,20.8,z+2.4),r,STEEL,n)
    m.beam((-96.5,20.8,z+2.35),(-91.3,20.8,z+2.35),r,STEEL,n)
    for y in (12.6,13.2):
        for x in (-96.8,-94.4):
            m.beam((x,y,z),(x,y,z+1.25),r,STEEL,n)
        m.beam((-97,y,z+1.25),(-94.2,y,z+1.25),r,STEEL,n)
    for x,y in ((-88.4,19.6),(-85.4,16.2),(-88.8,12)):
        m.box(x,y,z,.22,.22,1.75,STEEL,bottom=False)
        m.box(x+.7,y,z+.42,1.1,.36,.1,BLACK)
        if m.detail:
            m.beam((x,y-.5,z+1.5),(x,y+.5,z+1.5),.04,BLACK,4)
            m.beam((x+.7,y,z),(x+.7,y,z+.42),.06,STEEL,4)


def build(m):
    wharf(m)
    # Gray coating under both sets of courts.
    rect(m,SHED+.3,-20.9,-16.75,INLAND-.3,G+.025,COATING)
    soccer(m)
    for x in COURTS:
        tennis(m,x)
    for x in HOOPS:
        hoops(m,x)
    shed(m)
    fitness(m)
    # Fences: tall ones hold balls off the river and the park.
    edge = .75
    fence(m,[(WEST+.15,INLAND-.15),(WEST+.15,RIVER+edge+.2),(-17.2,RIVER+edge+.05)],2.4)
    fence(m,[(-16.6,-23.95),(82.9,-23.7)],4.9)
    fence(m,[(82.9,-23.7),(91.9,-24.2),(92.95,4.1),(93.6,19.9),(104.4,19.9),(104.4,31.9),(93.5,31.9)],2.4)
    fence(m,[(WEST+.15,INLAND-.15),(-81.9,INLAND-.15)],2.4)
    fence(m,[(-76.9,INLAND-.15),(-16.4,INLAND-.15)],3)
    fence(m,[(-16.4,INLAND-.15),(83.3,INLAND-.15)],4.9)
    fence(m,[(SHED+.2,SPLIT),(-17,SPLIT)],3)
    fence(m,[(SHED+.2,SPLIT),(SHED+.2,INLAND-.3)],3)
    fence(m,[(-16.85,-20.6),(-16.85,INLAND-.3)],3)
    fence(m,[(83.3,-20.5),(83.3,INLAND-.3)],3)
    # Seating along the river, under the frame and on the upriver terrace.
    for i in range(9):
        bench(m,-71.5+6.2*i,-23.1)
    for y in (-14,-10.6,-1,2.4):
        bench(m,91.2+(y+25)/29,y,pi/2)
    for x in (-95.8,-87.4):
        for y in (-18.4,-12.2,-6,.2):
            table(m,x,y,.06*(1 if y>-10 else -1))
    for x in (96.6,101.4):
        for y in (23.2,28.6):
            table(m,x,y)
