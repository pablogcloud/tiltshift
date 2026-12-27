"""Pier 78, the tour-boat pier at the foot of West 38th Street.

Local x runs from the Hudson toward Twelfth Avenue, y toward Pier 79.
Heights are above the river. The map's shore is flatter than the real one, so
the deck sits lower than its surveyed level and slopes down to the sidewalk.
"""
from math import atan2, cos, hypot, pi, sin
from art import glass, lit, metal, pavers, room_window, standing_seam, shingle

DECK = 1.05             # level part of the pier
CURB = .52              # street edge
SLAB = .6               # old rail ramp where it meets the canopy
FLOAT = .62             # floating landing
BREAK, STREET = 12.5, 24.

ASPHALT = "797c7f"
PATCH = "878a8c"
CONCRETE = "b9b4aa"
WET = "8c8a80"
TIMBER = "8b8f73"       # weathered green-gray piles
WALE = "6f6a5a"
PILE = "655e54"
WHITE = "f1f0ea"
MESH = "d5d8d6"
WALL = "e9e8e2"
ROOF = standing_seam("dcdbd3")
DARKROOF = shingle("525960")
NAVY = "2c3b52"
CANVAS = "f3f1ea"
SEAM = "d6d3ca"
ALU = metal("bfc6c9")
STEEL = metal("8d979c")
BLACK = metal("30353a")
PANE = "52697a"
GREEN = "4f9a6b"
TURF = "4d9a5c"
PALE = pavers("e4e3dd")
PINK = "d8589a"

WEST = [(-19.5,15),(-19.4,11.8),(-19.1,8.5),(-18.8,1.7),(-19.1,-4.2),(-18.2,-4.2),(-18.3,-9.1)]
MAIN = [(-3.55,-2.75),(11.7,-2.75),(11.7,9.55),(-3.55,9.55)]
CANOPY = (6.7,23.65,-17.5,-11.4)
RAMP = (-16.6,6.7,-17.2,-11.7)

PLACE = dict(name="Pier 78", at=[-74.004005,40.759685], angle=-29.3, group="attraction",
             order=30, anchor=[4,3.4,8.5], view=[-5,0,2,18.95,56,76], detail=70,
             area=WEST+[(12.4,-9),(6.7,-11.4),(6.7,-17.5),(23.7,-17.5),(24,13.3),(21.1,15.1)],
             # One tight mask per survey building: main building, kiosk, canopy.
             replace=[[4.1,3.4,15.4,12.5],[19.95,-4.75,6.4,5.2],[15.15,-14.5,17.2,6.3]],
             pierCut=[[(-36,7.5),(-18.6,7.5),(-18.6,15.3),(-36,15.3)],
                      [(-19.7,-9.3),(24.2,-9.3),(24.2,15.3),(-19.7,15.3)],
                      [(6.8,-19),(24.5,-19),(24.5,-8.8),(6.8,-8.8)]])


def grade(x):
    return DECK+(CURB-DECK)*max(0,min(1,(x-BREAK)/(STREET-BREAK)))


def sloped(m, ring, tint, lift=0):
    a = [(*p,grade(p[0])+lift) for p in ring]
    m.quad(*a,tint)


def face(m, a, b, drop, tint):
    m.quad((*a,grade(a[0])-drop),(*b,grade(b[0])-drop),(*b,grade(b[0])),(*a,grade(a[0])),tint)


def deck(m):
    m.cap(WEST+[(BREAK,-9),(BREAK,15)],DECK,ASPHALT)
    sloped(m,[(BREAK,-11.3),(STREET,-11.3),(STREET,13.3),(BREAK,13.3)],ASPHALT)
    sloped(m,[(BREAK,13.3),(21.3,13.3),(21.1,15.1),(BREAK,15)],ASPHALT)
    rim = WEST+[(BREAK,-9),(BREAK,-11.3),(STREET,-11.3)]
    for a,b in zip(rim,rim[1:]):
        face(m,a,b,.5,CONCRETE)
    rim = [(STREET,13.3),(21.3,13.3),(21.1,15.1),(BREAK,15),(-19.5,15)]
    for a,b in zip(rim,rim[1:]):
        face(m,a,b,.5,CONCRETE)
    # Shaded void behind the outer pile row.
    m.sides([(-18.2,-8.2),(20.5,-8.2),(20.5,14.2),(-18.2,14.2)],-.3,
            [(-18.2,-8.2),(20.5,-8.2),(20.5,14.2),(-18.2,14.2)],.58,"4b4a47")
    n = 14 if m.detail else 7
    for i in range(n):
        x = -17.6+28.8*i/(n-1)
        for y in (-8.75,14.72):
            m.column(x,y,-.6,.2,DECK+.02,PILE,6 if m.detail else 4,cap=False)
    for i in range(7 if m.detail else 4):
        m.column(-18.55,-7.8+21.6*i/(6 if m.detail else 3),-.6,.2,DECK+.02,PILE,6 if m.detail else 4,cap=False)
    # Fabric turf around a pale floor on the open river end.
    m.box(-11.2,2.6,DECK,6.6,11.2,.05,TURF,bottom=False)
    m.box(-10.2,1.4,DECK+.05,3.6,5.6,.04,PALE,bottom=False)
    if m.detail:
        for x,y,w,d in ((-1,12.2,9,2.2),(8,-6,6.5,2.6),(-15.8,-6.4,2.6,2.8)):
            m.box(x,y,DECK,w,d,.03,PATCH,bottom=False)


