"""Battery Park City Ferry Terminal, afloat in the Hudson at the foot of Vesey Street.

Three bays of white membrane share one barge. Each bay is high in the middle and
low at its two ends, while its long edges are low in the middle and high at the
ends, so every quarter is a twisted sheet between straight tubes. Glass covers
the wedge between neighboring bays. Local x runs toward the esplanade and y
upriver. Heights are above the river on the map.
"""
from math import atan2, hypot
from art import clear_glass, glass, metal, pavement, warm, washed

LOW = .75                 # the map's shore sits lower than the real one
H = lambda z: z-LOW       # survey height to model height

FABRIC = "f7f5ee"
UNDER = washed("ddd3b6")
SEAM = "b4b8b5"
TUBE = metal("9aa5ab")
STEEL = metal("aab6b8")
HULL = "b9c7cf"
RUST = "8d6656"
DECK = "a4afb3"
FLOOR = washed("77705f")
RUBBER = "30363a"
PILE = "3d4144"
CONCRETE = "b8b3a8"
PANE = clear_glass("74bfb7")
CANOPY = glass("6d9a98")
WEDGE = glass("486c6f")
DARK = "3a4447"
LAMP = warm("ffd9a0")
WALK = pavement("e9dcc3")

BAYS = (-17.3, 1.0, 19.2)
GAPS = (-8.15, 10.1)
WEST, EAST = -27.6, 28.4
END, TIP = 25.2, 27.3     # bay ends, and the glazed ridges beyond them
NODE, CORNER, RIDGE = 8.8, 12.4, 13.8
BARGE = [(27.3,-10),(27.7,0),(27.3,8.2),(26.5,24.5),(13.1,26.5),(13.1,27.8),(-9.7,28),
         (-22.6,26.7),(-26.5,25.4),(-28.9,22.7),(-29.4,19.3),(-29,-19.8),(-27.9,-23.9),
         (-22.3,-26.5),(-15.1,-27.2),(20.7,-27.2),(26.1,-26.2)]
SHORE = 33.4
LAND = 1.0                 # gangway sill at the map's esplanade
# Gangway: y range over the water.
GANGWAYS = ((8.4,16.9),(-18.9,-10.2))
# Mooring dolphins. The outer pair stands beyond the surveyed area.
PILES = ((.8,37.4),(19.2,37.2),(.8,-38.3),(19.1,-38.2),(1,52),(1.5,-53))

PLACE = dict(name="Battery Park City Ferry Terminal", at=[-74.01778,40.715], angle=-7.7,
             group="attraction", order=52, detail=95, anchor=[1,0,15],
             view=[2,0,5,18.7,47,33],
             clear=[[(26.8,8),(38,8),(38,17.3),(26.8,17.3)],[(26.8,-19.3),(38,-19.3),(38,-5),(26.8,-5)]],
             roadCut=[[(-31,-3.4),(36.08,-3.4),(36.08,1.2),(-31,1.2)]],
             pierCut=[[(-31,-29),(33.6,-29),(33.6,29.5),(-31,29.5)]])


def edge_z(y):
    return H(NODE+(CORNER-NODE)*abs(y)/END)


def spine_z(y):
    """Sagging centerline of a bay, a smooth curve through the surveyed heights."""
    return H(9+5.8*(1-abs(y)/END)**1.44)


def edges_at(i, y):
    """Both long edges of a bay. Outer edges lean in, inner ones part for the glass."""
    t = abs(y)/END
    left = WEST+2.3*t if i == 0 else GAPS[i-1]+.12+2*t
    right = EAST-2.1*t if i == 2 else GAPS[i]-.12-2*t
    return left, right


def membrane(m, i):
    def at(side, u, y, drop=0):
        x = edges_at(i,y)[side]
        return BAYS[i]+(x-BAYS[i])*u, y, spine_z(y)+(edge_z(y)-spine_z(y))*u-drop

    # The lining follows the same facets and diagonals, so it stays below the top.
    rows, columns = (12,5) if m.detail else (5,2)
    for tint, drop in ((FABRIC,0),(UNDER,.2)):
        for s in (-1,1):
            for side in (0,1):
                for j in range(rows):
                    y0, y1 = s*END*j/rows, s*END*(j+1)/rows
                    for k in range(columns):
                        u, v = k/columns, (k+1)/columns
                        a, b, c, d = (at(side,u,y0,drop),at(side,v,y0,drop),
                                      at(side,v,y1,drop),at(side,u,y1,drop))
                        up = (side == 0) != (s > 0)
                        m.quad(*((a,b,c,d) if up != bool(drop) else (a,d,c,b)),tint)


