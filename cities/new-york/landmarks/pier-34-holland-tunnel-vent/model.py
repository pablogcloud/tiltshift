"""Pier 34. The Holland Tunnel's New York river ventilation building and the
two narrow decks that tie it to the Hudson River Park bulkhead.

Local x runs along the fingers toward Manhattan, y toward Pier 40. The origin
is the middle of the tower. Heights are above the river.
"""
from math import atan2, cos, hypot, pi, sin
from art import ashlar, brick, lit, metal, room_window

G = 1.5                  # deck, eased down to meet the map's flat shore
W, L, END = 7.34, 16.28, 7.25   # half width, half length, inner edge of the end blocks
LEDGE, MID, BRICK, TOP = G+12, G+32.6, G+36.6, G+39.3

BUFF = brick("cdb68d")
BAY = brick("bfa780")         # recessed wall behind the louvers
DARKBAY = brick("9d8366")     # brown brick behind the end windows
RIB = brick("d6c199")
STONE = ashlar("ddd2b6")
STAIN = ashlar("c3cdb4")      # copper wash below the screens
CONCRETE = ashlar("cfc4a4")
SCREEN = metal("5b4239")
SEAM = metal("735649")
SHAFT = "2b2d31"
LOUVER = metal("4b4c4b")
SLAT = metal("77756c")
COPPER = metal("86b09c")
ROOF = "c6bca8"
STEEL = metal("b9bfbf")
WHITE = "eeefeb"
TIMBER = "69594c"
TIMBERS = "84725f"
SOUTHDECK = "d9d4c7"
NORTHDECK = "c9b99f"
PLATFORM = "d6ccba"
FASCIA = "aaa59a"
PILE = "5d564e"
BENCH = "94704f"

PLAT = [(-17.24,-24.22),(-15.46,-25.42),(11.62,-26.44),(13.8,-25.98),(15.82,-23.98),(16.2,-15.77),
        (16.67,15.26),(17.19,24.79),(16.43,26.23),(14.87,27.27),(13.88,27.53),(-14.55,27.09),
        (-16.41,25.99),(-17.65,23.87),(-18.19,-21.1)]
NORTH_S = [(16.67,15.26),(20,19.22),(286.08,19.22)]
NORTH_N = [(17.19,24.79),(286.03,24.95)]
SOUTH_S = [(15.82,-23.98),(17.99,-25.54),(161.12,-26.51),(234.53,-27.36),(249.94,-29.04),
           (260.14,-31.1),(270.21,-33.65),(285.32,-39)]
SOUTH_N = [(16.2,-15.77),(20.19,-19.29),(124.41,-20.44),(224.36,-21),(241.29,-21.82),(252.47,-23.37),
           (263.47,-25.71),(274.38,-28.82),(285.49,-32.77)]

# One tight cut for the platform and two for the loop as far as the bulkhead.
LOOP = [[(-19,-27),(19,-27),(19,28.2),(-19,28.2)],
        [(19,-27.6),(200,-27.6),(200,25.6),(19,25.6)],
        [(200,-27.6),(285.4,-39.3),(286.1,25.6),(200,25.6)]]

# The NJ centerlines are named I- 78, and the NYC roadbeds overlap
# them mid-river. Follow both tubes to the platform in local metres.
# Only cut roads here. The shore, pier decks and water must stay intact.
TUNNEL = [
    [(-1380, 48), (-990, 52), (-990, 112), (-1380, 116)],
    [(-990, 52), (0, -24), (0, 24), (-990, 112)],
]

PLACE = dict(name="Pier 34", at=[-74.01495243,40.7265447], angle=-7.2, group="attraction",
             view=[30,-2,13,18.55,62,38], anchor=[0,0,TOP+1], detail=450,
             area=PLAT[:5]+SOUTH_S[1:]+SOUTH_N[::-1][:-1]+[(16.2,-15.77),(16.67,15.26)]
                  +NORTH_S[1:]+NORTH_N[::-1]+PLAT[8:],
             replace=[[(-9,-17),(9,-17),(9,19),(-9,19)]],
             pierCut=LOOP, roadCut=LOOP + TUNNEL, outlineCut=LOOP, clear=LOOP)


