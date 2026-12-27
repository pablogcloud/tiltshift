"""Pier 15, the two-level park on the East River Esplanade.

Local x runs out along the pier from the esplanade toward Brooklyn and y toward
the tall ships at Pier 16. The deck and the upper level follow the city survey.
Everything between those outlines is an original, simplified interpretation.
"""
from math import hypot, sin, pi
from art import clear_glass, glass, leaf, metal, pavers, room_window, washed
from details import shrub

G = .8                  # lower deck, above the map's flat shore
U = G+4.7               # boardwalk on the upper level
RAIL = 1.09             # brings the handrail to the surveyed 19 ft
L = U-1.4               # landing at the foot of the sloping boardwalk
E = U-.55               # lower lip of the fascia
K = U-1.3               # lowest part of the red ceiling

DECK = [(0,-12.31),(20,-12.08),(61.51,-13.08),(156.12,-13.25),(156.27,-12.56),(156.02,12.16),(155.27,12.31),(-.17,12.31)]
UPPER = [(13.85,-9.6),(36.29,-9.69),(36.28,-11.8),(64.43,-11.9),(64.46,-.58),(96.38,-.71),
         (96.36,-11.92),(128.08,-12.05),(128.12,8.42),(63.43,8.66),(13.87,6.74)]
# The surveyed block's reference point can fall in the garden, so include the notch.
OLD = UPPER[:4]+UPPER[7:]
PLACE = dict(name="Pier 15", at=[-74.00394484,40.70523018], angle=-49.7333, group="park",
             order=28, anchor=[74,0,7], view=[76,-2,2,18.3,60,8], detail=95,
             area=DECK, replace=[OLD], clear=[[(1,-14.2),(157.5,-14.2),(157.5,13.3),(1,13.3)]])

HEX = pavers("c3c0ba")
CONCRETE = "bab7b0"
FASCIA = "aeb2b1"
BOARDS = ("927f70","8d796b")
CEDAR = "a8734f"
RED = (washed("b5202c"),washed("a01a26"))
STEEL = metal("4d5357")
GALV = metal("a4aaaa")
MESH = clear_glass("aeb6b7")
CAP = "9a6a48"
CURB = "74777a"
LAWN = "7d9c52"
SOIL = "6f5a47"
FENDER = "8e8762"
PANE = "3d5058"


