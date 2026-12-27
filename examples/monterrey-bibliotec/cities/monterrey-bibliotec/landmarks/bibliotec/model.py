"""Biblioteca del Tecnológico de Monterrey · Monterrey, Nuevo León."""
from math import atan2, hypot
from art import (
    ashlar, clear_glass, edges, glass, glow, lit, pavers, rectangle,
    silvered, warm,
)


PLACE = dict(
    name='Biblioteca del Tecnológico de Monterrey',
    at=[-100.28992056, 25.65037461],
    angle=0.5,
    group='building',
    view=[0.98, -0.75, 9.44, 19.18, 63, -55],
    detail=133,
    replace=[[[-18.6, 7.5], [23.4, 7.5], [23.4, 7.98], [36.8, 7.98], [36.8, 23.35], [-18.6, 23.35]],
     [[-25, -22.45], [30.3, -22.45], [30.3, -13.7], [21.6, -13.7], [21.6, -7.5],
      [-25, -7.5]]],
    lot={'ground': [[-37.58, -24.03], [37.58, -24.03], [37.58, 24.03], [-37.58, 24.03]],
     'surface': 'plaza'},
)


# Site axes run from the memorial at the west to the garden at the east.
# The two occupied ranges flank a covered pedestrian route on the ground.
STONE = ashlar("c9c4b9")
POST = "d8d6cd"
SMOKE = glass("455e68")
FOOT = glass("688c91")
SHADOW = "2f4550"
ALLOY = "d8e0e1"
TRUSS = "687f86"
GLAZE = warm("73999a")
BLUE = glow("588291")
SILL = glass("405a63")
HEAD = "2e4654"
DARK = "41596c"
GREEN = silvered("537a87")
TERRACE = "a97d58"
GOLD = lit("ffdfa9")
TEAL = glow("6e99aa")
FROST = clear_glass("a3cbdb")
WING = "f0efe8"
VINYL = "afbfc7"
LIGHT = "f8ca94"
X,Y = 36.72,23.25
Z0,Z1,Z2,Z3 = 3.9,16.47,24.02,25.7
# One corner is deeply recessed over the cafe terrace.
U,V = 27.54,-5.81


def lobby(m):
    # The east shop touches the garden side. The larger hall opposite is
    # set back under its own line of round columns.
    for j,poly in enumerate(PLACE["replace"]):
        m.prism(poly,0,Z0,FOOT,cap=False)
        for k,w in enumerate(m.walls(poly)):
            if w.length < 2:
                continue
            mid = w.length/2
            storefront = not j and k in (2,3) or j and k==1
            w.panel(mid,.18,w.length,3.34,warm("7e9b9f") if storefront else GREEN)
            if not m.detail:
                continue
            count = max(2,round(w.length/1.58))
            for i in range(1,count):
                w.panel(i*w.length/count,.12,.069,3.56,SHADOW,.11)
            for z in (.12,2.79,3.58):
                w.panel(mid,z,w.length,.092,HEAD,.124)
            if k in (0,4) and w.length>26:
                for side in (-1,1):
                    w.panel(mid+10*side,.13,3.05,2.68,SMOKE,.15)
                    for t in (-1.52,0,1.52):
                        w.panel(mid+10*side+t,.13,.08,2.68,ALLOY,.17)
                    m.light(*w.pt(mid+10*side,2.7,.53),3.51,LIGHT)
            if k==3 and not j:
                w.panel(4,.13,2.87,2.6,SMOKE,.127)
                for u in (2.58,4,5.42):
                    w.panel(u,.13,.097,2.6,ALLOY,.158)
    for x,y in ((-20,-14.58),(-18,14.5),(17.6,14.58),(17.6,-14.58),
                (-19.15,8.05),(-25.55,-8.15),(30.87,-21.8),(21.94,-8.29)):
        m.column(x,y,0,.56,Z0,POST,12 if m.detail else 6)
    m.box(-5.65,-7.42,.13,19.25,.31,3.73,STONE)
    m.box(-10.5,7.44,.13,9.5,.31,3.73,STONE)
    m.box(3.36,.12,.035,66.4,14.19,.087,pavers("c8bcaf"))
    for sign in (-1,1):
        m.light(sign*29,0,3.33,8.8,LIGHT)
        m.light(sign*35,.58,1.66,4.12,"ffdeac")
        if m.detail:
            for i in range(5):
                xx = sign*(36-i*3.3)
                for s in (-1,1):
                    m.wire((xx,0,3.836),(xx-sign*4.25,s*6.8,3.836),.054,GOLD)
    if m.detail:
        for i in range(3):
            m.box(37.38-i*.194,15.7,.008,.36,13.14,.095*(i+1),POST)
        for x in (-28.2,25.25):
            for y in (-4.66,-2.77):
                m.box(x,y,.101,2.3,.54,.445,"aeaa9c")


