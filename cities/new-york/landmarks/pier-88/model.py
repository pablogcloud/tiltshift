"""Pier 88, the southern berth of the Manhattan Cruise Terminal.

Local x runs along the pier toward Twelfth Avenue, y toward Pier 90. Heights
below are measured from the pier apron, which sits at D above the map ground.
The shared upper roadway east of x = 82.3 belongs to the city survey.
"""
from math import cos, pi, sin
from art import clear_glass, glass, lit, metal, rectangle, room_window

D = 1.5                    # apron above the map's flat shore
ROOF = 13.8                # parking deck
RIM = 14.35                # its parapet
WEST, EAST = -218., 82.2   # upper building
SOUTH, NORTH = -18.7, 16.4
END = -226.6               # low block at the river end
LOW = 6.7
SILL, HEAD = 7.15, 11.9    # open gallery
BAYS = 49

WHITE = "eceeea"
PANEL = "c9d0d2"
WALL = "aab4b9"
SHADOW = "59656c"
CONCRETE = "b9b3a5"
FASCIA = "77736a"
PARKING = "bdb8ad"
GRAY = metal("8d989d")
STEEL = metal("e6e9e6")
DARK = metal("3f4b53")
SLATE = "56636c"
BLUE = "4c6f9d"
PALEBLUE = "98a9b0"
YELLOW = "e3bd3a"
BRICK = "8d5b48"
TIRE = "2c3033"
ROLL = "a39b8c"
GREEN = clear_glass("9fcdbf")
GREENWALL = glass("5d8a84")

DECK = [(82.3,-35.1),(82.3,41.7),(73.7,41.7),(73.6,37.5),(63.7,37.5),(63.7,31.2),
        (-222.8,31.),(-226.2,30.1),(-229.3,28.7),(-232.1,26.7),(-234.5,24.2),(-234.5,17.4),
        (-231.6,17.4),(-231.6,22.3),(-226.4,22.3),(-226.4,-17.6),(-234.5,-17.6),(-234.5,-27.4),
        (-232.6,-29.6),(-230.4,-31.5),(-227.9,-32.9),(-225.1,-33.8),(-221.2,-34.7)]

LAMPS = [-205+24.45*i for i in range(12)]

PLACE = dict(name="Pier 88", at=[-73.99903, 40.76610], angle=-29, group="attraction",
             view=[-70, -4, 7, 17.15, 56, 28], anchor=[-60, 0, 24], detail=110,
             replace=[[-72, -1.2, 312, 37]],
             clear=[[-76, -1, 316, 72]],
             pierCut=[[(-235.5,-36),(82.3,-36),(82.3,42.5),(63,42.5),(-235.5,32)]])


def deck(m):
    m.cap(DECK, D, CONCRETE)
    # A solid shaded edge closes the space under the deck at the waterline.
    m.sides(DECK, D-1.0, DECK, D, FASCIA)
    m.sides(DECK, -.8, DECK, D-1.0, "474740")
    # Yellow safety strips beside both berths.
    for y0, y1, x1 in ((-34.2,-31.9,80), (28.2,30.4,62)):
        if m.detail:
            for y in (y0, y1):
                m.quad((-207,y-.12,D+.05),(x1,y-.12,D+.05),(x1,y+.12,D+.05),(-207,y+.12,D+.05), YELLOW)
            n = 116
            for i in range(n):
                x = -206+(x1+204)*i/n
                m.quad((x,y0,D+.05),(x+.3,y0,D+.05),(x+1.3,y1,D+.05),(x+1.,y1,D+.05), YELLOW)
        else:
            m.quad((-207,y0,D+.05),(x1,y0,D+.05),(x1,y1,D+.05),(-207,y1,D+.05), "cbbd86")
    if m.detail:
        for x in [-217+30*i for i in range(10)]+[79]:
            m.box(x,-34.45,D,.9,.7,.5,YELLOW,bottom=False)
            m.box(x,-34.45,D+.5,1.5,.8,.25,YELLOW)
        for x in [-217+30*i for i in range(10)]:
            m.box(x,30.4,D,.9,.7,.5,YELLOW,bottom=False)
            m.box(x,30.4,D+.5,1.5,.8,.25,YELLOW)
    # Floating fenders along the south berth.
    for x in (-192,-162,-131.7,-71.5,-41.5):
        m.beam((x-2.7,-36.5,.55),(x+2.7,-36.5,.55),1.15,TIRE,8 if m.detail else 5)
        for e in (-2.7,2.7) if m.detail else ():
            m.column(x+e,-36.5,.1,.8,1.0,TIRE,6)