def railing(m, a, b, brace=0, panel=None):
    """White timber guard with wire mesh and a flat cap board."""
    length = hypot(b[0]-a[0],b[1]-a[1])
    turn = atan2(b[1]-a[1],b[0]-a[0])
    def at(t,h=0):
        x,y = a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t
        return (x,y,grade(x)+h)
    if not m.detail:
        p,q = at(0),at(1)
        for h,d in ((1.0,.13),(.3,.11)):
            m.beam((*p[:2],p[2]+h),(*q[:2],q[2]+h),d,WHITE,4)
        for i in range(max(2,round(length/6))+1):
            m.box(*at(i/max(2,round(length/6))),.14,.14,1.02,WHITE,turn,top=False,bottom=False)
        return
    n = max(1,round(length/2.4))
    m.beam(at(0,1.08),at(1,1.08),.1,WHITE,4)
    m.beam(at(0,.16),at(1,.16),.07,WHITE,4)
    for h in (.38,.6,.82):
        m.wire(at(0,h),at(1,h),.014,MESH)
    for i in range(n+1):
        x,y,z = at(i/n)
        m.box(x,y,z,.13,.13,1.05,WHITE,turn,top=False,bottom=False)
        if brace and i<n:
            m.beam((x-sin(turn)*brace,y+cos(turn)*brace,z+.05),(x,y,z+.8),.05,WHITE,4)
    for i in range(n if not panel else 0):
        m.wire(at(i/n,.2),at((i+1)/n,1),.014,MESH)
        m.wire(at(i/n,1),at((i+1)/n,.2),.014,MESH)


def rails(m):
    pts = [(-19.2,9.6),(-18.9,8.4),(-18.6,1.7),(-18.85,-4),(-18,-4),(-18.05,-8.8),(12.2,-8.8)]
    for a,b in zip(pts,pts[1:]):
        railing(m,a,b,.5)
    railing(m,(-19.25,12.5),(-19.25,14.75),0)
    railing(m,(-19.25,14.75),(10.4,14.75),-.5)
    railing(m,(12.4,-11),(12.4,-8.8),0)
    # Plain green windscreen on the street end of the north rail.
    railing(m,(10.4,14.75),(20.9,14.85),0,True)
    m.quad((20.8,14.93,grade(20.8)+.12),(10.6,14.84,grade(10.6)+.12),
           (10.6,14.84,grade(10.6)+1.02),(20.8,14.93,grade(20.8)+1.02),GREEN)
    m.quad((10.6,14.66,grade(10.6)+.12),(20.8,14.75,grade(20.8)+.12),
           (20.8,14.75,grade(20.8)+1.02),(10.6,14.66,grade(10.6)+1.02),GREEN)