def frame(m, i):
    c = BAYS[i]
    n = 7 if m.detail else 3
    mid = edges_at(i,0)
    for s in (-1,1):
        ends = edges_at(i,s*END)
        node = (c,s*END,H(9.0))
        for side in (0,1):
            corner = (ends[side],s*END,H(CORNER))
            outer = (i,side) in ((0,0),(2,1))
            m.beam((mid[side],0,H(NODE)),corner,.3 if outer else .17,TUBE,n)
            m.beam(node,corner,.27,TUBE,n)
            if m.detail:
                # Transverse rafter, halfway along each quarter.
                y = s*13
                e = (edges_at(i,y)[side],y,edge_z(y)-.3)
                m.beam((c,y,H(11)-.32),e,.14,TUBE,5)
                m.beam((c,y,H(11)+.03),(e[0],y,edge_z(y)+.03),.05,SEAM,3)
                m.beam((c,0,H(9)),(c+(e[0]-c)*.55,s*13,H(10.4)),.15,TUBE,5)
        # Leaning column under each low point.
        m.beam((c,s*20.6,H(1.5)),(c,s*END,H(9.0)),.52,TUBE,10 if m.detail else 5,.42)
    for side in (0,1):
        # Tie across the middle and struts up to the peak.
        m.beam((mid[side],0,H(NODE)-.1),(c,0,H(8.9)),.16,TUBE,5 if m.detail else 3)
        if m.detail:
            m.beam((c,0,H(8.9)),(c+(mid[side]-c)*.45,0,H(12)),.13,TUBE,5)
            m.beam((c,0,H(14.8)+.03),(mid[side],0,H(NODE)+.06),.06,SEAM,3)
    if m.detail:
        m.beam((c,0,H(8.9)),(c,0,H(14.5)),.16,TUBE,6)
    m.column(c,0,H(14.62),.75,.4,STEEL,10 if m.detail else 5,.22)


def wedge(m, x):
    """Glazed ridge between two bays, ending in a tall kinked gable over each slip."""
    left, right = (max(b for b in BAYS if b < x), min(b for b in BAYS if b > x))
    for s in (-1,1):
        o = (x,0,H(NODE))
        a, b = (x-2.12,s*END,H(CORNER)), (x+2.12,s*END,H(CORNER))
        tip = (x,s*TIP,H(RIDGE))
        for tri in ((o,tip,a),(o,b,tip)):
            tri = tri if s > 0 else tri[::-1]
            m.tri(*tri,WEDGE)
            m.tri(*[(p,q,z-.1) for p,q,z in tri[::-1]],DARK)
        l, r = (left,s*END,H(9.0)), (right,s*END,H(9.0))
        kink = (x,s*(END+.7),H(10.2))
        for tri in ((l,kink,tip),(kink,r,tip)):
            m.tri(*tri,PANE)
            m.tri(*tri[::-1],PANE)
        for p in (l,r):
            m.beam(p,tip,.13,TUBE,5 if m.detail else 3)
            m.beam(p,kink,.13,TUBE,5 if m.detail else 3)
        m.beam(o,tip,.09,STEEL,4 if m.detail else 3)
        if not m.detail:
            continue
        for k in range(3,12):
            t = k/12
            y, z = s*(END+(TIP-END)*t)*t, H(NODE+(RIDGE-NODE)*t)+.05
            for d in (-2.12,2.12):
                m.beam((x,s*TIP*t,z),(x+d*t,s*END*t,H(NODE+(CORNER-NODE)*t)+.05),.05,STEEL,3)
        # Mullions climb from the kinked sill to the raking head.
        for p in (l,r):
            for t in (.22,.41,.6,.8):
                foot = tuple(u+(v-u)*t for u,v in zip(p,kink))
                head = tuple(u+(v-u)*t for u,v in zip(p,tip))
                m.beam(foot,head,.045,STEEL,3)
        m.beam(kink,tip,.07,STEEL,4)


def glass_wall(m, a, b, z, top, step=2.6):
    """Clear screen between slim posts, visible from both sides."""
    length, turn = hypot(b[0]-a[0],b[1]-a[1]), atan2(b[1]-a[1],b[0]-a[0])
    low, high = z if isinstance(z,tuple) else (z,z)     # a sill may follow a ramp
    quad = [(*a,low),(*b,high),(*b,top),(*a,top)]
    m.quad(*quad,PANE)
    m.quad(*quad[::-1],PANE)
    n = max(1,round(length/step)) if m.detail else 1
    for i in range(n+1):
        x, y = (p+(q-p)*i/n for p,q in zip(a,b))
        sill = low+(high-low)*i/n
        m.box(x,y,sill,.13,.2,top-sill,STEEL,turn,bottom=False)
    for t in ((1,.5,0) if m.detail else (1,)):
        ends = [(*p,q+.06+(top-.14-q)*t) for p,q in ((a,low),(b,high))]
        m.beam(*ends,.07,STEEL,4 if m.detail else 3)


