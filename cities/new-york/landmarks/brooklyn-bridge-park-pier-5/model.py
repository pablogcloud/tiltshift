"""Pier 5, Brooklyn Bridge Park. Three turf fields inside the concrete walls and
light blue steel of the old cargo shed, with a wide promenade around the water.

Local x runs along the pier toward Brooklyn, y toward the marina. The shade
sails of 2012 are gone from the 2018 and later city photographs, so only the
frame and the thirty light poles stand here. z=0 is the map's ground mid-pier.
"""
from math import atan2, cos, hypot, pi, sin, tau
from art import lit, metal

G = .2                    # deck, 1.98 m above datum in the city survey
WATER = -2.6              # skirts reach below the river surface
W, E, S, N = -82, 89.6, -48.3, 48.4    # inner field walls, one 30 ft apron from the edge
SEAM = 91.7
WALL, PIER, TOP = 1.65, 2.15, 6.3      # low wall, its piers and the steel header
MAST = 9.4

APRON = "bfb1a0"
CURB = "d2c8ba"
FASCIA = "958b80"
SHADOW = "4c4b49"
PILE = "7b7168"
CONCRETE = "b9b3a8"
COPING = "cbc5ba"
GRASS = "5a9a60"
WHITE = "f0f3ec"
ORANGE = "dda94f"
BLUE = "9cc6d6"
STEEL = "a3abad"
POST = metal("82796d")
ALUMINUM = "cfd4d4"
NET = "5b6668"
WOOD = "9a7453"

OUTLINE = [(-91.6,-52.9),(-87.1,-57.3),(SEAM,-57.3),(SEAM,57.5),(-86.6,57.8),(-89,57.6),(-90.7,-13.3)]

PLACE = dict(name="Brooklyn Bridge Park Pier 5", at=[-74.00174,40.694895], angle=-24.45,
             group="park", order=24, anchor=[0,0,3], view=[2,-4,1,17.85,57,28], detail=112,
             area=OUTLINE,
             # The map's lawn rises through the middle of the real, level deck. Clear it
             # just inside the edge and take the flat survey deck off as well.
             cut=[[(-90.9,-52.6),(-86.9,-56.7),(SEAM,-56.7),(SEAM,56.9),(-88.4,56.9)]],
             pierCut=[[(-92.1,-53.1),(-87.3,-57.8),(SEAM,-57.8),(SEAM,57.85),(-89.4,58.1)]])


def strip(m, a, b, width, z, tint):
    """Flat painted line, squared past both ends so corners close."""
    dx, dy = b[0]-a[0], b[1]-a[1]
    d = hypot(dx,dy)
    u, v = dx/d*width/2, dy/d*width/2
    m.quad((a[0]-u+v,a[1]-v-u,z),(b[0]+u+v,b[1]+v-u,z),(b[0]+u-v,b[1]+v+u,z),(a[0]-u-v,a[1]-v+u,z),tint)


def arc(m, x, y, r, start, turn, n, width, z, tint):
    ring = [(cos(start+turn*i/n),sin(start+turn*i/n)) for i in range(n+1)]
    p, q = r-width/2, r+width/2
    for (a,b),(c,d) in zip(ring,ring[1:]):
        m.quad((x+p*a,y+p*b,z),(x+q*a,y+q*b,z),(x+q*c,y+q*d,z),(x+p*c,y+p*d,z),tint)


def pitch(m, x, y, width, length, turn, box, goal, r, z, tint):
    """Soccer markings. The long axis follows local y before the quarter turn."""
    w = .17 if m.detail else .34
    def at(u,v):
        return (x-v,y+u) if turn else (x+u,y+v)
    def line(*path):
        for a,b in zip(path,path[1:]):
            strip(m,at(*a),at(*b),w,z,tint)
    a, b = width/2, length/2
    line((-a,-b),(a,-b),(a,b),(-a,b),(-a,-b))
    line((-a,0),(a,0))
    arc(m,x,y,r,0,tau,28 if m.detail else 10,w,z,tint)
    for s in (-1,1):
        line((-box[0]/2,s*b),(-box[0]/2,s*(b-box[1])),(box[0]/2,s*(b-box[1])),(box[0]/2,s*b))
        if m.detail:
            line((-goal[0]/2,s*b),(-goal[0]/2,s*(b-goal[1])),(goal[0]/2,s*(b-goal[1])),(goal[0]/2,s*b))
            cx, cy = at(0,s*(b-box[1]))
            face = (pi if s>0 else 0)+(pi/2 if turn else 0)
            arc(m,cx,cy,r*.72,face+.0,pi,10,w,z,tint)