def building(m):
    """One-story building with a low gable along the pier. Ridge 6.44 m up."""
    x0,y0 = MAIN[0]; x1,y1 = MAIN[2]
    mid,eave,ridge = (y0+y1)/2,DECK+4.55,DECK+6.44
    for w in m.walls(MAIN):
        w.panel(w.length/2,DECK,w.length,eave-DECK,WALL,0)
    for x,s in ((x0,-1),(x1,1)):
        t = [(x,y0,eave),(x,y1,eave),(x,mid,ridge-.06)]
        m.tri(*(t if s>0 else (t[1],t[0],t[2])),WALL)
    o = .4
    k = (ridge-eave)/(mid-y0)
    low = eave-k*o
    L,R,S,N = x0-o,x1+o,y0-o,y1+o
    m.quad((L,S,low),(R,S,low),(R,mid,ridge),(L,mid,ridge),ROOF)
    m.quad((R,N,low),(L,N,low),(L,mid,ridge),(R,mid,ridge),ROOF)
    for a,b in (((L,S),(R,S)),((R,N),(L,N))):       # eave boards
        m.quad((*a,low-.28),(*b,low-.28),(*b,low),(*a,low),NAVY)
    for x,s in ((L,-1),(R,1)):                       # rake boards
        for y in (S,N):
            q = [(x,y,low-.28),(x,mid,ridge-.28),(x,mid,ridge),(x,y,low)]
            m.quad(*(q if (y==S)==(s>0) else q[::-1]),NAVY)
    m.quad((L,N,low-.28),(R,N,low-.28),(R,S,low-.28),(L,S,low-.28),WALL)
    # South slope vent, ridge cap and a wall unit by the street.
    vx,vy = 7.9,1.9
    vz = ridge-k*(mid-vy)
    m.box(vx,vy,vz-.35,.85,.85,.85,ALU,bottom=False)
    if m.detail:
        m.beam((L,mid,ridge-.03),(R,mid,ridge-.03),.05,SEAM,4)
        m.box(vx,vy,vz+.5,1.05,1.05,.1,STEEL)
    m.box(x1+.4,7.4,DECK+2.85,.7,1.3,.9,ALU)
    walls = m.walls(MAIN)
    for w,n in ((walls[0],5),(walls[2],5)):
        for i in range(n):
            s = 1.75+(w.length-3.5)*i/(n-1)
            if i==3:
                w.panel(s,DECK+.02,1.1,2.2,NAVY,.05)
                continue
            if m.detail:
                w.panel(s,DECK+1.2,1.76,1.46,WHITE,.035)
            w.panel(s,DECK+1.3,1.56,1.26,room_window(PANE,*w.pt(s,DECK+1.3)),.06)
            if m.detail:
                w.panel(s,DECK+1.3,.07,1.26,WHITE,.08)
    river,street = walls[3],walls[1]
    for w in (river,street):
        c = w.length/2
        w.panel(c,DECK+.02,2.7,2.45,glass(PANE),.05)
        if m.detail:
            for s in (-1.35,0,1.35):
                w.panel(c+s,DECK+.02,.1,2.5,WHITE,.08)
        for s in (2.2,w.length-2.2):
            w.panel(s,DECK+1.3,1.8,1.26,room_window(PANE,*w.pt(s,DECK+1.3)),.06)
    # Dark blue awning toward the river seating.
    river.box(river.length/2,DECK+2.85,8.6,1.5,.4,NAVY,.78)
    for s in (2.6,river.length-2.6):
        m.light(*river.pt(s,DECK+2.7,.9),5,"ffc27c",True)


def hipped(m, x, y, w, d, z, wall, top, over=.25):
    """Small hut under a low pyramid roof."""
    m.box(x,y,z,w,d,wall-z,WALL,top=False,bottom=False)
    a = [(x+u*(w/2+over),y+v*(d/2+over)) for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))]
    m.sides(a,wall-.16,a,wall,NAVY)
    m.cap(a[::-1],wall-.16,WALL)
    for p,q in zip(a,a[1:]+a[:1]):
        m.tri((*p,wall),(*q,wall),(x,y,top),DARKROOF)


def huts(m):
    # Surveyed kiosk at the southeast corner, 4.67 m tall.
    x,y,w,d = 19.95,-4.75,6.2,5
    base = .45
    hipped(m,x,y,w,d,base,3.65,grade(x)+4.67)
    for s,(px,py,a) in enumerate(((x+w/2+.05,y,pi/2),(x,y+d/2+.05,pi))):
        c,t = cos(a),sin(a)
        L = 3 if s else 2.6
        z = grade(px)+1.05
        q = [(px-c*L/2,py-t*L/2,z),(px+c*L/2,py+t*L/2,z),(px+c*L/2,py+t*L/2,z+1.15),(px-c*L/2,py-t*L/2,z+1.15)]
        m.quad(*q,glass(PANE))
        if m.detail:
            m.box(px,py,z-.12,L+.3,.35,.1,WHITE,a)
    m.light(x+w/2+.4,y,3,4,"ffc27c",True)
    # Smaller booth beside the street gate.
    hipped(m,20.5,10.9,3,3.8,base,2.95,3.75,.2)
    if m.detail:
        m.quad((22.05,9.9,1.55),(22.05,11.9,1.55),(22.05,11.9,2.5),(22.05,9.9,2.5),glass(PANE))
    # Steel picket fence along the sidewalk, open at the gate.
    a,b = -1.9,6.6
    for h in (.3,1.75):
        m.beam((23.75,a,CURB+h),(23.75,b,CURB+h),.04 if m.detail else .07,BLACK,4)
    n = 34 if m.detail else 5
    for i in range(n+1):
        y = a+(b-a)*i/n
        if m.detail and i%7:
            m.wire((23.75,y,CURB+.05),(23.75,y,CURB+1.9),.016,"30353a")
        else:
            m.box(23.75,y,CURB,.09,.09,1.95,BLACK,bottom=False)


