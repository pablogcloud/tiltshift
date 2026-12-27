"""Pier 98, the working utility pier at the foot of West 58th Street.

Local x runs along the pier from the Hudson toward the shore, y toward Pier 99.
The brick pump house, its wedge roof, a white steel gantry and the exposed
river-water and fuel pipes are the landmark. Heights are above the river.
"""
from math import hypot
from art import brick, glass, lit, metal, room_window

G = .8                        # deck, kept low to meet the map's flat shore
WEST, EAST = -93.6, 78.2      # surveyed ends
SOUTH, NORTH = -9.7, 8.35     # surveyed sides
GATE = -7.2                   # vehicle gate south of this line
PEAK = G+11.58                # surveyed 38 ft roof height

BRICK = brick("b89c7c")
TRIM = "8d7963"
CLAD = "a9b6bc"
SALMON = "a5847a"
TAR = "4b4a4b"
WHITE = "d3d8d6"
STEEL = metal("aab3b6")
SILVER = metal("a4abaa")
RED = metal("b4574a")
YELLOW = "d9ae3f"
LOUVER = "7d6c58"
PLANK = ("b7a57f", "ac9a75")
CONCRETE = "aaa395"
FENDER = "4c443b"
PILE = "5d5044"
DARK = metal("4a5357")

# Pump house from the building survey. The east wing turns slightly off the axis.
HALL = [(11.9,-.3),(35.7,-.3),(35.7,7.95),(11.9,7.95)]
WEDGE = [(35.7,-2.3),(39.2,-2.3),(44.8,-.77),(42.95,6.6),(39,5.8),(35.7,5.8)]
ANNEX = [(44.8,-.77),(54.5,1.9),(52.4,9),(42.95,6.6)]

PLACE = dict(name="Pier 98", at=[-73.9952,40.7728], angle=-29.04, group="attraction",
             order=60, anchor=[32,0,15], view=[20,-1,5,18.1,58,12], detail=80,
             area=[(WEST,SOUTH),(EAST,SOUTH),(EAST,NORTH),(WEST,NORTH)],
             replace=[[(11.6,-2.6),(39.4,-2.7),(54.9,1.7),(52.6,8.3),(11.6,8.3)]],
             clear=[[(WEST,SOUTH),(EAST,SOUTH),(EAST,NORTH),(WEST,NORTH)]],
             pierCut=[[(WEST-.4,SOUTH-.4),(EAST,SOUTH-.4),(EAST,NORTH+.4),(WEST-.4,NORTH+.4)]])


def flat(m, x0, x1, y0, y1, z, tint):
    m.quad((x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z),tint)


def pipe(m, path, r, tint=SILVER, n=7):
    m.rail(path, r, tint, n if m.detail else 4)


def railing(m, path, tint=STEEL, step=2.4, h=1.05):
    for a,b in zip(path,path[1:]):
        m.beam((*a[:2],a[2]+h),(*b[:2],b[2]+h),.045 if m.detail else .07,tint,3)
        if not m.detail:
            continue
        m.beam((*a[:2],a[2]+h*.5),(*b[:2],b[2]+h*.5),.03,tint,3)
        n = max(1,round(hypot(b[0]-a[0],b[1]-a[1])/step))
        for i in range(n+1):
            p = [u+(v-u)*i/n for u,v in zip(a,b)]
            m.box(*p,.07,.07,h,tint,bottom=False)


def deck(m):
    # Timber apron on the berth side, concrete under the plant.
    n = 62 if m.detail else 1
    for i in range(n):
        a,b = (WEST+(56-WEST)*k/n for k in (i,i+1))
        flat(m,a,b,SOUTH,-2.7,G,PLANK[i%2])
    flat(m,56,EAST,SOUTH,-2.7,G,CONCRETE)
    flat(m,WEST,EAST,-2.7,NORTH,G,CONCRETE)
    ring = [(WEST,SOUTH),(EAST,SOUTH),(EAST,NORTH),(WEST,NORTH)]
    for i in range(4):
        a,b = ring[i],ring[(i+1)%4]
        m.quad((*a,G-.55),(*b,G-.55),(*b,G),(*a,G),CONCRETE if i==1 else FENDER)
    under = [(WEST+1,SOUTH+1),(EAST,SOUTH+1),(EAST,NORTH-1),(WEST+1,NORTH-1)]
    m.sides(under,-1.2,under,G-.55,"353633")
    m.cap(under[::-1],G-.56,"353633")
    step = 4.3 if m.detail else 17.2
    for i in range(int((EAST-WEST)/step)+1):
        x = min(WEST+.4+i*step,EAST-.5)
        for y in (SOUTH-.12,NORTH+.12):
            m.column(x,y,-1.2,.24,G-.1+1.2,PILE,6 if m.detail else 4,cap=False)
    # Kerb timbers and yellow bollards.
    for y,end in ((SOUTH+.18,EAST),(NORTH-.18,EAST)):
        m.box((WEST+end)/2,y,G,end-WEST,.32,.28,FENDER,bottom=False)
    m.box(WEST+.18,(SOUTH+NORTH)/2,G,.32,NORTH-SOUTH-.7,.28,FENDER,bottom=False)
    if m.detail:
        for i in range(11):
            x = -88+i*14
            m.column(x,SOUTH+1,G,.24,.62,YELLOW,8)
            m.column(x,SOUTH+1,G+.62,.34,.14,YELLOW,8)


