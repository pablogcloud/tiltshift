"""Pier 59, the golf range pier at Chelsea Piers.

Local x runs along the pier from the river toward the street, y toward
Pier 60. Heights are the survey's metres above sea level, which is also the
map's river surface to within a few decimetres.
"""
from math import cos, pi, sin
from art import clear_glass, glass, lit, metal, room_window

DECK = 2.0
GRASS = 2.15
TOP = 49.2                     # upper chord of the net truss
LOW = 47.95                    # lower chord, where the nets hang

STEEL = metal("4b4f50")
CABLE = "3f5a55"
NET = clear_glass("86d2bd")
MESH = clear_glass("4fa283")
CONCRETE = "99958b"
WALK = "93ad92"
TURF = "659468"
FRINGE = "3f6a49"
GREEN = "8cbf66"
RAIL = metal("d5dad7")
BLUE = metal("5b86b4")
DIVIDER = "4f7fc4"
PANEL = "dfe3e2"
ROOF = "59606d"
ROOF_EDGE = "7c8490"
UNIT = metal("c3c7c8")
PANE = "557487"
YELLOW = "e2b93f"
MAT = "3f9a5c"

FRONT, BACK, END = 71.9, 75.8, 93.35  # tee edge, stall back wall, headhouse line
SOUTH, NORTH = -17.6, 18.9             # sides of the tee building
FLOORS = (2.2, 5.9, 10.0, 13.8, 17.8)  # four tee levels and their canopy
STALLS = 13

# Net towers: x, then foot and head on the north side and on the south side.
TOWERS = [(-66.2,21.4,19.8,-19.6,-17.1), (-32.8,21.3,19.7,-19.6,-17.2),
          (.6,21.2,19.6,-19.7,-17.3), (34.2,21,19.5,-19.8,-17.5),
          (67.9,20.8,19.4,-20,-17.9)]
CORNERS = [(-101.2,18.4,-99.9,16.4), (-101.2,-15.1,-99.9,-13.6)]

OUTLINE = [(74,-22.4),(74,24.35),(42.3,25.2),(-12.9,25.7),(-45.7,25.8),(-103.5,24.8),
           (-105.4,23.8),(-106.4,21.8),(-106.5,-18.3),(-105.9,-20),(-104.6,-21.1),(-102.6,-21.5)]
FIELD = [(FRONT+3.5,-16.8),(FRONT+3.5,18.6),(-66.2,19),(-99,15.8),(-99,-13),(-66.2,-16.3)]
UNITS = [(75.2,17.1,4.2,1.7,1),(75,-16.4,4.2,1.5,.9),(81.3,8,2,1.6,1.3),(87.6,14.4,1.7,2.2,1.2),
         (87.5,-8.4,1.7,1.7,1.1)]
# Curbs under the roof units that the map already draws on this building.
CURBS = [(82.5,-14.75,1.7,2.7),(74.6,-5.2,1.6,2.3),(74.45,7.7,2.2,1.8),(78.2,15.5,1.5,2.2),(78.85,1.95,1.6,2.4)]