def arch(m):
    """White fabric tunnel over the landward end of the old rail ramp."""
    x0,x1,y0,y1 = CANOPY
    mid,r = (y0+y1)/2,(y1-y0)/2
    top = CURB+7.4
    spring = SLAB+3.4
    n = 14 if m.detail else 10
    line = [(y1,SLAB)]+[(mid+r*cos(pi*i/n),spring+(top-spring)*sin(pi*i/n)) for i in range(n+1)]+[(y0,SLAB)]
    for (a,za),(b,zb) in zip(line,line[1:]):
        m.quad((x0,a,za),(x1,a,za),(x1,b,zb),(x0,b,zb),CANVAS)
        if m.detail:
            for k in range(5):
                x = x0+.06+(x1-x0-.12)*k/4
                m.beam((x,a,za),(x,b,zb),.055,SEAM,4)
    for i in range(1,len(line)-1):
        p,q = line[i],line[i+1]
        o = line[0]
        m.tri((x1,*o),(x1,*q),(x1,*p),CANVAS)
        m.tri((x0,*o),(x0,*p),(x0,*q),CANVAS)
    # Roll-up doors at both ends, a blank panel over the street door.
    for x,s in ((x0,-1),(x1,1)):
        def panel(w,z,h,tint,out):
            q = [(x+s*out,mid-w/2,z),(x+s*out,mid+w/2,z),(x+s*out,mid+w/2,z+h),(x+s*out,mid-w/2,z+h)]
            m.quad(*(q if s>0 else q[::-1]),tint)
        panel(3.7,SLAB,4,"d9dcdb",.05)
        if m.detail:
            for k in range(1,8):
                panel(3.7,SLAB+k*.5,.05,"b3b9ba",.08)
            for t in (-1.95,1.95):
                m.box(x+s*.1,mid+t,SLAB,.2,.2,4.1,ALU,bottom=False)
        m.box(x+s*.18,mid,SLAB+4,.4,4.2,.42,ALU)
        if s>0:
            panel(4.1,SLAB+4.65,.75,"3a4048",.1)
    # Concrete platform it stands on.
    m.box((x0+STREET)/2,mid,.05,STREET-x0,y1-y0+.02,SLAB-.05,CONCRETE,top=CONCRETE,bottom=False)
    for i in range(5 if m.detail else 3):
        x = x0+.6+13*i/(4 if m.detail else 2)
        m.column(x,y0+.15,-.6,.22,.75,PILE,6 if m.detail else 4,cap=False)


def ramp(m):
    """Old rail ramp, later used by amphibious tour vehicles, sliding into the river."""
    x0,x1,y0,y1 = RAMP
    lo,hi = -.5,SLAB
    wet = x1-(x1-x0)*.42
    zm = hi+(lo-hi)*.42
    for a,za,b,zb,c in ((x0,lo,wet,zm,WET),(wet,zm,x1,hi,CONCRETE)):
        m.quad((a,y0,za),(b,y0,zb),(b,y1,zb),(a,y1,za),c)
        m.quad((a,y0,za-.35),(b,y0,zb-.35),(b,y0,zb),(a,y0,za),WALE)
        m.quad((b,y1,zb-.35),(a,y1,za-.35),(a,y1,za),(b,y1,zb),WALE)
    # Timber fender rows continue past the slab, ending in pile clusters.
    end = -31.6
    n = 17 if m.detail else 8
    for y,s in ((y0-.35,-1),(y1+.35,1)):
        for i in range(n):
            x = x1-.7-(x1-.7-end)*i/(n-1)
            m.column(x,y,-.6,.19,2.45+.22*((i*5)%3) if m.detail else 2.7,TIMBER,7 if m.detail else 4)
        m.beam((x1-.4,y-s*.27,1.15),(end,y-s*.27,1.15),.13,WALE,4)
        if m.detail:
            for i in range(6):
                m.column(end-.35+.42*cos(i*pi/3),y+.42*sin(i*pi/3),-.6,.19,2.95,TIMBER,6)
            m.column(end-.35,y,2.3,.5,.14,WHITE,8)
        else:
            m.column(end-.35,y,-.6,.55,3,TIMBER,6,cap=WHITE)