def mix(a, b, t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def walk(x):
    """The north boardwalk climbs from the landing to the upper level."""
    return L+(U-L)*max(0,min(1,(x-66)/40))


def seat(x):
    """Edge of the flat boardwalk, where the row of drum seats stands."""
    return 2.2+2.4*(x-64.44)/41.56


def north(x):
    return 6.74+1.92*(x-13.87)/49.56 if x<63.43 else 8.66-.24*(x-63.43)/64.7


def railing(m, path, mesh=True, step=3.2):
    """Timber cap, galvanized posts and a fine metal mesh."""
    for a,b in zip(path,path[1:]):
        def up(p,h): return (*p[:2],p[2]+h)
        if mesh:
            m.quad(up(a,.12),up(b,.12),up(b,RAIL-.1),up(a,RAIL-.1),MESH)
        m.beam(up(a,RAIL-.05),up(b,RAIL-.05),.05 if m.detail else .07,CAP,4 if m.detail else 3)
        if m.detail:
            n = max(1,round(hypot(b[0]-a[0],b[1]-a[1])/step))
            if not mesh:
                for h in (.35,.68):
                    m.wire(up(a,h),up(b,h),.018,GALV)
            for i in range(n):
                x,y,z = mix(a,b,i/n)
                m.box(x,y,z,.09,.09,RAIL-.08,GALV,top=False,bottom=False)


def flight(m, x0, z0, x1, z1, ya, yb, n, paint=CONCRETE):
    """Straight stair or ramp along x, with a solid stringer on each side."""
    lo,hi = (x0,z0),(x1,z1)
    for y,flip in ((ya,x1<x0),(yb,x1>x0)):
        f = [(x0,y,z0-.45),(x1,y,z1-.45),(x1,y,z1+.03),(x0,y,z0+.03)]
        m.quad(*(f[::-1] if flip else f),paint)
    f = [(x0,ya,z0-.45),(x0,yb,z0-.45),(x1,yb,z1-.45),(x1,ya,z1-.45)]
    m.quad(*(f if x1>x0 else f[::-1]),paint)
    def tread(a,b,za,zb):
        f = [(a,ya,za),(b,ya,zb),(b,yb,zb),(a,yb,za)]
        m.quad(*(f if x1>x0 else f[::-1]),HEX if n==1 else paint)
    if n==1 or not m.detail:
        tread(x0,x1,z0,z1)
        return
    for i in range(n):
        a,b = x0+(x1-x0)*i/n, x0+(x1-x0)*(i+1)/n
        z,t = z0+(z1-z0)*i/n, z0+(z1-z0)*(i+1)/n
        tread(a,b,t,t)
        f = [(a,yb,z),(a,ya,z),(a,ya,t),(a,yb,t)]
        m.quad(*(f if x1>x0 else f[::-1]),FASCIA)


def lower(m):
    # The end nearest the city eases down to meet the esplanade.
    out = [(9,-12.21)]+DECK[1:-1]+[(9,12.31)]
    m.prism(out,-.9,G,CONCRETE,HEX)
    m.quad((-1.6,-12.31,.09),(9,-12.21,G),(9,12.31,G),(-1.6,12.31,.09),HEX)
    m.quad((-1.6,-12.31,-.9),(9,-12.21,-.9),(9,-12.21,G),(-1.6,-12.31,.09),CONCRETE)
    m.quad((9,12.31,-.9),(-1.6,12.31,-.9),(-1.6,12.31,.09),(9,12.31,G),CONCRETE)
    south = [(0,-12.1,.2),(9,-12,G),(20,-11.95,G),(61.5,-12.9,G),(155.9,-13.05,G)]
    railing(m,south+[(155.9,12.1,G)],False)
    railing(m,[(155.9,12.1,G),(9,12.1,G),(0,12.1,.2)],False)
    # Timber fenders stand just clear of the deck on the river sides.
    def face(x): return -12.35-1*max(0,min(1,(x-20)/41))
    for z in (.02,.42):
        m.beam((20,face(20)-.3,z),(61.5,-13.65,z),.13,FENDER,4)
        m.beam((61.5,-13.65,z),(156.6,-13.75,z),.13,FENDER,4)
        m.beam((156.8,-13,z),(156.8,12.4,z),.13,FENDER,4)
        m.beam((84,12.7,z),(155.6,12.7,z),.13,FENDER,4)
    k = 1 if m.detail else 3
    for i in range(0,34,k):
        x = 20+4.1*i
        m.column(x,face(x)-.52,-.9,.17,2,FENDER,6 if m.detail else 4)
    for i in range(0,18,k):
        m.column(85+4.1*i,12.95,-.9,.17,2,FENDER,6 if m.detail else 4)
    for i in range(0,7,k):
        m.column(157.05,-12+4*i,-.9,.17,2,FENDER,6 if m.detail else 4)
    # Mooring clusters at the outer corners.
    for x,y in ((157.4,-14.1),(157.4,13.2)):
        m.column(x,y,-.9,.5,3.1,FENDER,8 if m.detail else 5,.42,cap=STEEL)
    # Long timber seats face the water at the outer end and near the entry.
    for x,y,w,d in ((149.6,0,1.5,17),(145.8,-5.5,1,5),(145.8,5.5,1,5),
                    (4.5,-7.5,.9,4.6),(6.7,-7.5,.9,4.6),(8.9,-7.5,.9,4.6)):
        z = G if x>9 else .09+(G-.09)*(x+1.6)/10.6
        if m.detail:
            m.box(x,y,z-.1,w*.6,d-.5,.38,CURB,top=False,bottom=False)
        m.box(x,y,z+.28,w,d,.17,CEDAR)
    for i in range(6):
        m.box(103+8*i,10.7,G,2.1,.6,.45,CEDAR,bottom=False)


def garden(m):
    x0,x1,y0,y1 = 66.5,94.5,-9.5,-1.7
    m.prism([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],G,G+.5,CURB,SOIL)
    m.prism([(x0+.6,y0+.6),(x1-.6,y0+.6),(x1-.6,y1-.6),(x0+.6,y1-.6)],G+.45,G+.56,SOIL,"858a52")
    for i,(x,y) in enumerate(((69.5,-4),(74.2,-6.6),(78.6,-3.8),(83,-6.8),(87.4,-4.2),(91.4,-6.7))):
        m.tree(x,y,G+.5,4.1+.35*(i*2%3),"serviceberry")
    if m.detail:
        for i in range(24):
            x,y = 68+1.08*i, -8.3 if i%2 else -3
            shrub(m,x,y+.5*(i%3),G+.5,.42+.09*(i*5%4),leaf(("748d49","a49b52","5f8147","94714b")[i*3%4]),6)
        for x in (71,80,89):
            for y in (y0+.25,y1-.25):
                m.box(x,y,G+.5,2.2,.5,.1,CEDAR,bottom=False)


def pavilion(m, x0, x1, y0, y1):
    """Glass room under the ceiling. The same bays are lit at both scales."""
    ring = [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    top = K+.12
    m.prism(ring,G,top,glass(PANE),cap=False)
    for wall in m.walls(ring):
        n = max(2,round(wall.length/2.5))
        for i in range(n):
            s = wall.length*(i+.5)/n
            paint = room_window(PANE,*wall.pt(s,G+.3))
            if paint!=glass(PANE):
                wall.panel(s,G+.3,wall.length/n-.12,top-G-.55,paint,.04)
            if m.detail:
                wall.box(wall.length*i/n,G,.1,.14,top-G,STEEL,.05,top=False)
        if m.detail:
            wall.box(wall.length/2,G+2.35,wall.length,.1,.1,STEEL,.05)
            wall.box(wall.length/2,G,wall.length,.2,.25,CURB,.05)


def ceiling(m):
    """Red slats bow down from the thin rim toward the middle, like a hull."""
    low = L-.5
    west = [(13.87,[(-9.6,E),(-6,E),(1,E),(4,E),(6.74,E)]),
            (22,[(-9.6,E),(-6,K),(1,K),(4,U-1.05),(north(22),E)]),
            (36.28,[(-9.69,E),(-6,K),(1,K),(4,U-1.05),(north(36.28),E)])]
    middle = [(36.29,[(-11.8,E),(-6,K),(1,K),(4,U-1.05),(north(36.28),E)]),
              (58,[(-11.88,E),(-6,K),(1,K),(4,U-1.3),(north(58),E)]),
              (64.44,[(-11.9,E),(-6,E),(-.58,E),(4,low),(8.65,low)])]
    bridge = [(64.45,[(-.58,E),(1.4,U-1.1),(4,low),(8.65,low)]),
              (96.37,[(-.71,E),(1.4,U-1.1),(4,U-1.1),(north(96.37),walk(96.37)-.5)])]
    east = [(96.38,[(-11.92,E),(-6,E),(-.71,E),(4,U-1.1),(north(96.37),walk(96.37)-.5)]),
            (102,[(-11.94,E),(-7,K),(-1,K),(4,U-1.1),(north(102),walk(102)-.5)]),
            (118,[(-12,E),(-7,K),(-1,K),(4,U-1),(8.44,E)]),
            (128.1,[(-12.05,E),(-7,E),(-1,E),(4,E),(8.42,E)])]
    for run in (west,middle,bridge,east):
        for (xa,a),(xb,b) in zip(run,run[1:]):
            n = max(1,round((xb-xa)/1.6)) if m.detail else 1
            for i in range(n):
                s,t = i/n,(i+1)/n
                xs,xt = xa+(xb-xa)*s, xa+(xb-xa)*t
                p,q = [mix(u,v,s) for u,v in zip(a,b)],[mix(u,v,t) for u,v in zip(a,b)]
                for j in range(len(p)-1):
                    m.quad((xs,*p[j+1]),(xt,*q[j+1]),(xt,*q[j]),(xs,*p[j]),RED[i%2])


def planks(m, x0, x1, south, top, z):
    n = max(1,round((x1-x0)/2.2)) if m.detail else 1
    for i in range(n):
        a,b = x0+(x1-x0)*i/n, x0+(x1-x0)*(i+1)/n
        m.quad((a,south(a),z(a)),(b,south(b),z(b)),(b,top(b),z(b)),(a,top(a),z(a)),BOARDS[i%2])


def upper(m):
    flat = lambda x: U
    for x0,x1,s,t in ((13.87,36.29,-9.65,north),(36.29,63.43,-11.85,north),(63.43,64.44,-11.9,north),
                      (64.44,96.37,-.65,seat),(96.37,106,-11.95,seat),(106,128.1,-12,north)):
        planks(m,x0,x1,lambda x,s=s:s,t,flat)
    planks(m,66,106,seat,north,walk)
    m.quad((64.44,2.2,L),(66,2.25,L),(66,8.65,L),(64.44,8.65,L),BOARDS[0])
    # Rim. The north edge follows the slope between landing and upper level.
    for a,b in zip(UPPER[:8],UPPER[1:9]):
        m.quad((*a,E),(*b,E),(*b,U),(*a,U),FASCIA)
    m.quad((13.87,6.74,E),(13.85,-9.6,E),(13.85,-9.6,U),(13.87,6.74,U),FASCIA)
    m.quad((58,north(58),E),(13.87,6.74,E),(13.87,6.74,U),(58,north(58),U),FASCIA)
    m.quad((64.44,8.65,L-.5),(58,north(58),E),(58,north(58),U),(64.44,8.65,U),FASCIA)
    m.quad((106,8.5,E),(64.44,8.65,L-.5),(64.44,8.65,L),(106,8.5,U),FASCIA)
    m.quad((128.12,8.42,E),(106,8.5,E),(106,8.5,U),(128.12,8.42,U),FASCIA)
    # Steel steps from the landing up to the city end of the boardwalk.
    m.quad((64.45,2.2,L),(64.45,8.65,L),(64.45,8.65,U),(64.45,2.2,U),GALV)
    for i in range(1,4):
        m.box(64.44+.27*(4-i),5.42,L,.54*(4-i),6.4,.35*i,GALV,bottom=False)
    # Tapering timber tiers face the ships.
    m.quad((106,seat(106),U),(66,seat(66),L),(66,seat(66),U),(106,seat(106),U),CEDAR)
    m.quad((66,seat(66),L),(64.44,2.2,L),(64.44,2.2,U),(66,seat(66),U),CEDAR)
    for i in range(1,4):
        x = 106-10*i
        ring = [(66.1,seat(66.1)-.02),(x,seat(x)-.02),(66.1,seat(66.1)+.85*i)]
        m.prism(ring,L-.05,U-.35*i,CEDAR)
    for i in range(20):
        x = 66.8+2*i
        m.column(x,seat(x)-.75,U,.45,.45,"45494d",8 if m.detail else 4)
    # Three gently arched lawns in raised curbs.
    for x0,x1,y0,y1 in ((19,43,-6.6,1.2),(47.5,59.5,-6.6,1.2),(100.5,120,-7.4,-.4)):
        m.prism([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],U-.02,U+.34,CURB,CURB)
        n = 6 if m.detail else 2
        for i in range(n):
            a,b = x0+.35+(x1-x0-.7)*i/n, x0+.35+(x1-x0-.7)*(i+1)/n
            za,zb = (U+.4+.38*sin(pi*k/n) for k in (i,i+1))
            f = (y0+.35,y1-.35)
            m.quad((a,f[0],za),(b,f[0],zb),(b,f[1],zb),(a,f[1],za),LAWN)
            m.quad((a,f[0],U+.33),(b,f[0],U+.33),(b,f[0],zb),(a,f[0],za),LAWN)
            m.quad((b,f[1],U+.33),(a,f[1],U+.33),(a,f[1],za),(b,f[1],zb),LAWN)
    # Shrubs fill the city end of the first lawn.
    for i in range(12 if m.detail else 6):
        q = i if m.detail else 2*i
        shrub(m,20.5+1.35*(q//2)+.4*(q%2),(-4.6 if q%2 else -1.2)+.7*(q%3),U+.45,.72+.1*(q*5%4),
              leaf(("6f8147","8f7f4c","5e7a45")[q%3]),6 if m.detail else 4)
    inset = [(36.1,-9.45,U),(36.1,-11.6,U)]
    railing(m,[(34.8,-9.45,U),(14.05,-9.4,U),(14.05,6.55,U),(64.4,8.48,U)])
    railing(m,[inset[1],(64.25,-11.72,U),(64.25,-.4,U),(96.55,-.5,U),(96.55,-11.74,U),(127.9,-11.86,U),
               (127.9,8.24,U),(106,8.32,U),(74,8.47,walk(74))])


def access(m):
    # Broad ramp on the north side, then a stair onward to the outer deck.
    for a,b in ((16,30),(30,66)):
        za,zb = (G+(L-G)*(x-16)/50 for x in (a,b))
        ya,yb = north(a)+.2,north(b)+.2
        oa,ob = (9.3+2.4*(x-16)/50 for x in (a,b))
        m.quad((a,ya,za+.02),(b,yb,zb),(b,ob,zb),(a,oa,za+.02),HEX)
        ba,bb = (G,G) if a==16 else (za-.5,zb-.5)
        m.quad((b,ob,bb),(a,oa,ba),(a,oa,za),(b,ob,zb),CONCRETE)
        m.quad((a,ya,ba),(b,yb,bb),(b,yb,zb),(a,ya,za),CONCRETE)
        if a==30:
            m.quad((a,oa,ba),(b,ob,bb),(b,yb,bb),(a,ya,ba),CONCRETE)
            m.quad((30,ya,G),(30,ya,ba),(30,oa,ba),(30,oa,G),CONCRETE)
    m.box(70,10.13,L-.5,8,3.1,.5,CONCRETE,top=HEX)
    flight(m,83,G,74,L,8.75,11.65,18)
    railing(m,[(16,9.2,G),(66,11.55,L),(74,11.55,L),(83,11.55,G)])
    if m.detail:
        railing(m,[(74,8.95,L),(83,8.95,G)])
    for x in (38,46,54,62,69,73):
        top = min(L,G+(L-G)*(x-16)/50)-.4
        m.box(x,10.3,G,.45,.9,top-G,CONCRETE,top=False,bottom=False)
    # The narrow south stair rises from the entry to the upper level.
    flight(m,20.5,G,34.6,U,-11.75,-9.75,26)
    m.box(35.44,-10.75,U-.45,1.68,2,.45,CONCRETE,top=BOARDS[0])
    railing(m,[(20.5,-11.65,G),(34.6,-11.65,U),(36.1,-11.65,U)])
    if m.detail:
        railing(m,[(20.5,-9.85,G),(34.6,-9.85,U)])


def columns(m):
    def post(x,y,top):
        if m.detail:
            for s in (-.14,.14):
                m.box(x,y+s,G,.3,.06,top-G,STEEL,top=False,bottom=False)
            m.box(x,y,G,.07,.24,top-G,STEEL,top=False,bottom=False)
        else:
            m.box(x,y,G,.3,.3,top-G,STEEL,top=False,bottom=False)
    for x in (19.5,28,36.5,45,53.5,62,72,82,92,101,110,119.5):
        post(x,4,(L-.4 if 60<x<75 else U-1))
    for x in (45,53.5,62,101,110,119.5):
        post(x,-9,U-.75)


def build(m):
    lower(m)
    garden(m)
    pavilion(m,22,43,-6.2,1.2)
    pavilion(m,100,117,-7.4,-.8)
    columns(m)
    ceiling(m)
    upper(m)
    access(m)
    # Soft pools under the ceiling and along the open ends.
    for x,y in ((17,-3),(32,3.6),(49,-3),(62,3.6),(78,3),(92,3),(108,2.2),(122,-3)):
        m.light(x,y,G+3.1,8,"ffb78a")
    for x,y in ((5,8),(80,-11),(137,-9),(137,9),(151,0)):
        m.light(x,y,G+.6,8,"ffe0b4")