def deck(m):
    # Promenade in pieces around the field. The east ends ease to the map's shore deck.
    ramp = 74
    m.cap([OUTLINE[0],OUTLINE[1],(W,-57.3),(W,57.75),(-86.6,57.8),(-89,57.6),(-90.7,-13.3)],G,APRON)
    m.quad((W,-57.3,G),(ramp,-57.3,G),(ramp,S,G),(W,S,G),APRON)
    m.quad((W,N,G),(ramp,N,G),(ramp,57.55,G),(W,57.75,G),APRON)
    m.quad((ramp,-57.3,G),(SEAM,-57.3,-.2),(SEAM,S,.05),(ramp,S,G),APRON)
    m.quad((ramp,N,G),(SEAM,N,-.47),(SEAM,57.5,-.68),(ramp,57.55,G),APRON)
    m.quad((E,S,.068),(SEAM,S,.05),(SEAM,-40,.3),(E,-40,G),APRON)
    m.quad((E,-40,G),(SEAM,-40,.3),(SEAM,13.6,.35),(E,13.6,G),APRON)
    m.quad((E,13.6,G),(SEAM,13.6,G),(SEAM,45.4,G),(E,45.4,G),CURB)
    m.quad((E,45.4,G),(SEAM,45.4,-.4),(SEAM,N,-.47),(E,N,-.39),APRON)
    m.quad((W,S,G+.05),(E,S,G+.05),(E,N,G+.05),(W,N,G+.05),GRASS)
    # Thick deck edge over a recessed, shaded underside.
    west = [(-86.6,57.8),(-89,57.6),(-90.7,-13.3),(-91.6,-52.9),(-87.1,-57.3)]
    path = [(SEAM,57.5,-.68),(ramp,57.55,G)]+[(*p,G) for p in west]+[(ramp,-57.3,G),(SEAM,-57.3,-.2)]
    for a,b in zip(path,path[1:]):
        m.quad((a[0],a[1],G-1.05),(b[0],b[1],G-1.05),b,a,FASCIA)
        if m.detail:
            dx, dy = b[0]-a[0], b[1]-a[1]
            d = hypot(dx,dy)
            u, v = -dy/d*.34, dx/d*.34
            m.quad((a[0],a[1],a[2]+.025),(b[0],b[1],b[2]+.025),(b[0]+u,b[1]+v,b[2]+.025),(a[0]+u,a[1]+v,a[2]+.025),CURB)
    inner = [(SEAM,56.6),(-86.2,56.9),(-88.2,56.6),(-89.8,-13.3),(-90.7,-52.6),(-86.8,-56.4),(SEAM,-56.4)]
    for a,b in zip(inner,inner[1:]):
        m.quad((*a,WATER),(*b,WATER),(*b,G-1),(*a,G-1),SHADOW)
    m.quad((SEAM,45.4,WATER),(SEAM,45.4,G),(SEAM,13.6,G),(SEAM,13.6,WATER),FASCIA)
    # Pile heads show at the waterline under the edge.
    for i in range(29 if m.detail else 9):
        x = -84+(6.1 if m.detail else 21.35)*i
        for y in (-56.85,57.1):
            m.column(x,y,WATER,.3,G-1-WATER,PILE,6 if m.detail else 3,cap=False)
    for i in range(17 if m.detail else 6):
        y = -48+(6.1 if m.detail else 18.4)*i
        m.column(-90.75+(y+13)*(.024 if y<-13 else .0215),y,WATER,.3,G-1-WATER,PILE,6 if m.detail else 3,cap=False)


def fields(m):
    z = G+.085
    for x in (-52.2,3.8,59.8):
        pitch(m,x,0,49.4,82.3,False,(32,13.5),(15,5),7.3,z,WHITE)
    # Full-size markings laid across the two outer fields.
    pitch(m,-24.2,0,68,104,True,(36,16),(18,5.5),9.15,z+.03,ORANGE)
    for x in (-52.2,3.8,59.8):
        for s in (-1,1):
            goal(m,x,s*42.2,s)
    # Aluminum bleachers sit along the end walls and beside the courtyard.
    for x,y,turn in ((-72,45.4,0),(-24,45.4,0),(30,45.4,0),(-69,-45.4,pi),(-29,-45.4,pi),(8,-45.4,pi),
                     (36,-45.4,pi),(82,-45.4,pi),(86.8,18,-pi/2),(86.8,27,-pi/2),(86.8,36,-pi/2),(86.8,-31,-pi/2),
                     (-79.3,41,pi/2)):
        bleacher(m,x,y,turn)