def shell(m):
    span = EAST-WEST
    # Ground floor and the recessed upper hall.
    m.box((WEST+EAST)/2,(SOUTH+NORTH)/2,D,span,NORTH-SOUTH-.7,SILL-.9,PANEL,top=False,bottom=False)
    m.box((WEST+1.6+EAST)/2,(SOUTH+NORTH)/2,D+SILL,span-1.6,NORTH-SOUTH-6,HEAD-SILL,WALL,top=False,bottom=False)
    # Floor band, gallery floor and gallery ceiling.
    ring = [(WEST,SOUTH),(EAST,SOUTH),(EAST,NORTH),(WEST,NORTH)]
    m.prism(ring,D+SILL-.9,D+SILL,WHITE,CONCRETE)
    m.cap(ring[::-1],D+HEAD,SHADOW)
    m.sides(ring,D+HEAD,ring,D+RIM,WHITE)
    inner = [(WEST+.4,SOUTH+.4),(EAST-.1,SOUTH+.4),(EAST-.1,NORTH-.4),(WEST+.4,NORTH-.4)]
    m.cap(ring,D+RIM,WHITE,[inner[::-1]])
    m.sides(inner[::-1],D+ROOF,inner[::-1],D+RIM,PANEL)
    m.cap(inner,D+ROOF,PARKING)
    if m.detail:                       # shallow lip under the parapet
        for y, s in ((SOUTH,-1),(NORTH,1)):
            m.box((WEST+EAST)/2,y+s*.14,D+13.05,span,.28,.3,PANEL)

    step = span/BAYS
    walls = (m.wall((WEST,SOUTH),(EAST,SOUTH)), m.wall((EAST,NORTH),(WEST,NORTH)))
    for side, w in enumerate(walls):
        for i in range(BAYS+1):
            s = min(max(i*step,.35),span-.35)
            w.box(s,D,.62,.7,HEAD,WHITE,out=-.3,top=False)
        for i in range(BAYS):
            s = (i+.5)*step
            # Solid equipment rooms at the river end, glazed lounge beyond.
            along = i if side == 0 else BAYS-1-i
            solid = along < 6 or (side == 0 and along in (17,30,38)) or (side == 1 and along in (12,25,37))
            if not solid:
                x, y, z = w.pt(s,D+9.4,-3)
                w.panel(s,D+SILL+.35,step-.9,HEAD-SILL-.8,room_window("33464f",x,y,z),out=-2.93)
                if m.detail:
                    for k in (-1,0,1):
                        w.box(s+k*step*.25,D+SILL+.35,.12,.1,HEAD-SILL-.8,DARK,out=-2.86,top=False)
            elif m.detail:
                w.panel(s-1.1,D+SILL+2.6,1.7,1.4,SLATE,out=-2.93)
            # Roll-up doors and personnel doors, irregular as on the pier.
            code = (along*7+side*3) % 11
            if code in (0,4):
                w.panel(s,D+.05,3.9,4.1,ROLL,out=-.27)
            elif code == 8:
                w.panel(s,D+.05,4.3,4.7,"39434a",out=-.27)
            elif m.detail and code in (2,6,9):
                w.panel(s+.9,D+.05,1.15,2.3,WHITE,out=-.27)
        if m.detail:                   # gallery rail
            for h in (.55,1.1):
                w.panel(span/2,D+SILL+h,span,.07,GRAY,out=-.12)
                w.model.quad(w.pt(span,D+SILL+h,-.13),w.pt(0,D+SILL+h,-.13),
                             w.pt(0,D+SILL+h+.07,-.13),w.pt(span,D+SILL+h+.07,-.13),GRAY)

    # The landward wall is closed behind the shared roadway.
    east = m.wall((EAST,SOUTH),(EAST,NORTH))
    east.panel(east.length/2,D+SILL,east.length,HEAD-SILL,PANEL,out=0)
    for s in (5.8,11.7,17.55,23.4,29.3):
        east.panel(s,D+SILL+.5,3.6,3.2,glass("33464f"),out=.05)

    # River end: low block, its blue roof, and the upper wall behind.
    m.box((END+WEST)/2,(SOUTH+NORTH)/2,D,WEST-END,NORTH-SOUTH,LOW,PANEL,top=False,bottom=False)
    lower = [(END,SOUTH),(WEST,SOUTH),(WEST,NORTH),(END,NORTH)]
    lip = [(END+.4,SOUTH+.4),(WEST,SOUTH+.4),(WEST,NORTH-.4),(END+.4,NORTH-.4)]
    m.sides(lower,D+LOW,lower,D+7.7,CONCRETE)
    m.cap(lower,D+7.7,CONCRETE,[lip[::-1]])
    m.sides(lip[::-1],D+LOW,lip[::-1],D+7.7,CONCRETE)
    m.cap(lip,D+LOW,PALEBLUE)
    west = m.wall((WEST,NORTH),(WEST,SOUTH))
    for s in (.35,8.8,17.55,26.3,34.75):
        west.box(s,D+LOW,.62,.7,HEAD-LOW,WHITE,out=-.3,top=False)
    if m.detail:
        for s in (5,13,22,30):
            m.wall((WEST+1.6,NORTH),(WEST+1.6,SOUTH)).panel(s,D+8.7,1.6,2.1,SLATE)


