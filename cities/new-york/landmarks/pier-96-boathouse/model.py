"""Pier 96 Boathouse. A small zinc boathouse under a twisted roof, on its own
timber pier with a wide gangway down to a floating kayak dock.

Local x runs inland along West 56th Street, y toward Pier 97. The river is near
z=0. The map's shore is flatter than the real one, so the pier sits about a
metre low to meet the esplanade. The boathouse keeps its surveyed height above
the deck.
"""
from art import glass, lit, metal, pavement, room_window

G = .95                          # pier deck
FOOT, RIM = .7, .4               # gangway foot and the edge of the floating dock
W, E, S, N = -13.11, 13.11, -8.15, 8.13
SILL, HEAD, BAND = .32, 2.95, 3.55     # above the deck

ZINC = "8799a3"
RIB = "748690"
TRIM = "9fb0b8"
SHUTTER = "a3adb1"
ROOF = "8ea4b0"
SEAM = "7b919d"
SHEET = "d3dbdc"                 # translucent wall sheets
MULLION = "b4bfc3"
WOOD, GROOVE = "b3794a", "8f5d38"
PLY = "cfa56f"
FLOOR = "c0bfb9"
CURB = "a9a9a2"
WALK = pavement("c6c3bd")
DARK = "3c474d"
STEEL = metal("a9b2b4")
BOARDS = ("a0958a", "968b80")
JOIST = "6d6359"
TIMBER, CAP = "85795f", "b9b6a6"
BLACK = metal("33393c")
FLOAT = "d9cba4"
YELLOW = "dbb046"
STONE = "aaa79f"


def roof_z(x, y):
    """A saddle through the lidar roof points, in metres above the ground."""
    return G+5.764+.01243*x-.00684*y+.012592*x*y


def boards(m, a, b, c, d, step=1.1):
    """Planks between the edges a-b and d-c, given with their heights."""
    n = max(1, round(abs(b[0]-a[0])/step)) if m.detail else 1
    def at(p, q, t):
        return tuple(u+(v-u)*t for u, v in zip(p, q))
    for i in range(n):
        s, t = i/n, (i+1)/n
        m.quad(at(a,b,s), at(a,b,t), at(d,c,t), at(d,c,s), BOARDS[i % 2])


def railing(m, path, h=1.05):
    if not m.detail:
        m.rail([(x,y,z+h) for x,y,z in path], .05, STEEL, 3)
        return
    for k in (.38,.7,h):
        m.rail([(x,y,z+k) for x,y,z in path], .045 if k == h else .025, STEEL, 3)
    for a, b in zip(path, path[1:]):
        n = max(1, round(((a[0]-b[0])**2+(a[1]-b[1])**2)**.5/2.4))
        for i in range(n+1):
            x, y, z = (u+(v-u)*i/n for u, v in zip(a, b))
            m.box(x,y,z,.1,.1,h,STEEL,bottom=False)


def pier(m):
    ring = [(-17.45,-14.1),(14.6,-14.1),(14.3,8.42),(-17.1,8.55)]
    m.sides(ring,G-.42,ring,G,JOIST)
    m.cap(ring[::-1],G-.42,JOIST)
    boards(m,(-17.45,-14.1,G),(14.6,-14.1,G),(14.521,S,G),(-17.45,S,G))
    boards(m,(-17.45,S,G),(W,S,G),(W,N+.35,G),(-17.1,8.55,G))
    m.quad((W,N,G),(14.304,N,G),(14.3,8.42,G),(W,8.48,G),CURB)
    m.quad((E,S,G),(14.521,S,G),(14.304,N,G),(E,N,G),FLOOR)
    # Ease the threshold down to the lower esplanade of the map.
    m.quad((14.6,-14.1,G),(19.4,-14.1,.44),(19.4,8.42,.44),(14.3,8.42,G),WALK)
    m.tri((14.6,-14.1,.1),(19.4,-14.1,.1),(19.4,-14.1,.44),CURB)
    m.tri((14.6,-14.1,.1),(19.4,-14.1,.44),(14.6,-14.1,G),CURB)
    m.tri((19.4,8.42,.1),(14.3,8.42,.1),(14.3,8.42,G),CURB)
    m.tri((19.4,8.42,.1),(14.3,8.42,G),(19.4,8.42,.44),CURB)
    # Timber fender along the open side.
    n = 13
    for i in range(n):
        x = -17.2+i*31/(n-1)
        m.column(x,-14.5,-1.2,.2,G+1.65,TIMBER,6 if m.detail else 4,cap=CAP)
    for z in (-.05,.62):
        m.box(-1.7,-14.27,z,31.6,.16,.24,TIMBER)
    for i in range(7 if m.detail else 4):
        x = -15.8+i*(4.8 if m.detail else 9.6)
        for y in (-12.4,-1,7.9):
            m.column(x,y,-1.2,.24,G+.8,JOIST,5 if m.detail else 4,cap=False)
    railing(m,[(13.9,-13.85,G),(-17.2,-13.85,G),(-17.2,-6.2,G)])
    for x in (-16.4,-7.4,1.6,10.6):
        lamp(m,x,-13.45)
    lamp(m,-16.8,8.1)
    # Rough granite blocks close the ends of the esplanade railing.
    for y in (-14.9,9.5):
        m.box(15.6,y,0,1,.85,1.75,STONE,.08,bottom=False)