def lerp(a, b, t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def on(path, x):
    """Point on a mostly eastward line at a given x, with its heading."""
    for a,b in zip(path,path[1:]):
        if a[0]<=x<=b[0]:
            return (*lerp(a,b,(x-a[0])/(b[0]-a[0])),atan2(b[1]-a[1],b[0]-a[0]))
    raise ValueError(x)


# ---- tower ---------------------------------------------------------------

def louver(m, wall, s, z, w, h, out=.05):
    wall.panel(s,z,w,h,LOUVER,out)
    if m.detail:
        n = max(2,round(h/.72))
        for i in range(n):
            wall.panel(s,z+(i+.3)*h/n,w,.24,SLAT,out+.04)


def stack(m, sx, sy, covered):
    """A brown ribbed screen round one exhaust or intake shaft."""
    x0,x1 = sorted((sx*W,sx*1.85))
    y0,y1 = sorted((sy*L,sy*(END+.15)))
    ring = [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    t = .3
    hole = [(x0+t,y0+t),(x1-t,y0+t),(x1-t,y1-t),(x0+t,y1-t)]
    m.sides(ring,BRICK,ring,TOP,SCREEN)
    m.cap(ring,TOP,SEAM,holes=[hole[::-1]])
    m.sides(hole[::-1],BRICK+.4,hole[::-1],TOP,SHAFT)
    m.cap(hole,BRICK+.4,SHAFT)
    cx,cy = (x0+x1)/2,(y0+y1)/2
    if covered:
        m.box(cx,cy,BRICK+.4,3.2,6.2,1.7,"a9aaa5",top="c4c5bf",bottom=False)
    else:
        for k in (-1,0,1):
            m.box(cx,cy+k*2.1,TOP-.62,x1-x0-2*t,.24,.3,"a6aaa8",bottom=False)
    if m.detail:
        for wall in m.walls(ring):
            n = round(wall.length/.95)
            for i in range(1,n):
                wall.panel(i*wall.length/n,BRICK+.12,.12,TOP-BRICK-.3,SEAM,.045)


def tower(m):
    # Flared concrete foot, set back beneath the brick.
    foot = [(-5.3,-14.1),(5.3,-14.1),(5.3,14.1),(-5.3,14.1)]
    neck = [(-6.1,-15.1),(6.1,-15.1),(6.1,15.1),(-6.1,15.1)]
    m.prism(foot,G,G+4.7,CONCRETE,cap=False,roof=neck)
    body = [(-W,-L),(W,-L),(W,L),(-W,L)]
    m.cap(body[::-1],G+4.7,"a99f86")
    m.sides(body,G+4.7,body,LEDGE,BUFF)
    for s in (-1,1):      # shadowed service recess at each end
        a,b = ((-1.7,-14.55),(1.7,-14.55)) if s<0 else ((1.7,14.55),(-1.7,14.55))
        m.box(0,s*14.5,G,3.4,1.2,3.9,"6f675a",bottom=False)
        if m.detail:
            w = m.wall((a[0],s*15.1),(b[0],s*15.1))
            w.panel(1,G,1.3,2.4,"4c5355",.04)
            w.panel(2.6,G,.35,3.8,"3e4040",.04)
    lip = [(-W-.12,-L-.12),(W+.12,-L-.12),(W+.12,L+.12),(-W-.12,L+.12)]
    m.prism(lip,LEDGE,LEDGE+.5,STONE,bottom=True)
    if m.detail:
        m.prism(lip,G+4.6,G+5,STONE,cap=False,bottom=False)

    # Two full-width end blocks stand above a slightly recessed centre.
    z = LEDGE+.5
    for s in (-1,1):
        y0,y1 = sorted((s*END,s*L))
        ring = [(-W,y0),(W,y0),(W,y1),(-W,y1)]
        m.sides(ring,z,ring,BRICK-1.5,BUFF)
        m.prism(ring,BRICK-1.5,BRICK,STAIN,cap=ROOF)
    c = W-.45
    centre = [(-c,-END),(c,-END),(c,END),(-c,END)]
    for a,b in ((centre[1],centre[2]),(centre[3],centre[0])):
        w = m.wall(a,b)
        w.panel(w.length/2,z,w.length,MID-z,BAY,0)
        for i in range(3):
            s = w.length/2+(i-1)*4.9
            louver(m,w,s,z+.2,3.6,3.7)
            louver(m,w,s,G+18,3.6,10.2)
            w.panel(s,G+16.7,3.6,.55,STONE,.05)
        for s in (.72,4.8,9.7,13.78):
            w.box(s,z,1 if 1<s<13 else .7,.36,G+28.7-z,RIB,.12)
        w.box(w.length/2,G+29.4,w.length,.4,.7,STONE,.1)
        louver(m,w,w.length/2,G+30.4,w.length-.3,1.75)
        w.box(w.length/2,MID-.3,w.length,.6,.42,SCREEN,.1)
        if m.detail:
            for i in range(15):   # small blind arcade under the stone band
                w.arch(w.length*(i+.5)/15,G+28.75,.5,.6,"a58d68",.06,4)

    # Shallow copper roofs drop to a flat roof with one framed vent.
    m.cap([(-3.7,-END),(3.7,-END),(3.7,END),(-3.7,END)],MID,ROOF)
    for s in (-1,1):
        low,high = s*(c-.1),s*3.7
        q = ((low,-END,MID+.1),(low,END,MID+.1),(high,END,MID+1),(high,-END,MID+1))
        m.quad(*(q if s<0 else q[::-1])[::-1],COPPER)
        q = ((high,-END,MID),(high,END,MID),(high,END,MID+1),(high,-END,MID+1))
        m.quad(*(q if s<0 else q[::-1]),"b3a88f")
        if m.detail:
            for i in range(1,12):
                y = -END+i*2*END/12
                m.beam((low,y,MID+.13),(high,y,MID+1.03),.045,"6f9a88",3)
    m.box(0,3.7,MID,1.9,2.2,1.5,"8d9290",top="a4a8a5",bottom=False)
    if m.detail:
        for x in (-1.7,1.7):
            for y in (2,5.4):
                m.box(x,y,MID,.16,.16,2.3,"6d706e",bottom=False)
            m.box(x,3.7,MID+2.2,.16,3.56,.16,"6d706e")
        for y in (2,5.4):
            m.box(0,y,MID+2.2,3.56,.16,.16,"6d706e")

    for sx in (-1,1):
        for sy in (-1,1):
            stack(m,sx,sy,(sx,sy)==(-1,1))
    for s in (-1,1):       # guard rail and masts between each pair of stacks
        for h in (.55,1.1):
            m.beam((-1.85,s*(L-.2),BRICK+h),(1.85,s*(L-.2),BRICK+h),.045,STEEL,3)
    m.column(.8,-10.4,BRICK,.07,3.2,STEEL,5)
    m.column(-3.2,-8,TOP,.05,.9,STEEL,4)

    # End walls. A brown window strip runs between two pairs of narrow channels.
    for a,b in (((-W,-L),(W,-L)),((W,L),(-W,L))):
        w = m.wall(a,b)
        mid = w.length/2
        w.panel(mid,z,3.1,G+28.4-z,DARKBAY,.04)
        w.panel(mid,G+28.4,3.1,.4,STONE,.06)
        w.panel(mid,G+30,3.1,.8,STONE,.06)
        for h in (9.4,15.2,21.4,27) if m.detail else (9.4,21.4):
            w.panel(mid,G+h-.85,1.6,1.7,STONE,.07)
        for h in (9.4,15.2,21.4,27):
            w.panel(mid,G+h-.7,1.3,1.4,room_window("5c686c",*w.pt(mid,G+h-.7)),.1)
        for s in (1.65,3.75,w.length-3.75,w.length-1.65):
            w.panel(s,z,.75,BRICK-1.5-z,"b89f77",.04)
            w.panel(s,G+30,.75,.8,STONE,.07)
            if m.detail:
                w.panel(s,G+17,.75,.45,STONE,.07)
                w.panel(s,BRICK-1.5,.75,1.4,"a9b79e",.04)
    # Side walls of the end blocks carry three slim ribs.
    for sx in (-1,1):
        for sy in (-1,1):
            y0,y1 = sorted((sy*END,sy*L))
            w = m.wall((W,y0),(W,y1)) if sx>0 else m.wall((-W,y1),(-W,y0))
            for k in (-1,0,1):
                s = w.length/2+1.75*k
                w.box(s,z,.95,.28,BRICK-.4-z,RIB,.06)
                if m.detail:
                    w.panel(s,G+30,.75,.8,STONE,.24)
                    w.panel(s,G+17,.75,.45,STONE,.24)
                    flood(m,w,s)
    for a,b in (((-W,-L),(W,-L)),((W,L),(-W,L))):
        w = m.wall(a,b)
        if m.detail:
            for s in (1.65,3.75,w.length-3.75,w.length-1.65):
                flood(m,w,s)
    for a,b in (((W,-L),(W,L)),((-W,L),(-W,-L))):
        w = m.wall(a,b)
        for k in (-1,0,1):
            w.panel(w.length/2+4.9*k,G+8.7,1.35,1.6,LOUVER,.05)
            if m.detail:
                for i in range(3):
                    w.panel(w.length/2+4.9*k,G+8.95+.5*i,1.35,.14,SLAT,.08)


def flood(m, wall, s):
    """A pair of ledge floodlights aimed up the brick."""
    wall.box(s,LEDGE+.5,.12,.12,.45,"777a78",.42)
    wall.box(s,LEDGE+.95,.8,.42,.36,"d9dad5",.5,lit("ffe2ad"))


# ---- decks ---------------------------------------------------------------

def railing(m, path, step=4.6, h=1.12):
    for a,b in zip(path,path[1:]):
        length = hypot(b[0]-a[0],b[1]-a[1])
        turn = atan2(b[1]-a[1],b[0]-a[0])
        m.beam((*a,G+h),(*b,G+h),.055 if m.detail else .1,STEEL,4 if m.detail else 3)
        if m.detail:
            for z in (.35,.72):
                m.wire((*a,G+z),(*b,G+z),.022,"b4baba")
        n = max(1,round(length/(step if m.detail else 23)))
        for i in range(n):
            m.box(*lerp(a,b,i/n),G,.13,.2,h,STEEL,turn,top=False,bottom=False)
    m.box(*b,G,.13,.2,h,STEEL,turn,bottom=False)


def side(m, path, low, tint):
    for a,b in zip(path,path[1:]):
        m.quad((*a,low),(*b,low),(*b,G),(*a,G),tint)


def bents(m, south, north, xs):
    """Broad concrete caps on short pile clusters."""
    for x in xs:
        a,b = on(south,x),on(north,x)
        cx,cy = (a[0]+b[0])/2,(a[1]+b[1])/2
        turn = (a[2]+b[2])/2
        width = (b[1]-a[1])*cos(turn)+1.3
        m.box(cx,cy,G-1.2,5.6,width,.78,FASCIA,turn)
        for u in (-1.8,1.8) if m.detail else (0,):
            for v in (-.36,0,.36) if m.detail else (-.3,.3):
                px,py = cx+u*cos(turn)-v*width*sin(turn),cy+u*sin(turn)+v*width*cos(turn)
                m.column(px,py,-1.2,.3,G+.1,PILE,6 if m.detail else 3,cap=False)


def park_lamp(m, x, y, toward):
    """White park lamp with a short arm and a shallow shade."""
    h = 4.7
    m.column(x,y,G,.09,h,WHITE,6 if m.detail else 3,.06,cap=False)
    tip = y+toward*.95
    m.beam((x,y,G+h),(x,tip,G+h+.12),.05,WHITE,4 if m.detail else 3)
    m.column(x,tip,G+h-.28,.42,.3,WHITE,8 if m.detail else 4,.12)
    m.cap([(x+.3*cos(i*pi/3),tip-.3*sin(i*pi/3)) for i in range(6)],G+h-.29,lit("fff0d2"))
    m.light(x,tip,G+h-.4,10,"ffd29a",True)


def road_lamp(m, x, y, dx, dy, h=8.4):
    """Tall service lamp with a curved arm."""
    m.column(x,y,G,.12,h-1.3,STEEL,6 if m.detail else 3,.08,cap=False)
    pts = [(0,h-1.3),(.25,h-.55),(.85,h-.1),(1.7,h)]
    if not m.detail:
        pts = [pts[0],pts[-1]]
    m.rail([(x+dx*u,y+dy*u,G+v) for u,v in pts],.06,STEEL,4 if m.detail else 3)
    m.box(x+dx*2,y+dy*2,G+h-.08,.75,.32,.16,STEEL,atan2(dy,dx),bottom=False)
    m.box(x+dx*2,y+dy*2,G+h-.13,.6,.26,.05,lit("ffe6b8"),atan2(dy,dx))
    m.light(x+dx*2,y+dy*2,G+h-.3,14,"ffd29a",True)


def gate(m, a, b):
    """Chain-link security fence across a finger."""
    m.beam((*a,G+2.5),(*b,G+2.5),.05,STEEL,3)
    n = 4 if m.detail else 1
    for i in range(n+1):
        m.box(*lerp(a,b,i/n),G,.12,.12,2.6,STEEL,bottom=False)
    if m.detail:
        for z in (.2,.8,1.4,2):
            m.wire((*a,G+z),(*b,G+z),.018,"a7adad")


def decks(m):
    m.cap(PLAT,G,PLATFORM)
    m.cap(NORTH_S+NORTH_N[::-1],G,NORTHDECK)
    m.cap(SOUTH_S+SOUTH_N[::-1],G,SOUTHDECK)
    # Weathered timber fender round the platform, down past the waterline.
    rim = PLAT[7:]+PLAT[:5]
    side(m,rim,-1,TIMBER)
    side(m,PLAT[5:7],-1,TIMBER)
    for a,b in zip(rim,rim[1:]):
        w = m.wall(a,b)
        w.box(w.length/2,G-.12,w.length,.3,.34,"b7ab96",.05)
        if m.detail:
            for i in range(int(w.length/1.9)):
                w.box((i+.5)*w.length/int(w.length/1.9),-1,.42,.34,G+.75,TIMBERS,.14)
    # Thin concrete decks on both fingers.
    for path in (NORTH_S,SOUTH_S):
        side(m,path,G-.5,FASCIA)
    for path in (NORTH_N,SOUTH_N):
        side(m,path[::-1],G-.5,FASCIA)
    m.cap((NORTH_S+NORTH_N[::-1])[::-1],G-.5,"77736b")
    m.cap((SOUTH_S+SOUTH_N[::-1])[::-1],G-.5,"77736b")
    xs = [28+15.2*i for i in range(17)]
    bents(m,NORTH_S,NORTH_N,xs)
    bents(m,SOUTH_S,SOUTH_N,xs)

    inset = lambda path,d: [(x,y+d) for x,y in path]
    railing(m,inset(NORTH_S[1:],.18))
    railing(m,inset(NORTH_N,-.18))
    railing(m,inset(SOUTH_S[1:],.18))
    railing(m,inset(SOUTH_N[1:],-.18))
    railing(m,[lerp(p,(0,0),.012) for p in rim],h=1)
    railing(m,[(16,-15.7),(16.45,15.2),(19.9,19.35)],h=1)
    railing(m,[(16,-15.7),(20.1,-19.4)],h=1)
    gate(m,(21.5,19.3),(21.5,24.7))
    gate(m,(21.5,-25.4),(21.5,-19.4))
    gate(m,(29.2,-25.5),(29.2,-19.5))

    for i in range(17):
        x = 35.6+15.2*i
        park_lamp(m,x,on(SOUTH_N,x)[1]-.35,-1)
    for i in range(9):
        road_lamp(m,31+30.4*i,19.55,0,1)
    for x,y,dx,dy in ((-16.4,-14,1,0),(-16.4,14,1,0),(0,-25.2,0,1),(0,26.6,0,-1),(15.4,0,-1,0)):
        road_lamp(m,x,y,dx,dy,7.4)
    for i in range(8):
        for u in (-1.6,1.6):
            x = 43.2+30.4*i+u
            _,y,turn = on(SOUTH_N,x)
            if m.detail:
                m.box(x,y-1,G+.4,2.5,.62,.1,BENCH,turn)
                for v in (-.85,.85):
                    m.box(x+v,y-1+v*sin(turn),G,.1,.5,.4,STEEL,turn,top=False,bottom=False)
            else:
                m.box(x,y-1,G,2.5,.62,.5,BENCH,turn,bottom=False)


def platform(m):
    # Bare flagpole, blank notice panel, trailer and two service cabinets.
    m.column(-15.7,-22.6,G,.15,15.5,WHITE,7 if m.detail else 4,.08)
    m.column(-15.7,-22.6,G+15.5,.24,.3,"55504a",6 if m.detail else 4)
    turn = -.5
    m.box(-13.6,-24.3,G+1.5,3.4,.12,2.2,WHITE,turn)
    for s in (-1.3,1.3):
        m.box(-13.6+s*cos(turn),-24.3+s*sin(turn)+.1,G,.14,.14,1.5,STEEL,turn,bottom=False)
    m.box(10.6,-5,G+.45,2.2,5.4,2.3,"b8443a",top="cb5a4c")
    m.box(13.3,24.4,G,2,1.5,1.7,WHITE,bottom=False)
    m.box(13.2,-23.6,G,1.4,1.4,1.7,WHITE,bottom=False)
    if m.detail:
        for y in (-6.6,-3.4):
            m.box(10.6,y,G,2.1,.7,.45,"383a3c",bottom=False)
        # Low clusters of deck floodlights face the tower.
        for x,y in ((-15.6,-6),(-15.6,6),(-6,-24),(5,-24.4),(14.8,8),(14.8,-9)):
            along = (0,1) if abs(x)>10 else (1,0)
            for k in (-.8,0,.8):
                m.box(x+along[0]*k,y+along[1]*k,G,.1,.1,.8,"777a78",bottom=False)
                m.box(x+along[0]*k,y+along[1]*k,G+.8,.5,.5,.45,"dcddd8",top=lit("ffe2ad"))
        # Stubs of the demolished shipping pier. Positions are illustrative.
        for i in range(34):
            x = 48+6.2*i+2.2*sin(i*2.7)
            y = 6*sin(i*1.9)+(-7 if i%3 else 5)
            m.column(x,y,-1,.17,1.45+.3*sin(i*4.1),PILE,5)


def build(m):
    tower(m)
    decks(m)
    platform(m)
