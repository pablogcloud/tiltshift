"""Skyport Marina. A split-level parking garage of 1962 standing in the East
River, with a round ramp at each end, and the fixed pier and floats beside it.

Local x runs along the garage toward the river, y toward Waterside Plaza.
Survey heights are NAVD88 metres; Z() turns them into map heights.
"""
from math import atan2, cos, hypot, pi, radians, sin
from art import glass, lit, metal, water, window

STREET = .28            # map height of the street, 2.0 m in the survey
PIER = .78              # fixed deck, raised a little to clear the map's water
FLOAT = .42             # top of the floating docks


def Z(h):
    return h-2+STREET


CONC = "d5cfc1"
CONC_SHADE = "b9b2a4"
DECK = "c0b6a6"
LINE = "e6e1d6"
JOINT = "8f887c"
DARK = "24292c"
FLOOR = "57544f"
BRICK = "d0c5b4"
PANEL = "7f9196"
STRIPE = "d9703c"
WALK = "b7b0a4"
FASCIA = "8b867d"
PILE = "5d564e"
RUST = "6d4236"
RAIL = metal("a3a9a8")
WOOD = "967d66"
FRAME = metal("c4c8c6")
PANE = glass("5f7278")
YELLOW = "e0b83c"
SHADE = water("1d5c86")

L, W = 42.9, 19.5       # half length and width of the parking decks
WEST, EAST = (-40, -.55), (39.9, .4)
R = 15.5
PITCH = 2.85            # floor to floor, repeated down both ramps

NEAR_WALK = [(-43.4,20.05),(43.8,20.05),(43.8,18.8),(70.1,18.8),(70.1,22.9),(-43.4,22.9)]
ARM = [(66.2,22.9),(70.1,22.9),(70.1,67),(66.2,66.7)]
FINGERS = [[(-64,11.9),(-43.4,22.9),(-44,24.2),(-65.4,14.2)],
           [(-67.6,17.8),(-46.7,30),(-48.1,32.5),(-69.2,20.2)],
           [(-66.9,16.7),(-65.4,14.2),(-63.4,15.4),(-67.6,22),(-71.5,23.7),(-73,26.6),(-75.4,25.5),(-73.8,22.4),(-69.5,16.3)]]

PLACE = dict(name="Skyport Marina", at=[-73.97387587, 40.73529289], angle=-29.165,
             group="attraction", order=60, anchor=[-43,0,22], view=[2,8,3,18.35,54,122], detail=90,
             area=[(-55.6,-6),(-50,-13),(-42.9,-19.5),(42.9,-19.5),(55.5,-3),(55.5,4),(44,18.8),
                   (70.1,18.8),(70.1,67),(66.2,67),(66.2,23),(-9,26),(-43,24),(-48,32.5),(-75,25.5),(-63.7,7.5)],
             replace=[[(-42.9,-19.5),(42.9,-19.5),(42.9,-14.5),(50,-11.5),(55.5,-4),(55.5,5),(50,12.5),
                       (42.9,15.5),(42.9,19.5),(-42.9,19.5),(-42.9,14.6),(-50,11.5),(-55.5,0),(-50,-12.5)]],
             pierCut=[[(-44.2,18.4),(70.6,18.4),(70.6,27),(-44.2,27)],
                      [(34,27),(70.6,27),(70.6,67.6),(34,67.6)],
                      [(58.8,9.4),(61,9.4),(61,18.4),(58.8,18.4)],
                      [(-64.2,7),(-44,18.6),(-44,33),(-49,33),(-76,27),(-76,25)]],
             clear=[[(-64.2,7),(-44,18.4),(70.6,18.4),(70.6,67.6),(66,67.6),(66,27),(-44,27),(-48,33),(-76,27)],
                    [(-42.9,-19.5),(42.9,-19.5),(55.5,-4),(55.5,5),(42.9,19.5),(-42.9,19.5),(-55.5,0)]])