def belt(w,start,stop,bottom,top,count):
    # Glazing is an open double-height band behind the fins. Diagonals
    # describe the truss inside the glass without an extra floor grid.
    m = w.model
    for i in range(count):
        a = start+(stop-start)*i/count
        b = start+(stop-start)*(i+1)/count
        p,q = (bottom,top) if i%2 else (top,bottom)
        m.wire(w.pt(a,p,.112),w.pt(b,q,.112),.163,TRUSS)


def elevation(m,a,b,n,corner=None):
    w = m.wall(a,b)
    d = w.length/n
    lo,hi = (0,w.length) if corner is None else corner
    # Glazed volumes of different heights behind a continuous external
    # sunscreen. The open corner gets only the lower part of this wall.
    for z,h,t in ((4.99,7.45,GLAZE),(13.46,2.37,BLUE),
                  (16.47,3.9,GLAZE),(21.32,2.7,GLAZE)):
        x1,x2 = (0,w.length) if z<Z1 else (lo,hi)
        w.panel((x1+x2)/2,z,x2-x1,h,t,.038)
        if not m.detail:
            continue
        if z==4.99:
            w.panel(w.length/2,7.73,w.length,1.22,BLUE,.068)
            belt(w,0,w.length,5.16,12.27,n//6)
        if z==16.47:
            belt(w,x1,x2,16.7,20.13,round((x2-x1)/9.18))
    for j in range(1,n,1 if m.detail else 3):
        u = d*j
        top = Z3 if lo-.03<=u<=hi+.03 else Z1
        w.box(u,Z0,.134 if m.detail else .19,.56,top-Z0,ALLOY,.245)
    if not m.detail:
        return
    for z in (7.71,8.92,13.17,15.73):
        w.panel(w.length/2,z,w.length,.057,HEAD,.179)
    for z in (18.38,21.15,23.94):
        w.panel((lo+hi)/2,z,hi-lo,.073,HEAD,.148)
    w.panel(w.length/2,3.94,w.length,.082,"c6cdd0",.105)
    w.panel(w.length/2,25.55,w.length,.131,"c6cdd0",.105)
    if corner:
        for j in range(3,n,5):
            if not lo<d*j<hi:
                continue
            for z in (11.55,19.49,23.57):
                w.panel(d*(j-.39),z,.89,.061,lit("f4d8b3"),.134)


def exterior(m):
    # Central court remains open from the upper floor edges to the
    # lightweight roof. Use a single C-shaped tier at the recessed level.
    def ring(niche):
        outer = [(-X,-Y),(U,-Y),(U,V),(X,V),(X,Y),(-X,Y)] if niche else rectangle(0,0,2*X,2*Y)
        return outer
    inner = rectangle(0,0,34.7,13.5)
    for k,(b,t) in enumerate(((Z0,Z1),(Z1,Z2),(Z2,Z3))):
        outer = ring(k==1)
        m.sides(outer,b,outer,t,SILL)
        m.sides(inner[::-1],b,inner[::-1],t,SMOKE)
        if k==0:
            m.cap(outer,Z0,"eee7d9",[inner])
        if k==2:
            m.cap(outer,Z3,WING,[inner])
    elevation(m,(-X,-Y),(X,-Y),48,(0,X+U))
    elevation(m,(X,-Y),(X,Y),30,(Y+V,2*Y))
    elevation(m,(X,Y),(-X,Y),48)
    elevation(m,(-X,Y),(-X,-Y),30)
    if m.detail:
        for w in m.walls(inner[::-1]):
            if w.length>20:
                for i in range(1,18):
                    w.box(i*w.length/18,Z0,.093,.39,Z3-Z0,ALLOY,.172)
            for j in range(5):
                w.panel(w.length/2,Z0+4.21*j+.2,w.length,3.63,GREEN,.044)
            w.panel(w.length/2,24.55,w.length,1.15,DARK,.13)


def corner(m):
    # Sheltered outdoor room, southeast. Amber linear lighting and warm
    # wood distinguish the underside from the cool metal skin.
    m.box((U+X)/2,(V-Y)/2,Z1-.14,X-U,V+Y,.15,TERRACE)
    m.box((U+X)/2,(V-Y)/2,Z2-.162,X-U,V+Y,.16,TERRACE)
    for a,b in (((U,-Y),(U,V)),((U,V),(X,V))):
        w = m.wall(a,b)
        w.panel(w.length/2,Z1,w.length,Z2-Z1-.16,warm("669399"),.043)
        if m.detail:
            for j in range(1,8):
                w.panel(w.length*(j-.48)/7,23.67,w.length/8,.093,GOLD,.108)
        n = round(w.length/1.51)
        for j in range(1,n,1 if m.detail else 2):
            w.panel(w.length*j/n,Z1,.082,Z2-Z1-.16,SHADOW,.092)
        for z in (19.27,21.53):
            w.panel(w.length/2,z,w.length,.077,ALLOY,.103)
    for a,b in (((U,-Y+.13),(X-.13,-Y+.13)),((X-.13,-Y+.13),(X-.13,V))):
        w = m.wall(a,b)
        w.panel(w.length/2,Z1,w.length,1.18,FROST)
        m.wire(w.pt(0,Z1+1.17),w.pt(w.length,Z1+1.17),.047,ALLOY)
        if m.detail:
            for i in range(1,round(w.length/1.55)):
                s = i*w.length/round(w.length/1.55)
                m.wire(w.pt(s,Z1),w.pt(s,Z1+1.18),.025,ALLOY)
    for j in range(8):
        y = -Y+1.09+j*2.168
        m.box((X+U)/2,y,Z2-.212,8.81,.116,.063,GOLD)
    for y in (-8.4,-14.8,-21.8):
        m.light(31.5,y,21.46,6.07,"ffe1ad")
        m.light(32.79,y,17.61,4.32,"ffe0af")
        if m.detail:
            m.column(32.88,y,Z1+.012,.096,.76,SHADOW,6)
            m.column(32.88,y,Z1+.76,.58,.075,POST,9)
            for s in (-1,1):
                m.box(32.88+s*1.03,y,Z1+.02,.17,.38,.41,DARK)
                m.box(32.88+s*1.03,y,Z1+.43,.46,.45,.08,"c8b398")


def flight(m,p,q,n):
    x,y,z = p
    u,v,t = q
    length = hypot(u-x,v-y)
    d = ((u-x)/length,(v-y)/length)
    angle = atan2(v-y,u-x)

    def point(k,w,h):
        return x+k*(u-x)-w*d[1],y+k*(v-y)+w*d[0],z+k*(t-z)+h

    m.quad(point(0,-1,0),point(1,-1,0),point(1,1,0),point(0,1,0),TERRACE)
    for side in (-1,1):
        m.quad(point(0,side,-.25),point(1,side,-.25),
               point(1,side,0),point(0,side,0),ALLOY)
        m.wire(point(0,side,.98),point(1,side,.98),.064,ALLOY)
        if m.detail:
            for j in range(7):
                m.wire(point(j/6,side,0),point(j/6,side,.98),.032,POST)
    if m.detail and n:
        for j in range(n):
            a,b,c = point((j+.5)/n,0,0)
            m.box(a,b,c-.143,length/n,1.97,.235,"b98f6e",angle)


def courtyard(m):
    # Zig-zagging open stairs and level bridges under the new cover.
    flight(m,(-7.8,-2.78,.35),(4.44,2.26,4.67),24)
    flight(m,(4.44,2.26,4.67),(6.3,6.66,4.67),0)
    flight(m,(-9.73,6.66,4.67),(-13.68,-6.7,8.68),25)
    if m.detail:
        flight(m,(-17.36,-1.22,9.42),(-3.18,-2.18,9.42),0)
        flight(m,(-3.18,-2.18,9.42),(13.26,6.66,13.41),23)
        flight(m,(-4.61,6.69,13.42),(2.17,-6.64,17.19),22)
        flight(m,(-13.29,-6.61,17.19),(-6.42,6.7,20.75),22)
        flight(m,(6.71,6.71,20.75),(13.17,-6.72,20.75),0)
    for s in (-1,1):
        m.light(1.24,s*4.35,3.74,6.23,"ffd38f")
        if m.detail:
            for z in (4.67,8.68,13.41,17.19,20.75):
                m.box(0,s*5.82,z-.24,32,1.89,.24,ALLOY,top=TERRACE)
                m.wire((-16,s*4.95,z+.97),(16,s*4.95,z+.97),.062,POST)


def clerestory(m):
    # The 2019 steel and membrane canopy spans the old opening. Ten
    # slanted trusses meet the skew ridge. No applied print is reproduced.
    tint = "eaece6"
    def ends(i):
        x = (i-4.5)*4.42
        return (x+2.22,-8.33,26.67),(x-2.22,7.13,26.67)

    previous = None
    for i in range(10):
        p,q = ends(i)
        f = .077+.846*i/9
        r = (p[0]-4.44*f,p[1]+15.46*f,27.24+2.01*(1-(2*f-1)**2))
        m.wire(p,r,.093,tint)
        m.wire(r,q,.093,tint)
        m.wire(p,q,.091,DARK)
        if previous is not None:
            a,b,c = previous
            for s,t,u,v in ((a,p,r,c),(c,r,q,b)):
                m.quad(s,t,u,v,FROST if m.detail else TEAL)
            m.wire(a,p,.128,tint)
            m.wire(b,q,.128,tint)
            m.wire(c,r,.149,tint)
            if m.detail:
                m.wire(a,q,.038,HEAD)
                m.wire(b,p,.038,HEAD)
                m.wire(c,b,.043,tint)
                m.wire(c,a,.043,tint)
        previous = p,q,r
        for x,y,z in (p,q):
            m.column(x,y,Z3,.122,26.67-Z3,ALLOY,6)
            if i%2==0 or m.detail:
                m.light(x,y,26.35,2.49,"d8f2ff",True)
    if m.detail:
        for s in (-1,1):
            for j in range(5):
                m.light(-14+7*j,5.44*s,24.63,6.87,"d5e7ff")
                m.light(-12+6*j,2.29*s,19.21,6.68,"f4f4f9")


def plant(m):
    # Two opposed enclosures on a white membrane roof, with blue-grey
    # access paths and set-back utility strips.
    for x,y,w,d,h in ((16.19,14.7,9.6,12.46,5.3),(-19.37,-17.02,9.57,7.34,4.2)):
        m.box(x,y,Z3,w,d,h,DARK,top=WING)
        if m.detail:
            for edge in m.walls(rectangle(x,y,w,d)):
                edge.panel(edge.length/2,Z3+h-.26,edge.length,.16,ALLOY,.046)
                for j in range(7):
                    edge.panel(edge.length/2,Z3+1.13+.253*j,edge.length-.63,.12,SHADOW,.054)
            m.box(x,y,Z3+h-.04,w-.5,d-.47,.12,POST)
            m.box(x+1.72,y-1.35,Z3+h+.08,1.84,.95,.22,VINYL)
    if m.detail:
        for w in m.walls(rectangle(0,0,72.35,45.47)):
            w.box(w.length/2,Z3-.04,w.length,.24,.34,POST)
            w.box(w.length/2,Z3-.03,w.length-2.11,.845,.086,"52758a",-1.05)
        for x in (-19.3,20.23):
            m.box(x,.0,Z3+.011,.84,43.19,.059,"557990")
        for s in (-1,1):
            m.box(0,8.65*s,Z3+.01,69.53,.91,.072,"52758a")
        for j in range(3):
            m.box(22.61,11.39+1.5*j,Z3+.04,1.7,1.23,.84,ALLOY)
            m.column(22.61,11.39+1.5*j,Z3+.88,.48,.072,SHADOW,9)
        m.box(-19.3,-14.19,Z3-.1,1.2,10.82,.14,POST)


def build(m):
    lobby(m)
    exterior(m)
    corner(m)
    courtyard(m)
    plant(m)
    clerestory(m)