def parking(m):
    z = D+ROOF
    # Stair and escalator heads, with their pitched glass or metal tops.
    def head(x0,x1,y0,y1,h,low,paint):
        m.box((x0+x1)/2,(y0+y1)/2,z,x1-x0,y1-y0,low,PANEL,top=False,bottom=False)
        a,b,c,d = (x0,y0),(x1,y0),(x1,y1),(x0,y1)
        m.quad((*a,z+low),(*b,z+h),(*c,z+h),(*d,z+low),paint)
        m.quad((*b,z+low),(*c,z+low),(*c,z+h),(*b,z+h),PANEL)
        m.tri((*a,z+low),(*b,z+low),(*b,z+h),PANEL)
        m.tri((*d,z+low),(*c,z+h),(*c,z+low),PANEL)
    for x0,x1 in ((-194,-187.5),(-153,-144.5),(-104,-96),(-48,-41.5)):
        head(x0,x1,10,12.8,2.3,1.3,SLATE)
    head(4.5,22.3,-14,-10.8,3.0,2.7,SLATE)
    head(64,74.8,10,14,3.6,3.2,SLATE)
    for x,y,w,d,h in ((78.2,13.2,6.3,9.4,3.6),(78.2,5.9,6.3,4.8,4.9),(77.4,-13,6,5,4.9)):
        m.box(x,y,z,w,d,h,BLUE,top="3f4d58",bottom=False)
        if m.detail:
            m.box(x,y,z+h,2.2,1.5,1.7,GRAY,bottom=False)
            m.wall((x-w/2,y+d/2),(x-w/2,y-d/2)).panel(d/2,z+.1,2.2,2.4,glass("344d5b"))
    for x,y,d,paint in ((72.6,6.6,5.2,BLUE),(72.0,-13,4,PALEBLUE)):   # canopies
        m.box(x,y,z+3.9,4.7,d,.3,paint)
        for u in (-2,2):
            for v in (-d/2+.3,d/2-.3):
                m.box(x+u,y+v,z,.18,.18,3.9,STEEL,top=False,bottom=False)
    # Open screen around the cooling plant, and the pale unit beside it.
    x0,x1,y0,y1 = 25.8,38.8,-7.6,4.6
    ring = [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    inn = [(x0+.35,y0+.35),(x1-.35,y0+.35),(x1-.35,y1-.35),(x0+.35,y1-.35)]
    m.sides(ring,z,ring,z+6.45,PANEL)
    m.cap(ring,z+6.45,WHITE,[inn[::-1]])
    m.sides(inn[::-1],z+.05,inn[::-1],z+6.45,SLATE)
    m.box(32.3,-1.5,z,8.6,5.2,4.6,GRAY,bottom=False)
    for x in (29.5,32.3,35.1):
        m.column(x,-1.5,z+4.6,1.15,.35,DARK,12 if m.detail else 8)
        if m.detail:
            for k in range(3):
                a = pi*k/3+.2
                m.beam((x-cos(a),-1.5-sin(a),z+5),(x+cos(a),-1.5+sin(a),z+5),.09,STEEL,3)
    if m.detail:
        for w in m.walls(ring):
            for i in range(int(w.length/1.5)+1):
                w.box(min(i*1.5+.1,w.length-.1),z+.1,.14,.16,6.3,WHITE,out=.05)
        for x in (27.4,37.2):
            m.beam((x,y0,z+6.2),(x,y1,z+6.2),.12,STEEL,4)
    m.box(41.1,-2,z,3.6,9.6,2.9,"dfe3d8",bottom=False)
    # Curved air intakes along both edges.
    for y,s,xs in ((-17,-1,(-178.5,-166,-148,-105,-74.5,-50.5,-20,22.5)),
                   (15,1,(-178,-166,-154,-105,-74.5,-50.5,-20,22.5))):
        for x in xs:
            m.box(x,y,z,1.3,1.3,1.0,GRAY,top=False,bottom=False)
            m.beam((x,y+.5*s,z+1.45),(x,y-1.*s,z+1.9),.85,GRAY,8 if m.detail else 5)
            if m.detail:
                m.beam((x,y-1.*s,z+1.9),(x,y-1.05*s,z+1.92),.8,DARK,8,.02)
    # Lamp masts at measured spacing.
    for i,x in enumerate(LAMPS):
        for y,s in ((-18.2,1),(14.9,-1)):
            if y > 0 or i not in (0,2,3,8):
                m.column(x,y,z,.16,8.2,STEEL,5 if m.detail else 3,.1,cap=False)
                m.box(x,y+s*.6,z+8.05,.45,1.3,.2,STEEL)
                if m.detail:
                    m.box(x,y+s*.75,z+7.98,.36,.8,.07,lit("ffdca6"))
                m.light(x,y+s*2,z+.1,8.5,"ffc98a")
    stalls(m,z)


def stalls(m, z):
    """Slanted stalls and an illustrative scatter of parked cars."""
    rows = ((11.5,-168,28,.5,1), (3.8,-196,20,-.45,0), (-1.2,-196,20,-.45,0), (-13.8,-200,0,.5,1))
    tints = ("d9dcdc","39424b","8d949a","2e3a4f","b8bcbe","9c3b36","22292f","e9e9e4","44668f")
    for r,(y,x0,x1,lean,_) in enumerate(rows):
        n = int((x1-x0)/2.9)
        for i in range(n):
            x = x0+2.9*i
            if r in (1,2) and -68 < x < -57 or any(a-3 < x < b+3 for a,b in
                    ((-194,-187.5),(-153,-144.5),(-104,-96),(-48,-41.5))) and r == 0:
                continue
            if m.detail:
                u = 2.4*lean
                m.quad((x-1.45-u,y-2.4,z+.04),(x-1.33-u,y-2.4,z+.04),
                       (x-1.33+u,y+2.4,z+.04),(x-1.45+u,y+2.4,z+.04),WHITE)
            k = (i*37+r*53+i*i*5) % 23
            if k < 9:
                a = pi/2-.45*(1 if lean > 0 else -1)
                paint = metal(tints[(i*5+r*2+k)%9])
                if not m.detail:
                    m.quad(*[(*q,z+1.) for q in rectangle(x,y,4.4,1.8,a)],paint)
                else:
                    m.box(x,y,z+.25,4.4,1.8,.75,paint,a,bottom=False)
                    m.box(x,y,z+1.,2.3,1.6,.5,glass("2b3a45"),a,top=paint,bottom=False)
    if not m.detail:
        for y in (3.8,-1.2):
            m.quad((-197,y-.06,z+.04),(20,y-.06,z+.04),(20,y+.06,z+.04),(-197,y+.06,z+.04),WHITE)


def gangway(m, x0, x1, edge, ship, low, high, mast):
    """Travelling boarding bridge: two portal towers carrying glazed tubes.

    edge and ship are the y positions of the two tubes, low and high their tops.
    """
    z = D
    r = .24
    s = 1 if ship > edge else -1
    ya, yb = edge-1.6*s, ship+1.6*s
    for x in (x0,x1):
        for y in (ya,yb):
            m.box(x,y,z+.7,.6,.6,mast-.7,STEEL,bottom=False)
            m.box(x,y,z,2.2,.7,.7,GRAY,bottom=False)
        m.box(x,(ya+yb)/2,z+mast-.6,.5,abs(yb-ya),.6,STEEL)
        m.beam((x,ya,z+low-3),(x,yb,z+.9),r,STEEL,4)
        m.box(x,(edge+ship)/2,z+low-3.6,2.6,abs(ship-edge)+3,.35,STEEL)
    for y,t in ((edge,low),(ship,high)):
        m.box((x0+x1)/2,y,z+t-3.1,x1-x0,2.5,.4,WHITE)
        m.box((x0+x1)/2,y,z+t-2.7,x1-x0,2.3,2.4,GREENWALL,top=False,bottom=False)
        m.box((x0+x1)/2,y,z+t-.3,x1-x0,2.6,.3,WHITE)
        n = 8
        step = (x1-x0)/n
        for i in range(n):
            if m.detail:
                for e in (-1.2,1.2):
                    m.box(x0+step*i,y+e,z+t-2.7,.16,.14,2.4,STEEL,top=False,bottom=False)
            # Zigzag truss below the tube.
            a,b = (t-3.1,t-5.2) if i%2 else (t-5.2,t-3.1)
            if m.detail or i%2:
                m.beam((x0+step*i,y,z+a),(x0+step*(i+1),y,z+b),.16,STEEL,4 if m.detail else 3)
        m.box((x0+x1)/2,y,z+t-5.35,x1-x0,.35,.3,STEEL)
    # Cab at the ship side and link back to the gallery.
    m.box(x1+1.9,(edge+ship)/2,z+low-3.1,3.2,abs(ship-edge)+2,3.0,WHITE)
    face = SOUTH if s < 0 else NORTH
    m.box(x1+1.9,(face+edge)/2,z+low-3.1,2.6,abs(face-edge)+.2,2.8,PANEL)
    if m.detail:
        m.wall((x1+3.51,-99),(x1+3.51,99)).panel(99+(edge+ship)/2,z+low-2.1,3.2,1.2,glass("38525c"),out=.03)


def shore_end(m):
    # Brick stair tower at the south corner, joined to the parking level.
    m.box(78.4,-20.2,D,6.4,3.4,17.9,BRICK,top="d8d0bf",bottom=False)


def build(m):
    deck(m)
    shell(m)
    parking(m)
    gangway(m,-115.5,-91.5,-21.6,-29.4,11.0,9.4,14.2)
    gangway(m,-9.5,14.2,-21.6,-29.4,10.0,8.6,14.2)
    gangway(m,-94,-69.5,19.9,25.2,10.8,12.3,13.8)
    gangway(m,-45.5,-20.5,19.9,25.2,10.8,12.6,14.6)
    shore_end(m)
    for x in range(-200,80,28):
        m.light(x,-20.5,D+.1,7,"ffcf94")
        m.light(x,18.5,D+.1,7,"ffcf94")