def north(x):
    """Upper half of the split roof. It falls toward the river."""
    return Z(14.13-1.42*(x+L)/(2*L))


def south(x):
    """Lower half. It climbs from the west ramp to the east one."""
    return Z(11.17+1.5*(x+L)/(2*L))


def arc(c, r, a, b, n):
    return [(c[0]+r*cos(radians(a+(b-a)*i/n)), c[1]+r*sin(radians(a+(b-a)*i/n))) for i in range(n+1)]


def strip(m, path, low, high, tint, inward=False):
    for p,q in zip(path,path[1:]):
        if inward: p,q = q,p
        m.quad((*p,low),(*q,low),(*q,high),(*p,high),tint)


def ledge(m, outer, inner, z, tint):
    for a,b,c,d in zip(outer,outer[1:],inner[1:],inner):
        m.quad((*a,z),(*b,z),(*c,z),(*d,z),tint)


def fence(m, path, step=3.2, h=1.1):
    """Chain-link fence reduced to posts and pipe rails."""
    for a,b in zip(path,path[1:]):
        up = [(*p[:2],p[2]+h) for p in (a,b)]
        m.beam(*up,.045 if m.detail else .08,RAIL,3)
        if m.detail:
            m.wire((*a[:2],a[2]+h/2),(*b[:2],b[2]+h/2),.02,RAIL)
            n = max(1,round(hypot(b[0]-a[0],b[1]-a[1])/step))
            for i in range(n+1):
                x,y,z = (p+(q-p)*i/n for p,q in zip(a,b))
                m.box(x,y,z,.07,.07,h,RAIL,top=False,bottom=False)


def roof(m):
    """Two sloping decks that meet at the river end and part by a storey inland."""
    m.quad((-L,-1,north(-L)),(L,-1,north(L)),(L,W-.25,north(L)),(-L,W-.25,north(-L)),DECK)
    m.quad((-L,-W+.25,south(-L)),(L,-W+.25,south(L)),(L,-1,south(L)),(-L,-1,south(-L)),DECK)
    # Step between the halves, with a low curb wall along its top.
    m.quad((-L,-1.2,south(-L)),(L,-1.2,south(L)),(L,-1.2,north(L)+.8),(-L,-1.2,north(-L)+.8),CONC_SHADE)
    m.quad((L,-.95,north(L)),(-L,-.95,north(-L)),(-L,-.95,north(-L)+.8),(L,-.95,north(L)+.8),CONC_SHADE)
    m.quad((-L,-1.2,north(-L)+.8),(L,-1.2,north(L)+.8),(L,-.95,north(L)+.8),(-L,-.95,north(-L)+.8),CONC)
    if m.detail:
        for x in (-21.5,0,21.5):
            for f,y0,y1 in ((north,-.9,W-.3),(south,-W+.3,-1.25)):
                m.quad((x-.09,y0,f(x)+.03),(x+.09,y0,f(x)+.03),(x+.09,y1,f(x)+.03),(x-.09,y1,f(x)+.03),JOINT)
        # Painted stalls, in two rows on each half.
        for i in range(26):
            x = -36+2.8*i
            for f,y0,y1 in ((north,13.8,18.8),(north,-.3,4.6),(south,-18.8,-13.8),(south,-6.6,-1.7)):
                m.quad((x-.07,y0,f(x)+.03),(x+.07,y0,f(x)+.03),(x+.07,y1,f(x)+.03),(x-.07,y1,f(x)+.03),LINE)
        # A few plain parked cars, placed by eye.
        for i,(bay,row) in enumerate(((0,0),(1,0),(3,0),(6,0),(2,1),(5,1),(6,1),(9,1),(10,1),(12,1),
                                      (1,2),(3,2),(4,2),(8,2),(9,2),(18,2),(4,3),(6,3),(7,3),(11,3),(13,3),(22,3))):
            x,y = -34.6+2.8*bay,(16.1,2.3,-16.1,-4.1)[row]
            z = (north if row<2 else south)(x)+.04
            m.box(x,y,z+.25,1.75,4.4,.6,("dfe2e2","39454f","8c9599","5b6f82","b9bab6","4a4f55","8a4440")[i*3%7],bottom=False)
            m.box(x,y-.15,z+.85,1.5,2.3,.5,"2f3a42",top=("dfe2e2","39454f","8c9599","5b6f82","b9bab6","4a4f55","8a4440")[i*3%7],bottom=False)
    # Three tall light masts on the center wall, each with two arms.
    for x,top in ((-27,20.3),(-1,20.2),(27,19.8)):
        z = north(x)+.8
        m.column(x,-1.07,z,.13,Z(top)-z,RAIL,5 if m.detail else 3,.08,cap=False)
        for s,rise in ((-1,-.3),(1,1.6)):
            end = (x,-1.07+s*3.1,Z(top)+rise)
            m.beam((x,-1.07,Z(top)-.4),end,.06,RAIL,3)
            m.box(*end,.4,.9,.16,lit("fff1d2"),bottom=True)
        m.light(x,-1.07,Z(top),17,"ffe2b4")