def goal(m, x, y, s):
    h, a, z = 2.25, 3.4, G+.05
    r = .065 if m.detail else .1
    for u in (-a,a):
        m.beam((x+u,y,z),(x+u,y,z+h),r,WHITE,4 if m.detail else 3)
        if m.detail:
            m.beam((x+u,y,z+h),(x+u,y+s*.9,z+h),.04,WHITE,3)
            m.beam((x+u,y+s*.9,z+h),(x+u,y+s*2,z+.05),.04,WHITE,3)
            m.beam((x+u,y,z+.05),(x+u,y+s*2,z+.05),.04,WHITE,3)
    m.beam((x-a,y,z+h),(x+a,y,z+h),r,WHITE,4 if m.detail else 3)
    if m.detail:
        m.beam((x-a,y+s*2,z+.05),(x+a,y+s*2,z+.05),.04,WHITE,3)
        for i in range(1,8):
            u = -a+2*a*i/8
            m.wire((x+u,y+s*.9,z+h),(x+u,y+s*2,z+.05),.012,WHITE)
        for t in (.25,.5,.75):
            m.wire((x-a,y+s*(.9+1.1*t),z+h*(1-t)),(x+a,y+s*(.9+1.1*t),z+h*(1-t)),.012,WHITE)


def bleacher(m, x, y, turn):
    """Three aluminum rows, low side toward the field."""
    c, s = cos(turn), sin(turn)
    def at(u,v):
        return x+u*c-v*s, y+u*s+v*c
    if not m.detail:
        m.box(*at(0,0),G+.3,4.6,1.7,.5,ALUMINUM,turn,bottom=False)
        return
    for i in range(3):
        m.box(*at(0,-.8+.75*i),G+.38+.3*i,4.6,.32,.07,ALUMINUM,turn,bottom=False)
        if i:
            m.box(*at(0,-1.15+.75*i),G+.1+.3*i,4.6,.28,.05,ALUMINUM,turn,bottom=False)
    for u in (-1.8,0,1.8):
        m.beam((*at(u,-.9),G+.35),(*at(u,.8),G+.95),.035,STEEL,3)
        m.beam((*at(u,.75),G+.05),(*at(u,.75),G+.95),.035,STEEL,3)