def lamp(m, x, y):
    top = G+4.75
    m.column(x,y,G,.075,4.75,STEEL,5 if m.detail else 3,cap=False)
    # A tilted white dish throws the light back down.
    a = [(x+.62*u,y+.62*v,top+.24*v) for u,v in
         ((1,0),(.7,.7),(0,1),(-.7,.7),(-1,0),(-.7,-.7),(0,-1),(.7,-.7))]
    c = (x,y,top+.05)
    for p,q in zip(a,a[1:]+a[:1]):
        m.tri(c,p,q,"eceeea")
        m.tri(c,q,p,lit("ffe3b8"))
    m.light(x,y,top-.25,6.5,"ffd9a0")


def dock(m):
    # Wide wedge of a gangway with a truss on each side.
    a,b = (-17.399,-5.72),(-17.129,7.17)
    c,d = (-33,-2.7),(-33,3.9)
    boards(m,(*c,FOOT),(*a,G),(*b,G),(*d,FOOT))
    m.quad((*c,FOOT-.2),(*d,FOOT-.2),(*b,G-.2),(*a,G-.2),JOIST)
    for p,q,s in ((c,a,-1),(d,b,1)):
        n = 9 if m.detail else 5
        def at(t,h,p=p,q=q):
            return (p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,FOOT+(G-FOOT)*t+h)
        m.beam(at(0,0),at(1,0),.13,STEEL,4)
        m.beam(at(.05,1.35),at(1,1.35),.12,STEEL,5 if m.detail else 4)
        for i in range(n):
            u,v,w = i/n,(i+.5)/n,(i+1)/n
            m.beam(at(u,0),at(max(.05,v),1.35),.065,STEEL,3)
            m.beam(at(v,1.35),at(w,0),.065,STEEL,3)
    # Floating dock. Sloping planks fall to a level rim on three sides.
    x0,x1,y0,y1 = -43.6,-27.2,-7.4,8.25
    hull = [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    m.prism(hull,-1.1,RIM,TIMBER,BOARDS[1])
    u0,v0,v1 = -42.4,-6.2,7.05
    e = RIM+.03
    k = FOOT-.03
    m.quad((u0,v1,e),(u0,v0,e),(-33,-2.7,k),(-33,3.9,k),BOARDS[0])
    m.quad((u0,v0,e),(x1,v0,e),(x1,-3.84,k),(-33,-2.7,k),BOARDS[1])
    m.quad((x1,v1,e),(u0,v1,e),(-33,3.9,k),(x1,5.08,k),BOARDS[1])
    m.quad((x1,v0,.3),(x1,v1,.3),(x1,5.08,k),(x1,-3.84,k),JOIST)
    if m.detail:
        for t in range(1,9):
            q = t/9
            m.beam((u0+9.4*q,v0+3.5*q,e+(k-e)*q),(u0+9.4*q,v1-3.15*q,e+(k-e)*q),.022,JOIST,3)
        for a,b in (((x0+.2,y0+.2),(x0+.2,y1-.2)),((x0+.2,y1-.2),(x1,y1-.2)),((x0+.2,y0+.2),(x1,y0+.2))):
            m.beam((*a,RIM+.05),(*b,RIM+.05),.07,YELLOW,4)
    for x,y in ((-29.6,-7.85),(-28.6,8.7)):
        m.column(x,y,-1.2,.36,4.3,BLACK,10 if m.detail else 6)
    # Low modular floats beside the dock, for launching.
    for x,y in ((-37.6,10.75),(-39.2,-9.9)):
        m.box(x,y,-1.1,7.4,4.6,1.42,FLOAT)
        if m.detail:
            for i in range(1,5):
                m.box(x-3.7+i*1.48,y,.32,.05,4.6,.015,"b7a77e",bottom=False)
            for i in (1,2):
                m.box(x,y-2.3+i*1.533,.32,7.4,.05,.015,"b7a77e",bottom=False)


def slats(m, w, s, width, grille=False):
    """A sliding wood door on its track, in front of the wall."""
    w.box(s,G+.12,width,.1,HEAD-.12,WOOD,.13)
    if m.detail:
        for i in range(1,9):
            w.panel(s,G+.12+i*.314,width,.035,GROOVE,.185)
        if grille:
            w.panel(s,G+1.15,width-.25,1.15,"6f5743",.2)
            for i in range(6):
                w.panel(s,G+1.22+i*.18,width-.25,.07,TRIM,.215)
    elif grille:
        w.panel(s,G+1.15,width-.25,1.15,"92765b",.2)


def shutter(m, w, s, width, tint=SHUTTER):
    w.panel(s,G+SILL-.2,width,HEAD-SILL+.2,tint,.05)
    if m.detail:
        for i in range(1,10):
            w.panel(s,G+.12+i*.283,width,.03,RIB,.06)


def door(m, w, s, width, louvre=True, tint="75838a"):
    w.panel(s,G+.06,width,2.2,tint,.05)
    if louvre:
        w.panel(s,G+2.32,width,.55,DARK,.05)
        if m.detail:
            for i in range(4):
                w.panel(s,G+2.37+i*.13,width,.06,TRIM,.06)


def pane(m, w, s, z, width, h):
    """A framed window with a deterministic occupied room behind it."""
    w.panel(s,G+z-.08,width+.16,h+.16,TRIM,.04)
    w.panel(s,G+z,width,h,room_window("40535d",*w.pt(s,G+z)),.06)


def wall_face(m, w, gaps=()):
    """Corrugated cladding, a concrete curb, the zinc band and tall sheets."""
    long = w.length
    spans, s = [], 0
    for a,b in gaps:
        spans.append((s,a)); s = b
    spans.append((s,long))
    for a,b in spans:
        w.panel((a+b)/2,G,b-a,SILL,CURB,.03)
        w.panel((a+b)/2,G+SILL,b-a,HEAD-SILL,ZINC,0)
        if m.detail:
            for i in range(1,9):
                w.panel((a+b)/2,G+SILL+i*.29,b-a,.05,RIB,.02)
    w.panel(long/2,G+HEAD,long,BAND-HEAD,TRIM,.02)
    # Sheets run from the band up to the warped edge of the roof.
    n = 26 if long > 20 else 16
    step = 1 if m.detail else 4
    for i in range(0,n,step):
        a,b = long*i/n,long*(i+step)/n
        p,q = w.xy(a),w.xy(b)
        za,zb = roof_z(*p)-.2,roof_z(*q)-.2
        m.quad((*p,G+BAND),(*q,G+BAND),(*q,zb),(*p,za),SHEET)
        if i and m.detail:
            p = w.xy(a-.035,.035); q = w.xy(a+.035,.035)
            m.quad((*p,G+BAND),(*q,G+BAND),(*q,za),(*p,za),MULLION)
    if m.detail:
        w.box(long/2,G+BAND-.05,long+.1,.12,.09,RIB,.03)


def boathouse(m):
    corner = [(W,S),(E,S),(E,N),(W,N)]
    south,east,north,west = m.walls(corner)
    # The hall is open from end to end. Rooms fill the south side.
    e0,e1 = 5.75,14.0
    w0,w1 = N-(e1+S),N-(e0+S)
    y0,y1 = S+e0,S+e1
    wall_face(m,south)
    wall_face(m,east,[(e0,e1)])
    wall_face(m,north)
    wall_face(m,west,[(w0,w1)])
    m.quad((W,y0,G+.02),(E,y0,G+.02),(E,y1,G+.02),(W,y1,G+.02),FLOOR)
    m.quad((E,y0,G),(W,y0,G),(W,y0,G+HEAD),(E,y0,G+HEAD),PLY)
    m.quad((W,y1,G),(E,y1,G),(E,y1,G+HEAD),(W,y1,G+HEAD),PLY)
    m.quad((W,y1,G+HEAD),(E,y1,G+HEAD),(E,y0,G+HEAD),(W,y0,G+HEAD),"8b9599")
    if m.detail:
        hall = m.wall((E,y0),(W,y0))
        for s in (4,8.4,12.8,17.2,21.6):
            hall.panel(s,G+.05,1,2.15,"5f5a52",.03)
        for x in (-8.7,-4.3,0,4.3,8.7):
            m.box(x,(y0+y1)/2,G+HEAD-.24,.2,y1-y0,.24,STEEL)
    for x in (-8,0,8):
        m.box(x,2,G+HEAD-.3,2,.18,.06,lit("ffe2b4"))

    # Low pools of light at the two thresholds stay clear of the roof.
    for x in (W-.9,E+.9):
        m.light(x,2,G+1.2,3.4,"ffd096")

    # Park front. The sign board above the opening stays blank.
    mid = (e0+e1)/2
    for w,a,b in ((east,e0,e1),(west,w0,w1)):
        c = (a+b)/2
        w.box(c,G+2.45,b-a,.24,.5,"8c9a9c",.08)
        for s in (a,b):
            w.box(s,G,.16,.3,2.6,STEEL,.02)
        if m.detail:
            for i in range(4):
                s = a+.3+(b-a-.6)*i/3
                m.beam(w.pt(s,G+BAND-.1,.05),w.pt(s,G+HEAD+.12,.75),.035,STEEL,3)
        w.box(c,G+HEAD+.05,b-a+.2,.8,.07,TRIM,.42)
    pane(m,east,.55,.95,.65,1.35)
    slats(m,east,2.85,3.4,True)
    east.box(1.0,G+HEAD-.02,7.9,.16,.2,TRIM,.16)
    if m.detail:
        east.box(5.05,G+1.4,.5,.08,.65,TRIM,.05)
    door(m,east,15.05,1.05,False,metal("b7b6aa"))
    # The door track runs on to a wood gate beside the building.
    m.box(E+.1,S-4.4,G+.1,.12,1.25,HEAD-.1,WOOD)
    m.box(E+.1,S-5.1,G,.16,.16,HEAD+.15,STEEL)

    # Deck side, from the river to the park.
    slats(m,south,1.9,3.6,True)
    door(m,south,4.85,1.7)
    slats(m,south,8,3.1)
    shutter(m,south,11.25,2.1,"bcc6c9")
    door(m,south,14.9,.9)
    door(m,south,17.55,2.1)
    slats(m,south,20.4,3.4)
    for s in (23.1,24.25):
        pane(m,south,s,.75,.95,1.6)
    # Water side facing Pier 97.
    shutter(m,north,5.6,9.6)
    slats(m,north,12.3,3.6)
    shutter(m,north,15.7,2.8)
    slats(m,north,18.55,2.6)
    shutter(m,north,21,2.2)
    slats(m,north,23.2,2)
    north.box(15.4,G+HEAD-.02,18.4,.16,.2,TRIM,.16)
    # River front.
    door(m,west,13.3,2)
    pane(m,west,15.3,1,.8,1.2)
    roof(m)


def roof(m):
    o,thick = .18,.36
    x0,x1,y0,y1 = W-o,E+o,S-o,N+o
    nx,ny = (12,8) if m.detail else (6,4)
    def at(i,j,h=0):
        x,y = x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny
        return (x,y,roof_z(x,y)+h)
    for i in range(nx):
        for j in range(ny):
            m.quad(at(i,j),at(i+1,j),at(i+1,j+1),at(i,j+1),ROOF)
    rim = ([(i,0) for i in range(nx)]+[(nx,j) for j in range(ny)]+
           [(i,ny) for i in range(nx,0,-1)]+[(0,j) for j in range(ny,0,-1)])
    for p,q in zip(rim,rim[1:]+rim[:1]):
        m.quad(at(*p,-thick),at(*q,-thick),at(*q,.02),at(*p,.02),TRIM)
    if m.detail:
        # Straight standing seams rule the twisted surface.
        for i in range(1,20):
            x = x0+(x1-x0)*i/20
            if i != 10:
                m.beam((x,y0,roof_z(x,y0)+.01),(x,y1,roof_z(x,y1)+.01),.03,SEAM,3)
    # A low vent strip crosses the middle of the roof.
    for a,b in ((y0+.3,0),(0,y1-.3)):
        m.beam((0,a,roof_z(0,a)+.03),(0,b,roof_z(0,b)+.03),.1,SEAM,4)
    # Flue and two fan housings at the high corners.
    z = roof_z(6.1,-5.4)
    m.column(6.1,-5.4,z-.1,.17,1.75,STEEL,8 if m.detail else 5)
    m.column(6.1,-5.4,z+1.65,.27,.17,STEEL,8 if m.detail else 5)
    for x,y in ((12.1,6.5),(-12,-7.1)):
        m.box(x,y,roof_z(x,y)-.12,1.15,.85,.42,"d5dbdc",bottom=False)
    if m.detail:
        for x,y in ((x0,y0),(x1,y0),(x1,y1),(x0,y1),(0,y0),(0,y1)):
            z = roof_z(x,y)
            m.wire((x,y,z),(x,y,z+.55),.015,"8c979c")


PLACE = dict(name="Pier 96 Boathouse", at=[-73.99549507,40.77119459], angle=-29.02,
             group="attraction", order=60, anchor=[0,0,G+7], detail=75,
             view=[-12,-2,2,19.25,58,52],
             area=[(-43.7,-7.5),(-27.2,-7.5),(-17.5,-14.6),(14.6,-14.6),(14.3,8.6),(-43.7,8.4)],
             replace=[[0,0,20,12]],
             clear=[[-14.7,-2.8,58.6,23.4]],
             pierCut=[[-14.6,-2.8,58.4,23.2]])


def build(m):
    pier(m)
    dock(m)
    boathouse(m)