def side(m, s, f):
    """Long wall: concrete band with a painted stripe over upright metal panels."""
    y = s*W
    def face(x0,x1,z0,z1,tint,out=0):
        a,b = (x0,x1) if s<0 else (x1,x0)
        yy = y+s*out
        m.quad((a,yy,z0(a)),(b,yy,z0(b)),(b,yy,z1(b)),(a,yy,z1(a)),tint)
    top = lambda x: f(x)+1.02
    band = lambda x: f(x)-.75
    foot = lambda x: Z(3.35)
    face(-L,L,band,top,CONC,.14)
    face(-L,L,lambda x: top(x)-.62,lambda x: top(x)-.3,STRIPE,.18)
    a,b = (-L,L) if s<0 else (L,-L)
    m.quad((a,y+s*.14,top(a)),(b,y+s*.14,top(b)),(b,y-s*.2,top(b)),(a,y-s*.2,top(a)),CONC)
    m.quad((b,y-s*.2,f(b)),(a,y-s*.2,f(a)),(a,y-s*.2,top(a)),(b,y-s*.2,top(b)),CONC_SHADE)
    if m.detail:
        face(-L,L,foot,band,DARK,-.25)
        n = 58
        for i in range(n):
            x0 = -L+2*L*i/n
            x1 = x0+2*L/n-.3
            out = .1 if i%2 else .02
            face(x0,x1,foot,band,PANEL,out)
            for e,flip in ((x0,s<0),(x1,s>0)):
                p,q = (y-s*.25,y+s*out) if flip else (y+s*out,y-s*.25)
                m.quad((e,p,foot(e)),(e,q,foot(e)),(e,q,band(e)),(e,p,band(e)),PANEL)
    else:
        face(-L,L,foot,band,"6f8186")
    # Beam under the wall and the columns that carry it out of the river.
    m.box(0,y-s*.35,Z(2.6),2*L,.6,.8,CONC_SHADE)
    for i in range(12 if m.detail else 6):
        x = -L+4+(2*L-8)*i/((12 if m.detail else 6)-1)
        m.column(x,y-s*1.4,-1,.55,Z(2.7)+1,FASCIA,8 if m.detail else 4,cap=False)