def rail(m, a, b, z, posts=2.1):
    low, high = z if isinstance(z,tuple) else (z,z)
    m.beam((*a,low+1.05),(*b,high+1.05),.045,STEEL,4)
    m.wire((*a,low+.55),(*b,high+.55),.02,STEEL)
    n = max(1,round(hypot(b[0]-a[0],b[1]-a[1])/posts))
    for i in range(n+1):
        x, y = (p+(q-p)*i/n for p,q in zip(a,b))
        m.box(x,y,low+(high-low)*i/n,.07,.07,1.05,STEEL,bottom=False,top=False)


def tower(m, x, y, s):
    """Braced fender frame beside a bow slip."""
    top = H(3.6)
    m.box(x,y+s*.95,-.7,.95,.42,top+.7,RUBBER)
    if not m.detail:
        return
    for d in (-.24,.0,.24):
        m.box(x+d*1.2,y+s*1.2,-.7,.17,.14,top+.6,"454c50")
    for d in (-.45,.45):
        for e in (-.6,.6):
            m.box(x+d,y+e,-.6,.13,.13,top+.6,STEEL,bottom=False)
        for z in (.1,1.3):
            m.beam((x+d,y-.6,z),(x+d,y+.6,z+1.2),.05,STEEL,4)
    m.box(x,y,top-.1,1.1,1.4,.1,STEEL)


def slip(m, x, s):
    """Covered boarding ramp running out to a bow slip."""
    inner, outer = 19.9, 28.6
    w = 2.05
    a, b = s*inner, s*outer
    m.quad(*[(x+p,q,z) for p,q,z in ((-1.7,a,H(2.6)),(1.7,a,H(2.6)),(1.7,b,H(2.9)),(-1.7,b,H(2.9)))][::s],DECK)
    m.box(x,s*(outer-.4),H(2.3),3.4,.8,.55,STEEL)
    m.box(x,s*24.3,H(6.62),w*2+.5,9.6,.16,CANOPY)
    m.box(x,s*(outer+.1),H(6.45),w*2+.5,.16,.42,STEEL)
    m.box(x,s*(outer+.21),H(6.5),2.4,.08,.14,LAMP)
    m.light(x,s*26,H(4),5,"ffb45e")
    for d in (-w,w):
        glass_wall(m,(x+d,a),(x+d,s*27.2),H(2.2),H(6.5),2.4)
        tower(m,x+d*1.42,s*27.8,s)
        if m.detail:
            m.box(x+d,s*28.5,H(1.5),.17,.17,H(6.5)-H(1.5),STEEL,bottom=False)
            rail(m,(x+d*.8,a),(x+d*.8,b),H(2.75))
            for y0,y1 in ((20.2,23.6),(27.2,23.6)):
                m.beam((x+d,s*y0,H(2.3)),(x+d,s*y1,H(6.4)),.06,STEEL,4)
    if m.detail:
        for k in range(6):
            m.box(x,s*(20.2+k*1.63),H(6.78),w*2+.5,.09,.09,STEEL)
        m.box(x,s*26,H(6.5),2.2,.16,.08,LAMP)


def side_slip(m, y):
    """Raised loading platform and short canopy on the river side."""
    m.box(-27.7,y,H(1.5),3,4,1.35,STEEL)
    m.box(-26.2,y,H(6.75),4.4,5,.16,CANOPY)
    m.box(-28.35,y,H(6.5),.16,5,.4,STEEL)
    m.box(-28.46,y,H(6.55),.08,2.4,.14,LAMP)
    m.light(-27,y,H(4),5,"ffb45e")
    for d in (-2.1,2.1):
        m.box(-28.2,y+d,H(1.5),.17,.17,H(6.7)-H(1.5),STEEL,bottom=False)
        if m.detail:
            m.box(-24.6,y+d,H(1.5),.17,.17,H(6.7)-H(1.5),STEEL,bottom=False)
            m.beam((-28.2,y+d,H(3.2)),(-24.6,y+d,H(6.5)),.05,STEEL,4)
            rail(m,(-29,y+d*.92),(-26.2,y+d*.92),H(2.85),1.4)
    if m.detail:
        for k in range(4):
            m.box(-28+k*1.2,y,H(6.91),.09,5,.08,STEEL)
        m.box(-29.1,y,H(2.85),.12,1.9,1.25,"cfd6d6")
        m.box(-26.6,y,H(6.66),.16,2.2,.08,LAMP)