def mix(a, b, t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def roofline(y):
    """Survey roof height across the tee building, eave to ridge."""
    return 23.75-.27*abs(y) if -4.9 <= y <= 5.9 else 21.4-.27*abs(y)


def tower(m, foot, head, sign):
    """Square lattice mast with a head that cranks in to carry the truss."""
    levels = [(*foot,DECK,1.0),(*mix(foot,head,.4),43,.68),(*head,LOW,.55)]
    def corners(level):
        x,y,z,r = level
        return [(x+a*r,y+b*r,z) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]
    rings = [corners(q) for q in levels]
    for low,high in zip(rings,rings[1:]):
        for a,b in zip(low,high):
            m.beam(a,b,.13 if m.detail else .2,STEEL,3)
    if m.detail:
        stack = [[mix(a,b,i/15) for a,b in zip(*rings[:2])] for i in range(16)]
        stack += [[mix(a,b,i/2) for a,b in zip(*rings[1:])] for i in (1,2)]
        for i,(low,high) in enumerate(zip(stack,stack[1:])):
            for j in range(4):
                k = (j+1)%4
                m.wire(low[j] if i%2 else low[k],high[k] if i%2 else high[j],.05,STEEL)
                m.wire(high[j],high[k],.05,STEEL)
        m.box(*foot,1.9,2.7,2.7,.65,CONCRETE,bottom=False)
    else:
        a,b = rings[:2]
        for i in range(6):
            j = i%4
            m.wire(mix(a[j],b[j],i/6),mix(a[(j+1)%4],b[(j+1)%4],(i+1)/6),.1,STEEL)
    if sign:
        # Blank distance board, facing the tees.
        m.box(foot[0]+1.15,foot[1],DECK+2.6,.12,1.7,2.4,sign)


def truss(m, a, b):
    """Box truss between two mast heads."""
    dx,dy = b[0]-a[0],b[1]-a[1]
    length = (dx*dx+dy*dy)**.5
    nx,ny = -dy/length*.55,dx/length*.55
    def at(t, s, z):
        x,y = mix(a,b,t)
        return x+nx*s,y+ny*s,z
    for s in (-1,1):
        for z in (LOW,TOP-.1):
            m.beam(at(0,s,z),at(1,s,z),.1 if m.detail else .15,STEEL,4 if m.detail else 3)
    n = round(length/(1.7 if m.detail else 5.6))
    for i in range(n):
        p,q = i/n,(i+1)/n
        for s in (-1,1) if m.detail else (0,):
            m.wire(at(p,s,LOW if i%2 else TOP-.1),at(q,s,TOP-.1 if i%2 else LOW),.05 if m.detail else .09,STEEL)
        if m.detail:
            m.wire(at(p,-1 if i%2 else 1,TOP-.1),at(q,1 if i%2 else -1,TOP-.1),.05,STEEL)


def net(m, a, b, inward):
    """Net bay hung from the truss in three swags, tied at two cables."""
    foot = GRASS+.1
    rows = (LOW,42,foot) if m.detail else (LOW,foot)
    n = 4 if m.detail else 1
    for i in range(3):
        p,q = mix(a,b,i/3),mix(a,b,(i+1)/3)
        def at(j, z):
            x,y = mix(p,q,j/n)
            sag = (.25 if z > 45 else 1.35)*sin(pi*j/n)
            return x+inward[0]*sag,y+inward[1]*sag,z
        for hi,lo in zip(rows,rows[1:]):
            for j in range(n):
                m.quad(at(j,lo),at(j+1,lo),at(j+1,hi),at(j,hi),NET)
        if i:
            m.wire((*p,foot),(*p,LOW),.06 if m.detail else .09,CABLE)


def range_nets(m):
    tints = ("c0504a","c0504a","3f9f93","3f9f93","3f72b0")
    north = [CORNERS[0][2:]]+[(t[0],t[2]) for t in TOWERS]
    south = [CORNERS[1][2:]]+[(t[0],t[4]) for t in TOWERS]
    for i,(x,nf,nh,sf,sh) in enumerate(TOWERS):
        tower(m,(x,nf),(x,nh),tints[i])
        tower(m,(x,sf),(x,sh),tints[i])
    for x,y,hx,hy in CORNERS:
        tower(m,(x,y),(hx,hy),None)
    for path,way in ((north,(0,-1)),(south,(0,1)),([north[0],south[0]],(1,0))):
        for a,b in zip(path,path[1:]):
            truss(m,a,b)
            net(m,a,b,way)
    # The last panels run from the end masts to the tee building.
    for (x,y),y2 in ((north[-1],NORTH-.4),(south[-1],SOUTH+.4)):
        m.quad((x,y,GRASS),(FRONT,y2,GRASS),(FRONT,y2,17.8),(x,y,LOW),NET)
        m.wire((x,y,LOW),(FRONT+.4,y2,18),.06,CABLE)
    for x,y in (north[0],south[0],north[-1],south[-1]):
        m.box(x,y,TOP-.1,.35,.35,.6,lit("ff6a55"))


def deck(m):
    m.prism(OUTLINE,-.6,DECK,CONCRETE,cap=WALK)
    # Side walks slope to the lower headhouse esplanade beside the tee building.
    for y0,y1,end in ((-22.4,SOUTH,87.3),(NORTH,24.35,84.2)):
        m.quad((74,y0,DECK),(end,y0,.3),(end,y1,.3),(74,y1,DECK),WALK)
        y = y0 if y0 < 0 else y1
        side = [(74,y,-.6),(end,y,-.6),(end,y,.3),(74,y,DECK)]
        m.quad(*(side if y < 0 else side[::-1]),CONCRETE)
        m.quad((end,y0,-.2),(end,y1,-.2),(end,y1,.3),(end,y0,.3),CONCRETE)
    m.prism(FIELD,DECK-.1,GRASS,FRINGE,cap=TURF)
    # Raised target greens with darker collars.
    for x,y,rx,ry,up in ((-66.4,7.3,4.2,5.4,.95),(-20,.2,5,5.6,.4),(26,-8.5,2.4,2.6,.2),(48,3.5,3,3.4,.12)):
        n = 12 if m.detail else 8
        ring = lambda k: [(x+rx*k*cos(2*pi*i/n),y+ry*k*sin(2*pi*i/n)) for i in range(n)]
        m.prism(ring(1),GRASS-.05,GRASS+up,FRINGE,cap=False,roof=ring(.84))
        m.cap(ring(.84),GRASS+up,GREEN)
        if m.detail:
            m.beam((x,y,GRASS+up),(x,y,GRASS+up+2.2),.05,"f2f1ea",4)
            m.quad((x,y,GRASS+up+1.6),(x+.9,y,GRASS+up+1.75),(x+.9,y,GRASS+up+2.05),(x,y,GRASS+up+2.2),"d2483f")
            m.quad((x,y,GRASS+up+2.2),(x+.9,y,GRASS+up+2.05),(x+.9,y,GRASS+up+1.75),(x,y,GRASS+up+1.6),"d2483f")
    # Low mesh fence round the turf.
    fence = [(FRONT,-17.6),(-66.2,-17),(-99.8,-13.6),(-99.8,16.4),(-66.2,19.7),(FRONT,19.2)]
    for a,b in zip(fence,fence[1:]):
        m.quad((*a,DECK),(*b,DECK),(*b,DECK+2.4),(*a,DECK+2.4),MESH)
        m.beam((*a,DECK+2.4),(*b,DECK+2.4),.07,STEEL,3)
        if m.detail:
            n = round(((b[0]-a[0])**2+(b[1]-a[1])**2)**.5/5.6)
            for i in range(n):
                m.box(*mix(a,b,i/n),DECK,.12,.12,2.4,STEEL,top=False,bottom=False)
    # Pale guardrail at the water.
    edge = [(74,-22.1),(-102.4,-21.2),(-105.6,-19.5),(-106.2,-18),(-106.2,21.6),(-105,23.6),
            (-103.2,24.5),(-45.7,25.5),(42.3,24.9),(74,24.1)]
    for a,b in zip(edge,edge[1:]):
        m.beam((*a,DECK+1.1),(*b,DECK+1.1),.06 if m.detail else .1,RAIL,3)
        if m.detail:
            for z in (.35,.72):
                m.wire((*a,DECK+z),(*b,DECK+z),.025,RAIL)
            n = max(1,round(((b[0]-a[0])**2+(b[1]-a[1])**2)**.5/3.6))
            for i in range(n):
                m.box(*mix(a,b,i/n),DECK,.09,.09,1.1,RAIL,top=False,bottom=False)
    # Fender piles, and walk lamps on slim posts.
    for i in range(16 if m.detail else 0):
        m.column(-98+11.6*i,-22.15,-.8,.24,2.5,"6f6257",6)
    for i in range(7):
        x = -92+26*i
        for y in (-20.9,24):
            if m.detail:
                m.column(x,y,DECK,.07,3.7,STEEL,5,cap=False)
                m.box(x,y,DECK+3.7,.5,.5,.22,lit("ffe3b4"))
            m.light(x,y,DECK+3.6,9,"ffc98c",True)
    if m.detail:
        # Red life-ring lockers and white dock boxes along the walk.
        for i in range(9):
            m.box(-82+19*i,-21.4,DECK,.8,.45,1,"c8473d",bottom=False)
            if i < 8:
                m.box(-73+19*i,24.4,DECK,.8,.45,1,"c8473d",bottom=False)


def tees(m):
    """Four open tee levels under the old pier shed's stepped gable."""
    width = NORTH-SOUTH
    middle = (NORTH+SOUTH)/2
    pitch = width/STALLS
    back = m.wall((BACK,NORTH),(BACK,SOUTH))
    m.quad((BACK,NORTH,DECK),(BACK,SOUTH,DECK),(BACK,SOUTH,17.5),(BACK,NORTH,17.5),"c9cdc9")
    for level,(z,above) in enumerate(zip(FLOORS,FLOORS[1:])):
        z0,z1 = z,above
        if level:
            m.box((FRONT+BACK)/2,middle,z0-.35,BACK-FRONT,width,.35,BLUE,top="4a5350")
            # Ball net along the edge of the floor.
            m.quad((FRONT-1.5,NORTH,z0-.1),(FRONT-1.5,SOUTH,z0-.1),(FRONT,SOUTH,z0-.02),(FRONT,NORTH,z0-.02),"454d4c")
            m.quad((FRONT,NORTH,z0-.06),(FRONT,SOUTH,z0-.06),(FRONT-1.5,SOUTH,z0-.14),(FRONT-1.5,NORTH,z0-.14),"454d4c")
            m.beam((FRONT-1.5,NORTH,z0-.1),(FRONT-1.5,SOUTH,z0-.1),.07,STEEL,3)
        else:
            m.box((FRONT+BACK)/2,middle,DECK,BACK-FRONT,width,z0-DECK+.12,CONCRETE,top="4a5350",bottom=False)
            z0 += .12
        m.box(FRONT+.15,middle,z0+.01,.3,width,.05,YELLOW,bottom=False)
        for i in range(STALLS+1):
            y = SOUTH+pitch*i
            if 0 < i < STALLS and (m.detail or i%2):
                m.box(FRONT+2.3,y,z0,2.6,.1,2.3,DIVIDER,bottom=False)
            if i%2 == 0 or i == STALLS:
                m.box(FRONT+.35,min(max(y,SOUTH+.2),NORTH-.2),z0,.32,.32,z1-.3-z0,BLUE,top=False,bottom=False)
            if i < STALLS:
                s = pitch*(i+.5)
                m_y = NORTH-s
                lamp = (i*5+level*3)%7 < 4
                if m.detail:
                    m.box(FRONT+1.6,m_y,z0+.02,1.7,1.7,.05,MAT,bottom=False)
                    back.panel(s,z0+.5,1.5,1.7,room_window(PANE,BACK,m_y,z0),.05)
                if i%4 == 1:
                    m.light(FRONT+1.4,m_y,z0+1.8,4,"ffd9a0")
                if lamp:
                    m.box(FRONT+1.1,m_y,z1-.55,.25,.9,.14,lit("ffe6bd"))
    # Canopy over the top level, then the gable set back behind it.
    m.box((FRONT-.4+75.2)/2,middle,17.45,75.2-FRONT+.4,width+.3,.4,ROOF_EDGE,top=ROOF)
    x0 = 75.2
    # Roof planes, eave to ridge on each side, and the clerestory steps.
    planes = [(SOUTH,-4.9),(-4.9,0),(0,5.9),(5.9,NORTH)]
    def z_at(y, inner): return (23.75 if inner else 21.4)-.27*abs(y)
    for i,(p,q) in enumerate(planes):
        inner = i in (1,2)
        a,b = z_at(p,inner),z_at(q,inner)
        m.quad((x0,p,a),(END,p,a),(END,q,b),(x0,q,b),ROOF)
        low = 17.8
        # Gable faces above the canopy, and the closing face at the headhouse.
        if max(a,b) > low:
            m.quad((x0,q,min(low,b)),(x0,p,min(low,a)),(x0,p,a),(x0,q,b),PANEL)
        m.quad((END,p,0),(END,q,0),(END,q,b),(END,p,a),PANEL)
    for y in (-4.9,5.9):
        lo,hi = z_at(y,False),z_at(y,True)
        a,b = ((x0,y),(END,y)) if y < 0 else ((END,y),(x0,y))
        wall = m.wall(a,b)
        wall.panel(wall.length/2,lo,wall.length,hi-lo,PANEL,0)
        for i in range(6 if m.detail else 0):
            s = wall.length*(i+.5)/6
            wall.panel(s,lo+.55,2.2,1.3,room_window(PANE,*wall.pt(s,lo)),.05)
        m.beam((x0-.1,y,hi+.05),(END,y,hi+.05),.14,ROOF_EDGE,4 if m.detail else 3)
    gable = m.wall((x0,5.9),(x0,-4.9))
    for i in range(5):
        s = 1.4+2*i
        gable.panel(s,18.9,1.4,1.9,room_window(PANE,*gable.pt(s,18.9)),.05)
    m.rail([(x0-.05,5.9,22.2),(x0-.05,0,23.8),(x0-.05,-4.9,22.45)],.15,BLUE,4)
    # Side walls: blue steel bays with pale panels and ribbon windows.
    for a,b,eave in (((FRONT,SOUTH),(END,SOUTH),16.8),((END,NORTH),(FRONT,NORTH),16.1)):
        wall = m.wall(a,b)
        length = wall.length
        open_at = 0 if b[0] == END else length-(BACK-FRONT)
        solid = length-(BACK-FRONT)
        start = BACK-FRONT if b[0] == END else 0
        wall.panel(start+solid/2,0,solid,eave+.05,PANEL,0)
        bays = 4
        for i in range(bays+1):
            wall.box(start+solid*i/bays,0,.42,.3,eave,BLUE,.1)
        for z in FLOORS[1:4]+(eave-.35,):
            wall.box(start+solid/2,z-.3,solid,.24,.4,BLUE,.08)
        for level,z in enumerate(FLOORS[:4]):
            top = FLOORS[level+1] if level < 3 else eave-.4
            for i in range(bays):
                for j in range(2):
                    s = start+solid*(i+.27+.46*j)/bays
                    tint = room_window(PANE,*wall.pt(s,z))
                    wall.panel(s,z+1.05,1.75,min(1.75,top-z-1.7),tint,.05)
    for x,y,w,d,up in UNITS:
        z = 17.8 if x-w/2 < 75.2 else roofline(y)
        m.box(x,y,z-.4,w,d,up+.4,UNIT,bottom=False)
        if m.detail:
            m.column(x,y,z+up,min(w,d)*.32,.12,"6f777a",10)
    for x,y,w,d in CURBS:
        base = roofline(y)-.6
        m.box(x,y,base,w,d,(23.5 if y == 1.95 else 18.8)-base,ROOF_EDGE,bottom=False)
    # Floodlights along the canopy wash the turf.
    for i in range(6):
        y = SOUTH+width*(i+.5)/6
        m.box(FRONT-.1,y,17.85,.35,1.1,.55,lit("fff1d4") if i%2 else STEEL)
    for i in range(8):
        for y in (-7,8.5):
            m.light(63-21*i,y,GRASS+.5,13,"8a8562")


PLACE = dict(name="Pier 59", at=[-74.0105,40.745635], angle=-7.6, group="attraction", order=30,
             anchor=[-8,0,20], view=[-4,0,16,17.4,60,58], detail=95, area=OUTLINE,
             buildingCut=[[(FRONT-2.5,SOUTH-.7),(END,SOUTH-.7),(END,NORTH+.6),(FRONT-2.5,NORTH+.6)]],
             clear=[[(-107,-23),(END,-23),(END,26),(-107,26)]])


def build(m):
    deck(m)
    tees(m)
    range_nets(m)