def ramp(m, c, turn, top, floors, lower):
    """Half-round parking ramp. Concrete bands wrap dark open floors."""
    n = 30 if m.detail else 12
    half = 79           # meets the straight end of the decks
    a,b = turn-half,turn+half
    outer, lip = arc(c,R,a,b,n), arc(c,R-.28,a,b,n)
    back = arc(c,R-1.5,a,b,n)
    deck = Z(top)
    m.cap(lip,deck,DECK)
    for i in range(floors):
        floor = deck-PITCH*i
        hi, lo = floor+.95, floor-.68
        strip(m,outer,lo,hi,CONC)
        ledge(m,outer,lip,hi,CONC)
        if i==0:
            strip(m,lip,floor,hi,CONC_SHADE,True)
        elif m.detail:
            ledge(m,lip,back,floor+.5,FLOOR)
        # Set back so the openings keep real depth from every angle.
        if i<floors-1:
            strip(m,back if m.detail else lip,floor-PITCH+.5,lo+.02,DARK)
            for k in (-63,-21,21,63):
                t = radians(turn+k)
                x,y = c[0]+(R-.42)*cos(t), c[1]+(R-.42)*sin(t)
                m.box(x,y,floor-PITCH+.9,.6,1.35,PITCH-1.55,CONC,t,top=False,bottom=False)
            if m.detail:
                for k in (-75,-42,0,42,75):
                    if (k//3+i)%2: continue
                    t = radians(turn+k)
                    m.box(c[0]+(R-1.2)*cos(t),c[1]+(R-1.2)*sin(t),lo-.3,.25,1.1,.12,lit("ffeecb"),t)
    if m.detail:
        # Curb between the up and down lanes, and marks of wear on the turn.
        o,i = arc(c,10.7,a+6,b-6,20), arc(c,10.45,a+6,b-6,20)
        strip(m,o,deck,deck+.2,CONC); strip(m,i,deck,deck+.2,CONC,True); ledge(m,o,i,deck+.2,LINE)
    low = deck-PITCH*(floors-1)-.68
    if lower=="river":
        m.cap(back,low+.02,DARK)
        for k in (-72,-36,0,36,72) if m.detail else (-60,0,60):
            t = radians(turn+k)
            m.column(c[0]+(R-1)*cos(t),c[1]+(R-1)*sin(t),-1,.6,low+1.05,FASCIA,8 if m.detail else 4,cap=False)
    return outer, back, low


def west(m):
    c = WEST
    _,back,low = ramp(m,c,180,11.2,3,"land")
    z = STREET-.05
    strip(m,back,z,low+.02,DARK)
    # Ground floor: brick office with glazed doors between two car openings.
    front = arc(c,R-.12,153,207,8)
    strip(m,front,z,low+.02,BRICK)
    for k,flip in ((153,False),(207,True)):
        t = radians(k)
        p,q = ((c[0]+d*cos(t),c[1]+d*sin(t)) for d in ((R-1.5,R-.12) if not flip else (R-.12,R-1.5)))
        m.quad((*p,z),(*q,z),(*q,low),(*p,low),BRICK)
    g = arc(c,R-.05,169,191,4)
    strip(m,g,z+.05,low-.35,glass("4c5a5e"))
    if m.detail:
        for p in g:
            m.beam((*p,z),(*p,low-.35),.06,FRAME,4)
        strip(m,arc(c,R,169,191,4),low-.45,low-.33,FRAME)
        for k in (118,136,224,242):
            t = radians(k)
            m.box(c[0]+(R-.4)*cos(t),c[1]+(R-.4)*sin(t),z,.5,.7,low-z,CONC,t,top=False,bottom=False)
        for k in (147,149,211,213):
            t = radians(k)
            m.column(c[0]+(R+.7)*cos(t),c[1]+(R+.7)*sin(t),z,.1,1,YELLOW,5)
    for k in (128,232):
        t = radians(k)
        m.light(c[0]+(R-1)*cos(t),c[1]+(R-1)*sin(t),low-.4,9,"ffdcab",True)
    # Curved lookout under a flat disc roof, set inside the ramp.
    n = 14 if m.detail else 8
    hub = (-41.6,-1)
    deck = Z(11.2)
    wall, canopy = arc(hub,6.1,98,262,n), arc(hub,7.1,94,266,n)
    strip(m,wall,deck,deck+2.7,CONC)
    for i,(p,q) in enumerate(zip(wall,wall[1:])):
        lamp = i in ((3,10) if m.detail else (2,6))
        m.quad((*p,deck+2.7),(*q,deck+2.7),(*q,Z(16.95)),(*p,Z(16.95)),window("a08a68") if lamp else PANE)
        if m.detail:
            m.beam((*p,deck+2.7),(*p,Z(16.95)),.05,FRAME,3)
    ring = canopy+[(-39.9,canopy[-1][1]),(-39.9,canopy[0][1])]
    m.prism(ring,Z(16.92),Z(17.3),CONC,"cbc5b8",bottom=m.detail)
    for y0,y1,s in ((-7.9,-4.7,1),(2.9,5.9,1)):
        m.quad((-39.95,y0,south(-L)),(-39.95,y1,south(-L)),(-39.95,y1,Z(16.95)),(-39.95,y0,Z(16.95)),CONC_SHADE)
    # Brick stair and lift tower with the tall flagpole on its street face.
    m.box(-43,-1.05,deck,5.4,7.3,Z(21.8)-deck,BRICK,top="a7a096",bottom=False)
    m.box(-43,-1.05,Z(21.8),5.5,7.4,.22,CONC,bottom=False)
    if m.detail:
        m.quad((-45.74,1.7,Z(17.35)),(-45.74,-3.8,Z(17.35)),(-45.74,-3.8,Z(19.7)),(-45.74,1.7,Z(19.7)),"dfd6c0")
        m.box(-42.6,-.4,Z(22),1.4,1.6,.45,metal("9ba09f"),bottom=False)
    m.box(-40.2,.6,north(-L),.12,1.1,2.1,DARK,bottom=False)
    m.beam((-45.95,-.7,Z(20.4)),(-45.95,-.7,Z(29.6)),.13,"dcdedb",6 if m.detail else 4,.06)
    m.box(-45.85,-.7,Z(20.3),.3,.3,.2,"dcdedb")


def east(m):
    c = EAST
    ramp(m,c,0,12.72,4,"river")
    deck = Z(12.72)
    # Parapet round the inner well, then the small brick stair house.
    n = 14 if m.detail else 7
    o,i = arc((41.6,-.6),6.6,-68,68,n), arc((41.6,-.6),6.35,-68,68,n)
    strip(m,o,deck,deck+.88,CONC); strip(m,i,deck,deck+.88,CONC_SHADE,True); ledge(m,o,i,deck+.88,CONC)
    m.box(44.2,-.75,deck,3.2,5.4,3.1,BRICK,top="77736c",bottom=False)
    m.box(42.55,.3,deck,.1,1.1,2.1,DARK,bottom=False)
    m.beam((46.3,-.4,deck),(46.3,-.4,Z(22.6)),.11,RAIL,5 if m.detail else 3,.06)
    m.box(46.6,-.2,Z(19.9),1.9,1.5,.22,RAIL)
    if m.detail:
        for y in (-.7,.3):
            m.box(47.3,y,Z(19.65),.4,.5,.25,lit("ffeccb"))


def ends(m):
    """Short straight walls that close the decks beside the round ramps."""
    for x,s in ((-L,-1),(L,1)):
        for y0,y1,f in ((-W,-15.2,south),(14.6,W,north)):
            z = f(x)
            a,b = (y1,y0) if s<0 else (y0,y1)
            m.quad((x,a,Z(3.35)),(x,b,Z(3.35)),(x,b,z-.75),(x,a,z-.75),PANEL)
            m.quad((x,a,z-.75),(x,b,z-.75),(x,b,z+1.02),(x,a,z+1.02),CONC)
            m.quad((x-s*.25,b,z),(x-s*.25,a,z),(x-s*.25,a,z+1.02),(x-s*.25,b,z+1.02),CONC_SHADE)
            m.quad((x,a,z+1.02),(x,b,z+1.02),(x-s*.25,b,z+1.02),(x-s*.25,a,z+1.02),CONC)
    # Upper deck ends a storey above the west ramp.
    x = -L
    deck = Z(11.2)
    for y0,y1 in ((-1.2,14.7),):
        m.quad((x,y1,deck),(x,y0,deck),(x,y0,north(x)+1.05),(x,y1,north(x)+1.05),CONC)
        m.quad((x+.25,y0,north(x)),(x+.25,y1,north(x)),(x+.25,y1,north(x)+1.05),(x+.25,y0,north(x)+1.05),CONC_SHADE)
        m.quad((x,y0,north(x)+1.05),(x+.25,y0,north(x)+1.05),(x+.25,y1,north(x)+1.05),(x,y1,north(x)+1.05),CONC)


def bent(m, x, y, w, along=0, top=0):
    """One pile bent below the fixed pier."""
    m.box(x,y,top-.8,.5,w,.36,FASCIA,along,top=False)
    for s in (-.5,.5):
        q = s*(w-.8)
        m.column(x-sin(along)*q,y+cos(along)*q,-1,.22,top+.3,PILE,6 if m.detail else 3,cap=False)


def ramp_down(m, a, b, high, low, width=1.3):
    """Hinged gangway between a fixed deck and a float."""
    turn = atan2(b[1]-a[1],b[0]-a[0])
    ox,oy = -sin(turn)*width/2,cos(turn)*width/2
    p = [(a[0]-ox,a[1]-oy,high),(b[0]-ox,b[1]-oy,low),(b[0]+ox,b[1]+oy,low),(a[0]+ox,a[1]+oy,high)]
    m.quad(*p,"a9aba6")
    for u,v in ((p[0],p[1]),(p[3],p[2])):
        m.beam((*u[:2],u[2]+1),(*v[:2],v[2]+1),.05,RAIL,3)
        if m.detail:
            m.beam(u,v,.06,RAIL,3)
            for i in range(1,6):
                f,g = (i-.5)/5.5,(i+.5)/5.5
                lo = tuple(s+(t-s)*(f if i%2 else g) for s,t in zip(u,v))
                hi = tuple(s+(t-s)*(g if i%2 else f) for s,t in zip(u,v))
                m.beam(lo,(*hi[:2],hi[2]+1),.03,RAIL,3)


def pontoon(m, ring, tint, trim=None):
    m.prism(ring,-.2,FLOAT,FASCIA,tint)
    if trim and m.detail:
        for a,b in zip(ring,ring[1:]+ring[:1]):
            m.beam((*a,FLOAT),(*b,FLOAT),.09,trim,4)


def marina(m):
    G = PIER
    for ring in (NEAR_WALK,ARM):
        m.prism(ring,G-.42,G,FASCIA,WALK,bottom=m.detail)
    # Shore end of the pier, easing down to the street beside the ramp.
    shore = [(-63.7,7.6),(-60,9.6),(-56,11.8),(-43.4,19.3)]
    water_side = [(-62.4,9.9),(-59,13.4),(-55,15.6),(-43.4,22.9)]
    for a,b,c,d in zip(shore,shore[1:],water_side[1:],water_side):
        z = [STREET+.03 if q[0]<-50 else G for q in (a,b)]+[G if q[0]>-50 else STREET+.12 for q in (c,d)]
        m.quad((*a,z[0]),(*b,z[1]),(*c,z[2]),(*d,z[3]),WALK)
        m.quad((*c,-.6),(*d,-.6),(*d,z[3]),(*c,z[2]),FASCIA)
    for i in range(18 if m.detail else 7):
        x = -39+(6.2 if m.detail else 16.5)*i
        bent(m,x,21.4,2.6,0,G)
    for i in range(7 if m.detail else 3):
        bent(m,68.1,28+(6 if m.detail else 17)*i,3.6,0,G)
    # The outer rail runs unbroken from the shore to the end of the river arm.
    fence(m,[(-43,20.2,G),(43.95,20.2,G),(43.95,18.95,G),(58.9,18.95,G)])
    fence(m,[(61,18.95,G),(69.95,18.95,G),(69.95,24.2,G)])
    fence(m,[(69.95,26.4,G),(69.95,66.8,G),(66.4,66.5,G),(66.4,57.2,G)])
    fence(m,[(66.4,53.4,G),(66.4,35.4,G)])
    fence(m,[(66.4,32,G),(66.4,22.75,G),(-8.5,22.75,G)])
    # Berths: three floats off the arm, one by the garage, timber docks inland.
    pontoon(m,[(43.5,32.4),(61,32.4),(61,35),(43.5,35)],WALK)
    pontoon(m,[(34.6,54),(61,54),(61,56.8),(34.6,56.8)],WALK)
    pontoon(m,[(-40.9,23.4),(-9.7,23.4),(-9.7,25.8),(-40.9,26.2)],WOOD)
    for ring in FINGERS:
        pontoon(m,ring,WOOD)
    ramp_down(m,(66.3,33.7),(59.8,33.7),G,FLOAT+.05)
    ramp_down(m,(66.3,55.4),(59.8,55.4),G,FLOAT+.05)
    ramp_down(m,(59.9,18.9),(59.9,10.4),G,FLOAT+.05,1.2)
    pontoon(m,[(58.2,.4),(61.6,.4),(61.6,10.9),(58.2,10.9)],"4d6780")
    ramp_down(m,(-10.5,22.9),(-17.5,24.4),G,FLOAT+.05,1.1)
    # Seaplane landing float, 30 by 40 ft, with yellow edges and steel piles.
    pontoon(m,[(74.4,20.2),(83.5,20.2),(83.5,32.4),(74.4,32.4)],"a7b0b0",YELLOW)
    ramp_down(m,(70,25.3),(76.6,25.3),G,FLOAT+.05,1.5)
    for x,y in ((74,33),(74,19.6),(84,26.3)):
        m.column(x,y,-1,.38,4.6,RUST,8 if m.detail else 5,cap=DARK)
    if m.detail:
        for x,y in ((83.1,22),(83.1,25),(83.1,28),(83.1,31),(77,32),(80,32),(77,20.6),(80,20.6)):
            m.box(x,y,FLOAT,.35,.35,.22,YELLOW,bottom=False)
        m.box(75.4,30.6,FLOAT,1.1,.8,.8,"e3e5e1",bottom=False)
    for x,y in ((43,31.8),(43,35.6),(34,53.4),(34,57.4),(52,35.5),(48,57.3),(-9.2,26.3),(-26,26.6),
                (-46,30.4),(-47.6,33),(8,23.6),(24,23.6),(39,23.6)):
        m.column(x,y,-1,.24,3.6,PILE,7 if m.detail else 3,.2)
    for x,y in ((-34,20.5),(-10,20.5),(14,20.5),(37,20.5),(62,22.4),(69.6,38),(69.6,52),(69.6,65.8)):
        m.column(x,y,G,.06,3.6,RAIL,5 if m.detail else 3,cap=False)
        m.box(x,y,G+3.6,.45,.3,.2,lit("ffedcb"))
        m.light(x,y,G+3.5,8 if x>50 else 4.5,"ffcf90",True)


def build(m):
    # Shaded water and the underside of the lowest deck, seen between columns.
    m.cap([(-41,-W-1.9),(L+1.9,-W-1.9),(L+1.9,-16.6)]+arc(EAST,R+1.9,-72,72,14 if m.detail else 7)+
          [(L+1.9,W+.6),(-41,W+.6)],STREET+.09,SHADE)
    if m.detail:
        m.quad((-L,W-1,Z(3.3)),(L,W-1,Z(3.3)),(L,-W+1,Z(3.3)),(-L,-W+1,Z(3.3)),DARK)
    roof(m)
    side(m,-1,south)
    side(m,1,north)
    ends(m)
    west(m)
    east(m)
    marina(m)