def shed(m):
    """What remains of the cargo shed: low walls, piers, posts and headers."""
    sides = [((W,S),(E,S),26,{6,13,19}),((E,N),(W,N),26,{6,13,19}),
             ((W,N),(W,S),14,{2,5,8,11}),((E,S),(E,N),14,{5,7})]
    for k,(a,b,n,gates) in enumerate(sides):
        wall = m.wall(a,b)
        bay = wall.length/n
        start = 0
        for g in sorted(gates)+[n]:
            m.box(*wall.xy((start+g)*bay/2),G-.75,(g-start)*bay,.32,WALL+.75,CONCRETE,wall.angle,COPING,False)
            start = g+1
        for i in range(n if k<2 else n+1):
            if k>1 and i in (0,n):
                continue
            s = i*bay
            m.box(*wall.xy(s),G-.75,.72,.62,PIER+.75,CONCRETE,wall.angle,COPING,False)
            m.box(*wall.xy(s),G+PIER,.26,.3,TOP-PIER,BLUE,wall.angle,bottom=False)
        if k<2:
            # Continuous blue header, with slim fixtures washing the promenade.
            m.box(*wall.xy(wall.length/2),G+TOP,wall.length+.3,.34,.34,BLUE,wall.angle)
            for i in range(0,n,2):
                m.box(*wall.xy((i+.5)*bay,.24),G+TOP+.06,2.2 if m.detail else 2.6,.12,.14,lit("ffe6bd"),wall.angle,bottom=True)
        else:
            for g in gates:
                m.box(*wall.xy((g+.5)*bay),G+TOP-.02,bay,.26,.28,BLUE,wall.angle)
        if m.detail:
            for z in (2.7,3.6,4.5,5.4,6.2):
                m.wire(wall.pt(0,G+z),wall.pt(wall.length,G+z),.014,NET)
            for i in range(2*n):
                s = (i+.5)*bay/2
                m.wire(wall.pt(s,G+(WALL if i//2 not in gates else 2.7)),wall.pt(s,G+TOP),.011,NET)
            for g in gates:
                m.beam(wall.pt(g*bay+.4,G+1.05),wall.pt((g+1)*bay-.4,G+1.05),.04,STEEL,4)
                m.beam(wall.pt(g*bay+.4,G+.3),wall.pt((g+1)*bay-.4,G+.3),.03,STEEL,3)
            for i in range(1,n,2):
                if k<2 and i not in gates:
                    m.box(*wall.xy((i+.5)*bay,-.62),G+.05,3.2,.6,.46,COPING,wall.angle,bottom=False)


def mast(m, x, y, turn):
    """Pole on a concrete drum. The arm leans over the field with two floodlights."""
    c, s = cos(turn), sin(turn)
    z = G+.05
    if m.detail:
        m.column(x,y,z,.42,1.05,CONCRETE,8,cap=COPING)
    foot = 1.05 if m.detail else 0
    m.column(x,y,z+foot,.11 if m.detail else .14,MAST-1.3-foot,STEEL,6 if m.detail else 3,.08 if m.detail else .11,cap=False)
    tip = (x+1.9*c,y+1.9*s,z+MAST-.25)
    m.beam((x,y,z+MAST-1.7),tip,.06 if m.detail else .09,STEEL,4 if m.detail else 3)
    # Lamps face down. Their dark housings stay quiet from across the water.
    for k in ((-.42,.42) if m.detail else (0,)):
        px, py = tip[0]-k*s, tip[1]+k*c
        w = .5 if m.detail else 1.25
        m.box(px,py,tip[2]-.02,.52,w,.24,STEEL,turn,bottom=False)
        m.box(px,py,tip[2]-.12,.44,w-.08,.1,lit("fff3d6"),turn,top=False)
    if m.detail:
        m.beam((x,y,z+5.3),(x+.7*c,y+.7*s,z+5.45),.04,STEEL,3)
        m.box(x+.8*c,y+.8*s,z+5.35,.34,.28,.12,lit("fff3d6"),turn,top=STEEL)


def railing(m, path):
    """Broad steel posts with a pipe rail and taut mesh."""
    for a,b in zip(path,path[1:]):
        length = hypot(b[0]-a[0],b[1]-a[1])
        turn = atan2(b[1]-a[1],b[0]-a[0])
        n = max(1,round(length/(2.75 if m.detail else 22)))
        top = [(p[0],p[1],p[2]+1.05) for p in (a,b)]
        m.beam(*top,.045 if m.detail else .075,STEEL,4 if m.detail else 3)
        for i in range(n):
            x,y,z = (p+(q-p)*i/n for p,q in zip(a,b))
            m.box(x,y,z,.13 if m.detail else .2,.2,1.14,POST,turn,bottom=False)
        if m.detail:
            for h in (.16,.38,.6,.82):
                m.wire((a[0],a[1],a[2]+h),(b[0],b[1],b[2]+h),.013,NET)


def promenade(m):
    railing(m,[(SEAM,57.05,-.68),(74,57.1,G),(-86.4,57.3,G),(-88.6,57.1,G),(-90.25,-13.3,G),(-91.1,-52.7,G),
               (-86.9,-56.85,G),(74,-56.85,G),(SEAM,-56.85,-.2)])
    # Two long timber benches look west to Lower Manhattan.
    for y in (-22,25):
        m.box(-87.6,y,G+.36,.6,15,.12,WOOD,bottom=False)
        for i in range(6 if m.detail else 0):
            m.box(-87.6,y-6.5+2.6*i,G,.4,.3,.36,CONCRETE,bottom=False)
    if m.detail:
        # Fish cleaning tables by the wall and three view finders at the rail.
        for x in (-66,-62.5,-59,-55.5):
            m.box(x,49.5,G+.82,2.6,.72,.12,ALUMINUM)
            m.box(x,49.2,G+.94,2.6,.07,.2,ALUMINUM,bottom=False)
            for u in (-1.2,1.2):
                m.box(x+u,49.5,G,.07,.6,.82,STEEL,bottom=False)
        for x,y in ((-89.3,8),(-89.1,14),(-85,-55.6)):
            m.column(x,y,G,.09,1.15,STEEL,6)
            m.box(x,y,G+1.15,.55,.34,.34,STEEL,.2)


def build(m):
    deck(m)
    fields(m)
    shed(m)
    for i in range(14):
        x = W+1.6+(E-W-3.2)*i/13
        mast(m,x,N-1.7,-pi/2)
        mast(m,x,S+1.7,pi/2)
    for y in (-18,8):
        mast(m,E-1.7,y,pi)
    # The crossed floodlight beams wash the turf in broad, even pools.
    for i in range(7):
        for y in (-29,0,29):
            m.light(-69+24.3*i,y,G+8,29,"ffefcf")
    promenade(m)