def gangway(m, y0, y1):
    """Pair of covered walks joined to the esplanade under one glass portal."""
    a, b = 25.4, SHORE
    c, w = (y0+y1)/2, y1-y0
    walk = [(a,y0),(b,y0),(b,y1),(a,y1)]
    heights = (H(2.55),LAND,LAND,H(2.55))
    top = [(x,y,z) for (x,y),z in zip(walk,heights)]
    m.quad(*top,DECK)
    under = [(x,y,z-.55) for x,y,z in top]
    m.quad(*under[::-1],DARK)
    for i in (0,2):
        j = i+1
        m.quad(under[i],under[j],top[j],top[i],STEEL)
    for y in (y0,y1):
        glass_wall(m,(27.6,y),(b,y),(H(2.35),LAND+.1),H(6.75),1.95)
    # Two glass canopies with an open joint between entry and exit.
    for q in (c-w/4,c+w/4):
        m.box((27.3+b)/2+.35,q,H(6.95),b-27.3+.7,w/2-.35,.14,CANOPY)
        if m.detail:
            for d in (-w/8-.35,0,w/8+.35):
                m.box((27.3+b)/2+.35,q+d,H(7.09),b-27.3+.7,.1,.1,STEEL)
            m.box(30.4,q,H(6.8),1.9,.16,.08,LAMP)
    # Portal at the shore, with its long sign panel left blank.
    for y in (y0,c,y1) if m.detail else (y0,y1):
        m.box(b,y,LAND-.3,.26,.26,H(6.95)-LAND+.3,STEEL,bottom=False)
    m.box(b,c,H(6.4),.24,w,.32,STEEL)
    m.box(b+.16,c,H(5.75),.12,w*.5,.75,DARK)
    if m.detail:
        rail(m,(27,c),(b-.3,c),(H(2.4),LAND+.05))
        for y in (y0+.35,y1-.35):
            rail(m,(27.4,y),(b-.3,y),(H(2.38),LAND+.05))
        for x in (28.6,31):
            m.box(x,c,H(6.5),.16,w,.26,STEEL)
    # Paving between the landing and the promenade.
    with m.drape():
        m.cap([(b-.5,y0-.4),(36.3,y0-.4),(36.3,y1+.4),(b-.5,y1+.4)],.14,WALK)
    m.light(30.6,c,H(5.6),7,"ffc27e",m.detail)


def collar(m, s):
    """Anchor piles in the notch between two bow slips, with their bumper."""
    ring = [(-3.7,27.3),(5.4,27.3),(5.4,29.3),(3.2,31.3),(-1.4,31.3),(-3.7,29.3)]
    path = [(x,s*y,H(1.0)) for x,y in ring[1:]+ring[:1]]
    m.rail(path,.3,DARK,5 if m.detail else 3)
    for x in (-.9,2.7):
        m.column(x,s*29.4,-1,.62,H(2.0)+1,RUST,12 if m.detail else 5,cap=CONCRETE)
        m.beam((x,s*29.2,H(1.6)),(.9+(x-.9)*.25,s*25.6,H(5.2)),.36,STEEL,8 if m.detail else 4)
    m.column(.9,s*25.4,H(1.5),.7,3.9,STEEL,12 if m.detail else 5)


def pile(m, x, y):
    n = 16 if m.detail else 7
    m.column(x,y,-1.2,1.55,H(2.6)+1.2,PILE,n,cap=False)
    m.column(x,y,H(2.6),1.55,.5,PILE,n,.85,cap=False)
    m.column(x,y,H(3.1),.82,1.4,CONCRETE,n)