def landing(m):
    """Floating 20 by 20 ft landing and its 40 ft aluminium gangway."""
    x,y,w,d = -32.3,11.2,6.4,6.6
    m.box(x,y,-.25,w,d,FLOAT+.25,WALE,top="a99c86",bottom=False)
    if m.detail:
        for i in range(1,8):
            m.box(x-w/2+w*i/8,y,FLOAT,.05,d-.1,.02,"8d816d",bottom=False)
    for u,v in ((-1,-1),(1,-1),(1,1),(-1,1)):
        m.column(x+u*(w/2+.2),y+v*(d/2+.2),-.6,.24,4.4,PILE,8 if m.detail else 5,cap=WHITE)
    a,b = (-19.25,DECK+.04),(-31.4,FLOAT+.12)
    c = 11.05
    for s in (-.8,.8):
        m.beam((a[0],c+s,a[1]+1.05),(b[0],c+s,b[1]+1.05),.06 if m.detail else .09,ALU,4)
        n = 10 if m.detail else 4
        for i in range(n+1):
            t = i/n
            px,pz = a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t
            m.box(px,c+s,pz,.07,.07,1.05,ALU,top=False,bottom=False)
            if m.detail and i<n:
                qx,qz = a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n
                m.wire((px,c+s,pz+.05),(qx,c+s,qz+1),.025,"bfc6c9")
        q = [(b[0],c+s,b[1]-.16),(a[0],c+s,a[1]-.16),(a[0],c+s,a[1]),(b[0],c+s,b[1])]
        m.quad(*(q if s<0 else q[::-1]),ALU)
    m.quad((b[0],c-.8,b[1]),(a[0],c-.8,a[1]),(a[0],c+.8,a[1]),(b[0],c+.8,b[1]),"c9cdcd")
    # Free-standing fender rack that shields the landing from the river.
    fy = 5.2
    n = 9 if m.detail else 5
    for i in range(n):
        for s in (-.45,.45) if m.detail else (0,):
            m.column(-37.5-12*i/(n-1),fy+s,-.6,.18 if m.detail else .3,2.5,PILE,6 if m.detail else 4)
    for s in (-.7,.7):
        m.beam((-37.1,fy+s,1.3),(-49.9,fy+s,1.3),.14,WALE,4)
    # Blank notice panel and gate posts at the head of the gangway.
    m.box(-18.6,9.15,DECK+.45,.1,1.25,2.1,WHITE)
    for v in (8.6,9.7):
        m.box(-18.6,v,DECK,.1,.1,2.5,ALU,bottom=False)
    m.column(-18.3,13.4,DECK,.07,4.4,ALU,6 if m.detail else 4,.05)
    m.column(-18.3,13.4,DECK+4.4,.26,.16,lit("ffe4b8"),8 if m.detail else 5,cap=ALU)
    m.light(-18.3,13.4,DECK+4.3,11,"ffc987",True)


def seating(m):
    if not m.detail:
        return
    for i,(x,y) in enumerate(((-5.4,-4.6),(-6.2,-1.6),(-5.6,8.3),(-6.4,11.2),(-14.2,10.6))):
        m.column(x,y,DECK,.05,.72,PINK,5,cap=False)
        m.column(x,y,DECK+.72,.52,.06,PINK,10)
        for k in range(3):
            a = i*.7+k*2.1
            u,v = x+1.05*cos(a),y+1.05*sin(a)
            m.box(u,v,DECK+.42,.46,.46,.07,"9fc4cc",a)
            m.box(u+.22*cos(a),v+.22*sin(a),DECK+.49,.06,.46,.45,"9fc4cc",a,bottom=False)
            m.box(u,v,DECK,.3,.3,.42,BLACK,a,top=False,bottom=False)
    m.column(-15.6,12.9,DECK,.32,1,STEEL,8)
    m.column(-16.5,13.6,DECK,.32,1,STEEL,8)
    # Life ring on the river rail.
    ring = [(-18.42,-1+.33*cos(pi*i/4),DECK+.68+.33*sin(pi*i/4)) for i in range(8)]
    for p,q in zip(ring,ring[1:]+ring[:1]):
        m.beam(p,q,.07,"ea6a35",4)


def build(m):
    deck(m)
    rails(m)
    building(m)
    huts(m)
    arch(m)
    ramp(m)
    landing(m)
    seating(m)