def shed(m):
    """Low pipe gallery that fills the outer pier."""
    x0,x1,y0,y1,top = -82,11.9,-.8,4.3,G+2.7
    ring = [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    m.prism(ring,G,top,BRICK,TAR)
    if m.detail:
        m.box((x0+x1)/2,y0-.04,top-.22,x1-x0,.12,.26,TRIM)
        m.box((x0+x1)/2,y1+.04,top-.22,x1-x0,.12,.26,TRIM)
        for i in range(18):
            m.box(-79+i*5.2,y0-.03,G+1.2,2.5,.08,.85,LOUVER)
        for i in range(9):
            m.box(-76+i*10.4,1.75,top,.14,5,.12,"77787a",bottom=False)
    # Conduits laid along the roof.
    for y,r,c in ((.3,.13,SILVER),(1.0,.1,RED),(3.4,.13,STEEL)):
        z = top+.32
        pipe(m,[(x0+2,y,z),(x1,y,z)],r,c,5)
    # Small hut on the north walkway and the shelter at the outer end.
    m.box(-61.8,6.3,G,4.4,2.1,2.5,WHITE,bottom=False)
    m.box(-88.5,4.2,G,3,2.6,2.6,BRICK,top=CONCRETE,bottom=False)
    if m.detail:
        railing(m,[(-80,7.7,G),(10,7.7,G)],step=4.5)
        m.box(-88.5,2.88,G,.95,.06,2.05,DARK)


def house(m):
    top = G+9.3
    m.prism(HALL,G,top,BRICK,SALMON)
    # Pale cladding on the outer half, tan brick toward the shore.
    m.box(17.2,-.34,G+4.4,10.5,.14,4.9,CLAD)
    m.box(11.86,3.82,G+4.4,.14,8.2,4.9,CLAD)
    if m.detail:
        for a,b in zip(HALL,HALL[1:]+HALL[:1]):
            w = m.wall(a,b)
            w.box(w.length/2,top-.28,w.length+.2,.22,.36,TRIM)
        for x in (24.8,29.2,33.4):
            m.box(x,-.35,G+7.1,3.1,.12,1.15,LOUVER)
            for k in range(3):
                m.box(x,-.43,G+7.28+k*.33,3.1,.08,.07,TRIM)
        for i in range(4):
            m.box(14.8+i*5.8,8,G+6.8,2.6,.12,1.2,LOUVER)
        for x in (15,21.5):
            m.box(x,-.44,G+5.7,1.5,.08,1.2,room_window("51656f",x,-.4,G+5.7))
        m.box(27.5,-.36,G,1.1,.1,2.2,DARK)
        for x,y in ((17,4.6),(30,2.7)):
            m.box(x,y,top,1.7,1.3,.95,STEEL,bottom=False)
    railing(m,[(12.1,-.1,top),(35.5,-.1,top),(35.5,7.75,top),(12.1,7.75,top),(12.1,-.1,top)],WHITE)

    # Single-pitch roof climbs toward the shore and stops at a sheer end wall.
    def z(p):
        return G+9.35+(PEAK-G-9.35)*max(0,min(1,(p[0]-35.7)/(42.95-35.7)))
    n = len(WEDGE)
    for i in range(n):
        a,b = WEDGE[i],WEDGE[(i+1)%n]
        m.quad((*a,G),(*b,G),(*b,z(b)),(*a,z(a)),BRICK)
        if m.detail:
            m.beam((*a,z(a)),(*b,z(b)),.13,"4a4643",4)
    for i in range(1,n-1):
        m.tri(*[(*p,z(p)) for p in (WEDGE[0],WEDGE[i],WEDGE[i+1])],TAR)

    # White equipment enclosure at the foot of the end wall.
    m.prism(ANNEX,G,G+5.2,WHITE,"dfe1dd")
    if m.detail:
        w = m.wall(*ANNEX[:2])
        for s in (2.1,5,7.9):
            w.box(s,G+2.9,2.1,.1,1.25,"808b90")
        w.box(5,G,1.1,.1,2.15,DARK)
        w.box(w.length/2,G+5.0,w.length+.2,.2,.3,STEEL)


def gantry(m):
    """Cross-braced lifting frame over the cooling-water intake."""
    x0,x1,y0,y1 = 57,70.5,-6.2,3
    top = G+11
    r = .23
    n = 4
    for x in (x0,x1):
        for y in (y0,y1):
            m.box(x,y,G,.5,.5,top-G,WHITE,bottom=False)
    for z in (top-.25,top-1.75):
        for a,b in (((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0))):
            m.beam((*a,z),(*b,z),r,WHITE,n)
    for y in (y0,y1):
        m.beam((x0,y,G+1.1),(x1,y,top-1.75),.17,WHITE,n)
        m.beam((x0,y,top-1.75),(x1,y,G+1.1),.17,WHITE,n)
        if m.detail:
            m.box((x0+x1)/2,y,(G+top)/2-.95,1.15,.14,1.15,WHITE)
            for i in range(6):
                a = x0+(x1-x0)*i/6
                b = x0+(x1-x0)*(i+1)/6
                p,q = (top-1.75,top-.25) if i%2 else (top-.25,top-1.75)
                m.beam((a,y,p),(b,y,q),.09,WHITE,n)
    for x in (x0,x1):
        m.beam((x,y0,G+5),(x,y1,top-1.75),.14,WHITE,n)
        if m.detail:
            m.beam((x,y0,top-1.75),(x,y1,G+5),.14,WHITE,n)
    for i in range(1,5 if m.detail else 3):
        x = x0+(x1-x0)*i/(5 if m.detail else 3)
        m.beam((x,y0,top-.25),(x,y1,top-.25),.15,WHITE,n)
    if m.detail:
        m.beam((x0,y0,top-.25),(x1,y1,top-.25),.1,WHITE,n)
        m.beam((x0,y1,top-.25),(x1,y0,top-.25),.1,WHITE,n)
    # Pump cabinet, intake pumps and yellow guard rail below.
    m.box(59.8,-4.6,G,5,2.5,3.4,WHITE,bottom=False)
    if m.detail:
        m.box(60.6,-5.88,G+.7,1.5,.08,1.9,"8f999d")
        for x in (64.6,67.2):
            m.column(x,-1.2,G,.62,1.5,"5d8198",10)
            m.column(x,-1.2,G+1.5,.36,.9,STEEL,8)
        railing(m,[(63.2,-6.9,G),(72.3,-6.9,G),(72.3,-3.2,G)],YELLOW,1.8)


def pipes(m):
    # Insulated river-water mains leave the pump house, cross the gantry
    # and drop into the deck beside the bulkhead.
    for x,y,z,r in ((38.2,-3.3,G+7.4,.43),(40.4,-3.8,G+6.3,.43)):
        pipe(m,[(x-1.6,-2.3,z+1.6),(x-1.2,y,z+1.5),(x-.5,y,z+.35),(x+.5,y,z),
                (75.2,y,z),(76.1,y,z-.35),(76.5,y,z-1.2),(76.5,y,G)],r,SILVER,8)
    pipe(m,[(14,-1.15,G+9),(34.5,-1.15,G+9),(36.2,-2.9,G+8.6)],.34,SILVER,8)
    pipe(m,[(50,3.6,G+5.2),(50,3.6,G+6.9),(51,3.6,G+7.3),(73.4,3.6,G+7.3),
            (74.3,3.6,G+6.9),(74.6,3.6,G+6),(74.6,3.6,G)],.42,SILVER,8)
    pipe(m,[(52.6,5.2,G+4.4),(72.2,5.2,G+4.4),(72.8,5.2,G+3.8),(72.8,5.2,G)],.3,STEEL)
    # Fuel lines in a long rack between the berth and the gallery.
    lines = ((-1.55,G+2.75,.14,RED),(-1.95,G+2.75,.14,RED),(-1.55,G+2.05,.12,SILVER),
             (-1.95,G+1.35,.15,RED),(-1.55,G+.75,.12,SILVER))
    for i,(y,z,r,c) in enumerate(lines):
        if m.detail or i in (0,2,3):
            pipe(m,[(-83,y,z),(34,y,z),(37,y-1.6,z),(56,y-1.6,z)],r if m.detail else .19,c,5)
    for i in range(20 if m.detail else 7):
        x = -82+i*(6.1 if m.detail else 19.3)
        for y in ((-1.32,-2.2) if m.detail else (-1.75,)):
            m.box(x,y,G,.16,.16,3.1,WHITE,bottom=False)
        if m.detail:
            for h in (.55,1.12,1.85,2.55):
                m.box(x,-1.76,G+h,.1,.95,.08,STEEL)
    # Tall supports that carry the mains past the end wall.
    for x in (42.2,46.6,51,54.8,72.8):
        for y in ((-3,-4.45) if m.detail else (-3.7,)):
            m.box(x,y,G,.24,.24,8.3,WHITE,bottom=False)
        if m.detail:
            for h in (5.7,6.85):
                m.box(x,-3.72,G+h,.18,1.5,.14,WHITE)
    # Loading platforms with short stairs.
    for x in (-72,-46,-20,8,31):
        m.box(x,-3.1,G+2.95,2.6,1.5,.12,STEEL)
        if m.detail:
            for u in (-1.2,1.2):
                for v in (-3.75,-2.45):
                    m.box(x+u,v,G,.12,.12,2.95,WHITE,bottom=False)
            railing(m,[(x-1.25,-2.45,G+3.07),(x-1.25,-3.78,G+3.07),(x+1.25,-3.78,G+3.07),
                       (x+1.25,-2.45,G+3.07)],WHITE,1.3)
            for v in (-3.65,-2.75):
                m.beam((x+1.3,v,G+2.95),(x+3.5,v,G),.07,STEEL,4)
            for k in range(7):
                m.box(x+1.55+k*.29,-3.2,G+2.55-k*.39,.27,.86,.05,STEEL)


def lights(m):
    for x,y,h in ((-86,-1.9,9.5),(-52,-2.6,9.5),(-13,-2.6,9.5),(33.2,-4.9,12.2),(71.8,-8.6,9.5)):
        m.column(x,y,G,.13,h,STEEL,6 if m.detail else 4,.08)
        m.box(x,y,G+h-.05,1.5,.12,.12,DARK)
        for u in (-.62,.62):
            m.box(x+u,y,G+h,.52,.42,.4,DARK)
            m.quad((x+u-.2,y-.225,G+h+.06),(x+u+.2,y-.225,G+h+.06),
                   (x+u+.2,y-.225,G+h+.34),(x+u-.2,y-.225,G+h+.34),lit("fff0ce"))
        m.light(x,y-1,G+.4,11,"ffd7a0")


def shore(m):
    # Guard booth and the ribbed screen along the bikeway.
    m.box(73.7,-5.8,G,3.6,2.4,2.9,WHITE,bottom=False)
    m.box(73.7,-5.8,G+2.9,4.2,3,.22,STEEL)
    for a,b in ((GATE+.1,NORTH-.2),):
        m.box(77.75,(a+b)/2,G,.12,b-a,2.7,metal("8e999d"),bottom=False)
        if m.detail:
            for i in range(int((b-a)/1.25)+1):
                m.box(77.62,a+i*1.25,G,.14,.12,2.85,STEEL,bottom=False)
    if m.detail:
        m.box(73.1,-7.03,G+1.1,1.5,.06,1.1,lit("ffe2ad"))
        m.box(75,-7.03,G+.05,.8,.06,2.1,glass("4c636d"))
        m.beam((77.7,SOUTH+.4,G+1),(77.7,GATE,G+1),.07,YELLOW,4)
        m.box(77.7,SOUTH+.4,G,.16,.16,1.1,YELLOW)
        for x,y,w,d,h in ((62,6.2,3.4,1.5,2.1),(68.4,6.4,2.2,1.6,1.7),(74.6,.6,1.6,2.2,1.9)):
            m.box(x,y,G,w,d,h,STEEL,bottom=False)


def build(m):
    deck(m)
    shed(m)
    house(m)
    gantry(m)
    pipes(m)
    lights(m)
    shore(m)