def hall(m):
    """Waiting room on its raised floor, enclosed by glass windscreens."""
    x0, x1, y0, y1 = -24.6, 26.4, -19.9, 19.9
    m.box((x0+x1)/2,0,H(1.5),x1-x0,y1-y0,1.05,HULL,top=FLOOR,bottom=False)
    z, top = H(2.55), H(6.9)
    for y in (y0,y1):
        # Openings lead to the two covered slip ramps.
        stops = [x0,GAPS[0]-2.05,GAPS[0]+2.05,GAPS[1]-2.05,GAPS[1]+2.05,x1]
        for k in (0,2,4):
            glass_wall(m,(stops[k],y),(stops[k+1],y),z,top)
    for a,b in ((y0,-16.1),(-11.9,11.9),(16.1,y1)):
        glass_wall(m,(x0,a),(x0,b),z,top)
    for a,b in ((y0,-18.9),(-10.2,8.4),(16.9,y1)):
        glass_wall(m,(x1,a),(x1,b),z,top)
    # Restrooms, concession and ticket kiosk.
    m.box(1,0,z,8.4,6.2,2.9,washed("a19c8d"),top="98a3a4")
    m.box(-13.5,0,z,3.2,5,2.6,washed("8a8d80"),top="77898a")
    m.box(16.8,0,z,3,4.4,2.6,washed("8a8d80"),top="77898a")
    if m.detail:
        for s in (-1,1):
            m.box(1,s*3.13,z+.9,4.6,.08,1.2,LAMP)
            for x in (-20,-14.5,-3.5,4.5,14.2,20.5):
                m.box(x,s*12.4,z+.42,.55,5.4,.09,STEEL)
                for d in (-2.2,2.2):
                    m.box(x,s*12.4+d,z,.4,.1,.42,DARK,bottom=False)
            for x in (-17.3,1,19.2):
                m.box(x,s*9,H(8.15),.22,3.2,.1,LAMP)
    for x in GAPS:
        m.column(x,0,z,.34,H(NODE)-z,TUBE,10 if m.detail else 4,cap=False)
    for x in BAYS:
        for y in (-11,11):
            m.light(x,y,H(3.4),8,"ffb45e")


def barge(m):
    m.prism(BARGE,-1.2,H(1.5),HULL,cap=DECK)
    # River side fenders and the masts beneath the two long edges.
    n = 13 if m.detail else 7
    for i in range(n):
        y = -19+38.2*i/(n-1)
        m.box(-29.45,y,-.7,.5,.62,H(2.6)+.7,RUBBER)
    m.column(WEST,0,H(1.5),.26,H(NODE)-H(1.5),TUBE,8 if m.detail else 4,cap=False)
    m.column(EAST-1.2,0,H(1.5),.26,H(NODE)-H(1.5),TUBE,8 if m.detail else 4,cap=False)
    if not m.detail:
        return
    for (a,b) in zip(BARGE,BARGE[1:]+BARGE[:1]):
        m.beam((*a,H(1.5)),(*b,H(1.5)),.09,"d3dbdf",4)
    # Weathered plates near the river side waterline.
    for y,w in ((-15.2,3.6),(-6.6,1.3),(4.7,1.5),(13.8,4.1),(18.2,1)):
        x = -29.2
        m.box(x,y,.02,.24,w,.34,RUST)
    rail(m,(-28.2,-11.4),(-28.2,11.4),H(1.5))
    for s in (-1,1):
        for x in (-22.4,23.6):
            # Bent ventilator and mooring bitts on the open corner decks.
            y = s*23.6
            m.column(x,y,H(1.5),.34,1.15,STEEL,10,cap=False)
            m.beam((x,y,H(2.6)),(x,y+s*.75,H(3.1)),.34,STEEL,10)
            for d in (-1.9,1.9):
                m.column(x+d,y+s*.4,H(1.5),.16,.55,STEEL,8)
                m.box(x+d,y+s*.4,H(1.85),.6,.11,.11,STEEL)


def build(m):
    barge(m)
    hall(m)
    for i in range(3):
        membrane(m,i)
        frame(m,i)
    for x in GAPS:
        wedge(m,x)
        for s in (-1,1):
            slip(m,x,s)
    for y in (-14,14):
        side_slip(m,y)
    for g in GANGWAYS:
        gangway(m,*g)
    for s in (-1,1):
        collar(m,s)
        # Tubes that hold the corner peaks and glazed ridges apart.
        path = [(edges_at(0,s*END)[0],s*END,H(CORNER)+.1)]+[(x,s*(END+.1),H(12.6)) for x in GAPS]
        path.append((edges_at(2,s*END)[1],s*END,H(CORNER)+.1))
        m.rail(path,.17,STEEL,6 if m.detail else 3)
    # Lightning mast on the middle peak and light stays between the crowns.
    m.column(1,0,H(15),.09,6.5,STEEL,5 if m.detail else 3,.05)
    if m.detail:
        for a,b in zip(BAYS,BAYS[1:]):
            m.wire((a,0,H(15)),(b,0,H(15)),.025,STEEL)
        for s in (-1,1):
            m.wire((1,0,H(18)),(1+s*3,s*11,H(11.7)),.02,STEEL)
            for x in (edges_at(0,s*END)[0],edges_at(2,s*END)[1]):
                m.wire((BAYS[0] if x < 0 else BAYS[2],0,H(15)),(x,s*END,H(CORNER)),.02,STEEL)
    for x,y in PILES:
        pile(m,x,y)
