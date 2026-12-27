"""Erie Basin Park ferry landing. A concrete headland with a long shelter and
three boarding ramps, beside the preserved shipyard crane on its stepped dock.

X runs east and y north. Heights are above the deck, which sits G metres over
the local ground. Survey heights are NAVD88 with the deck near 2.4.
"""
from math import atan2, cos, hypot, pi, sin
from art import circle, clear_glass, glass, leaf, lit
from details import boulder, shrub

G = .88                  # clears the map ground, which climbs inland
APRON = G-.28            # timber edge below the plaza, where boats come in
BED = -2.6               # foot of the quay walls, under the water

PAVE = "aea79c"
BAND = "ddd0b2"
COPING = "d9d5c9"
QUAY = "a39d92"
TIMBER = "cdb891"
FENDER = "5c5148"
RAIL = "8fa3a8"
MESH = "93a2a6"
STEEL = "7f939d"       # blue-gray crane paint
STEEL2 = "6c808b"
HOUSE = "9aa9af"
ROOF = "c3c9c9"
SHELTER = "aab4b9"
RAMP = "c2ccd0"
GALV = "bcc5c7"
YELLOW = "e8bd45"
RUST = "a5604c"
STONE = "9d9a92"
SOIL = "96805f"

# Quay edge from the shoreline survey, anticlockwise.
HEADLAND = [(9.8,14.3),(5.5,6.9),(-2.7,-6.4),(9.8,-14.5),(23,-5.3),(33.7,-15.5)]
DOCK = [(-18.6,52.8),(-40.7,28),(-42.1,26.5),(-43.9,27.8),(-49,22.7),(-49.4,18.1),(-51.6,19.5),
        (-53.4,17.8),(-46.3,10.9),(-38.2,20.2),(-31.7,14.5),(-27.4,18.8),(-23.3,15.7),(-5.2,34.6),(12,18)]
INLAND = [(36.2,8.9),(14.6,27),(-14,51.7)]
PLAZA = HEADLAND+INLAND+DOCK
PLANTING = [(36.2,8.9),(33.2,18.4),(8.4,40.3),(-12.6,59),(-14,51.7),(14.6,27)]
RIPRAP = [(-11.2,27),(-5.4,24.9),(.5,19.5),(9.3,16.4),(12,18),(-5.2,34.6)]
# The raised plaza stops short of the timber apron on the two boarding sides.
INNER = [(3.35,-3.9),(10.05,-10.85),(20.9,-3.3)]
W0, TIP, E0 = (-2.7,-6.4), (9.8,-14.5), (23,-5.3)

PLACE = dict(name="Erie Basin Park Ferry Landing", at=[-74.0134,40.6710], angle=0, group="park",
             view=[-13,15,9,18.95,58,28], anchor=[8,2,5], detail=90,
             area=HEADLAND+INLAND+DOCK,
             replace=[[(17.6,11.6),(7.1,-4.4),(2.3,-1),(12.6,14.8)]],
             clear=[HEADLAND+[(36.2,8.9),(33.2,18.4),(8.4,40.3),(-12.6,59)]+DOCK],
             pierCut=[])


def mix(a, b, t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def railing(m, path, z=G, step=2.4):
    for a,b in zip(path,path[1:]):
        length = hypot(b[0]-a[0],b[1]-a[1])
        turn = atan2(b[1]-a[1],b[0]-a[0])
        mid = mix(a,b,.5)
        m.box(*mid,z+1.02,length,.2 if m.detail else .26,.07,RAIL,turn,bottom=False)
        n = max(1,round(length/step))
        if m.detail:
            for h in (.2,.47,.74):
                m.wire((*a,z+h),(*b,z+h),.016,MESH)
            for i in range(n+1):
                m.box(*mix(a,b,i/n),z,.07,.15,1.02,STEEL2,turn,top=False,bottom=False)


def lamp(m, x, y, h=5.2):
    """Slim pole with a shallow reflector dish."""
    m.column(x,y,G,.085,h,GALV,6 if m.detail else 3,.06,cap=False)
    if m.detail:
        m.lathe(x,y,[(.1,G+h-.35),(.17,G+h-.12)],lit("fff0cf"),7)
        m.lathe(x,y,[(.17,G+h-.12),(.7,G+h),(.6,G+h+.07),(0,G+h+.1)],GALV,10)
    else:
        m.column(x,y,G+h-.1,.6,.16,lit("ffe9c4"),5,cap=GALV)
    m.light(x,y,G+h-.2,12,"ffc987",True)


def ground(m):
    base = [(9.8,14.3),(5.5,6.9),INNER[0],INNER[1],INNER[2],E0,(33.7,-15.5)]+INLAND+DOCK
    m.cap(base,G,PAVE)
    for path in ([(12,18),(9.8,14.3),(5.5,6.9)],[E0,(33.7,-15.5)],DOCK):
        for a,b in zip(path,path[1:]):
            m.quad((*a,BED),(*b,BED),(*b,G),(*a,G),QUAY)
            if m.detail:
                turn = atan2(b[1]-a[1],b[0]-a[0])
                length = hypot(b[0]-a[0],b[1]-a[1])
                x,y = mix(a,b,.5)
                m.box(x-sin(turn)*.24,y+cos(turn)*.24,G-.05,length,.5,.13,COPING,turn,bottom=False)
    # Ease both ends of the plaza down to the map's esplanade.
    m.quad((33.7,-15.5,G),(38.6,-13.7,.08),(41.4,10.2,.44),(36.2,8.9,G),PAVE)
    m.tri((33.7,-15.5,G),(33.7,-15.5,-1),(38.6,-13.7,.08),QUAY)
    m.quad((-14,51.7,G),(-12.6,59,.9),(-17.4,56.4,.84),(-18.6,52.8,G),PAVE)
    # Pale concrete bands laid at loose angles, like timbers dropped on the plaza.
    if m.detail:
        for a,b in (((-15,46.5),(-9.5,41)),((-19,44),(-6,47.4)),((-14.5,33.6),(-20.5,23.6)),((-17,37.2),(6,29.8)),
                    ((-4.5,42),(-6.2,30.6+5.5)),((12.7,18.6),(20.5,21.6)),((-36.5,23.2),(-27,20.6)),((-12,36.5),(-1,40))):
            m.box(*mix(a,b,.5),G,hypot(b[0]-a[0],b[1]-a[1]),.55,.025,BAND,atan2(b[1]-a[1],b[0]-a[0]),bottom=False)
    # Planted bank between the plaza and the parking lot.
    m.prism(PLANTING,-.4,G+.18,COPING,cap=SOIL)
    a,b = (36,13.4),(-12.6,55.2)
    for i in range(15):
        t = (i+.6)/15.4
        x,y = mix(a,b,t)
        s = 1.6 if i%2 else -1.5
        m.tree(x+.65*s,y+.76*s,G+.15,4.2+.7*(i*7%4),"cedar")
        if i%2==0:
            m.box(x-.4*s,y-.5*s,G,2.3,1.15,1.35 if i%4 else 1.8,"cbc6ba",-.72,bottom=False)
        if m.detail:
            for k in (-1,1):
                shrub(m,x+k*1.2-.5*s,y-k*1.1-.4*s,G+.15,.55+.1*(i%3),leaf(("7f9150","9a9a58","6f8a4a")[(i+k)%3]),5)
    m.prism(RIPRAP,-.9,.52,"857f75",cap="a39c8d")
    # Stone revetment in the notch between the two docks.
    if m.detail:
        for i in range(17):
            t,s = (i+.5)/17,(i*.618)%1
            x,y = mix(mix((-9.6,28),(9.4,16.2),t),mix((-5.6,32.8),(11,17.6),t),s*.8)
            boulder(m,x,y,.3,.95+.25*(i%3),.8+.15*(i%4),.75+.2*(i%3),i,STONE,"b0aca3")


def bench(m, x, y, turn, w=2.4):
    if m.detail:
        for u in (-.38,.38):
            m.box(x+u*w*cos(turn),y+u*w*sin(turn),G,.09,.45,.42,STEEL2,turn,top=False,bottom=False)
    m.box(x,y,G+.42,w,.5,.08,GALV,turn)


def shelter(m):
    """Open waiting shelter, a flat metal roof on posts with a glazed back."""
    a,b,c,d = (7.1,-3.1),(16.4,11),(12.7,13.4),(3.5,-.7)
    turn = atan2(b[1]-a[1],b[0]-a[0])
    cx,cy = (a[0]+c[0])/2,(a[1]+c[1])/2
    def at(u,v):
        return cx+u*cos(turn)-v*sin(turn), cy+u*sin(turn)+v*cos(turn)
    top = G+2.32
    m.prism([a,b,c,d],top,top+.24,SHELTER,cap=ROOF,bottom=True)
    if m.detail:
        m.box(cx,cy,top+.24,16.6,.12,.05,SHELTER,turn,bottom=False)
        for i in range(1,9):
            x,y = at(-8.45+16.9*i/9,0)
            m.box(x,y,top+.24,.07,4.2,.035,SHELTER,turn,bottom=False)
    n = 6 if m.detail else 4
    for i in range(n):
        u = -7.9+15.8*i/(n-1)
        for v in (-1.75,1.75):
            m.box(*at(u,v),G,.14,.14,2.32,STEEL2,turn,top=False,bottom=False)
        if m.detail:
            m.beam((*at(u,-1.75),top-.1),(*at(u,1.75),top-.1),.07,STEEL2,4)
    m.box(*at(0,1.75),G+.3,15.7,.05,1.75,clear_glass("a9cfd8"),turn)
    if m.detail:
        for z in (.27,2.05):
            m.box(*at(0,1.75),G+z,15.8,.1,.06,STEEL2,turn)
        for u in (-5.6,0,5.6):
            bench(m,*at(u,1.05),turn,3.4)
    for u in (-5.3,0,5.3):
        m.box(*at(u,0),top-.05,1.7,.16,.05,lit("fff0cf"),turn)
        m.light(*at(u,0),top-.5,4.5,"ffd9a0")


def berth(m, a, b, t):
    """A hinged ramp between two braced fender frames, facing the water."""
    turn = atan2(b[1]-a[1],b[0]-a[0])
    x,y = mix(a,b,t)
    def at(u,out):
        return x+u*cos(turn)+out*sin(turn), y+u*sin(turn)-out*cos(turn)
    for s in (-1,1):
        for u in (1.55,2.75):
            m.column(*at(s*u,.55),BED,.19,G+3.05-BED,FENDER,7 if m.detail else 4,cap="766a5e")
        m.beam((*at(s*2.15-.95,.6),G+1.2),(*at(s*2.15+.95,.6),G+1.2),.13,STEEL2,4)
        if m.detail:
            m.beam((*at(s*2.15-.95,.6),G+2.45),(*at(s*2.15+.95,.6),G+2.45),.13,STEEL2,4)
            for u in (1.55,2.75):
                m.beam((*at(s*u,.5),G+2.5),(*at(s*u,-1.75),APRON),.075,STEEL2,4)
            m.beam((*at(s*1.2,-1.5),APRON+1.05),(*at(s*1.05,2.1),G-.05+1),.04,RAIL,4)
            for o,z in ((-1.5,APRON),(.3,APRON+.05),(2.1,G-.1)):
                m.beam((*at(s*1.15,o),z),(*at(s*1.12,o),z+1.05),.035,RAIL,4)
    p,q,r,s = at(-1.1,-1.6),at(1.1,-1.6),at(1.05,2.3),at(-1.05,2.3)
    m.quad((*s,G-.12),(*r,G-.12),(*q,APRON+.12),(*p,APRON+.12),RAMP)
    m.quad((*p,APRON+.02),(*q,APRON+.02),(*r,G-.3),(*s,G-.3),STEEL2)
    for c,d in ((p,s),(r,q)):
        z,w = (APRON,G-.24) if c==p else (G-.24,APRON)
        m.quad((*c,z),(*c,z+.13),(*d,w+.13),(*d,w),STEEL2)
    m.quad((*s,G-.3),(*r,G-.3),(*r,G-.12),(*s,G-.12),YELLOW)
    m.light(*at(0,-1),G+2.4,5,"ffe0ac")


def landing(m):
    # Low timber apron around the point.
    m.cap([(5.5,6.9),W0,TIP,E0,INNER[2],INNER[1],INNER[0]],APRON,TIMBER)
    m.quad((5.5,6.9,BED),(*W0,BED),(*W0,APRON),(5.5,6.9,APRON),QUAY)
    m.quad((5.5,6.9,APRON),(*INNER[0],APRON),(*INNER[0],G),(5.5,6.9,G),COPING)
    m.quad((*INNER[0],APRON),(*INNER[1],APRON),(*INNER[1],G),(*INNER[0],G),COPING)
    m.quad((*INNER[1],APRON),(*INNER[2],APRON),(*INNER[2],G),(*INNER[1],G),COPING)
    for a,b in ((W0,TIP),(TIP,E0)):
        length = hypot(b[0]-a[0],b[1]-a[1])
        turn = atan2(b[1]-a[1],b[0]-a[0])
        m.quad((*a,BED),(*b,BED),(*b,APRON),(*a,APRON),QUAY)
        for z in (-.55,-1.05) if m.detail else (-.55,):
            m.box(*mix(a,b,.5),z,length,.3,.3,FENDER,turn)
        if m.detail:
            n = round(length/1.2)
            for i in range(1,n):
                p = mix(a,b,i/n)
                q = p[0]-sin(turn)*2.4,p[1]+cos(turn)*2.4
                m.quad(*[(u,v,APRON+.012) for u,v in ((p[0]-.03*cos(turn),p[1]-.03*sin(turn)),
                         (p[0]+.03*cos(turn),p[1]+.03*sin(turn)),(q[0]+.03*cos(turn),q[1]+.03*sin(turn)),
                         (q[0]-.03*cos(turn),q[1]-.03*sin(turn)))],"a8956f")
    berth(m,W0,TIP,.2)
    berth(m,W0,TIP,.74)
    berth(m,TIP,E0,.72)
    # Handrail along the plaza with a gate opposite each ramp.
    def rail(a,b,gaps):
        length = hypot(b[0]-a[0],b[1]-a[1])
        stops = [0]+[s for g in gaps for s in (g-1.2/length,g+1.2/length)]+[1]
        for s,t in zip(stops[::2],stops[1::2]):
            if t-s>.03: railing(m,[mix(a,b,s),mix(a,b,t)])
    rail(INNER[0],INNER[1],(.14,.7))
    rail(INNER[1],INNER[2],(.72,))
    # Gray float-side equipment box on the northwest edge.
    m.box(2.7,.4,APRON,1.9,1.1,1.1,GALV,atan2(13.3,8.2),bottom=False)
    bench(m,8.6,-7.4,atan2(-6.95,6.7),4.2)
    bench(m,16.1,-5.4,atan2(7.55,10.85),4.2)


# Crane frame: u runs along the quay, v across it. Survey centre of the tower.
CX,CY,CU,SU = -26.9,32.1,.651,.759
H = G-2.4                      # NAVD88 to model height


def crane(m):
    def at(u,v,z):
        return CX+u*CU-v*SU, CY+u*SU+v*CU, z+H
    turn = atan2(SU,CU)
    signs = ((-1,-1),(1,-1),(1,1),(-1,1))
    k = 5 if m.detail else 4
    # Portal: four stout legs under a girder deck.
    low,mid,top = 9.2,13.3,20.3
    for a,b in signs:
        m.beam(at(5*a,6*b,2.4),at(4.7*a,5.7*b,low-.6),.42,STEEL,4)
        m.box(*at(5*a,6*b,2.4),2.1,1.1,.95,STEEL2,turn,bottom=False)
    for s in (-1,1):
        m.box(*at(0,5.7*s,low-1.1),10.2,.5,1,STEEL,turn)
        m.box(*at(4.75*s,0,low-1.1),.5,11.6,1,STEEL,turn)
        if m.detail:
            for a in (-1,1):
                m.beam(at(4.8*a,5.75*s,5.6),at(2.2*a,5.75*s,low-1),.17,STEEL,4)
                m.beam(at(4.8*s,5.75*a,5.6),at(4.8*s,3*a,low-1),.17,STEEL,4)
    # Walkway around the portal, open in the middle.
    ring = [at(a*5.3,b*6.3,0)[:2] for a,b in signs]
    hole = [at(a*3.2,b*4.2,0)[:2] for a,b in signs]
    m.cap(ring,low+H+.02,GALV,[hole[::-1]])
    m.cap(ring[::-1],low+H-.08,STEEL2,[hole])
    m.sides(ring,low+H-.08,ring,low+H+.02,STEEL2)
    # Tapering tower, two tiers of crossed braces.
    def leg(a,b,z):
        t = (z-low)/(top-low)
        return at(a*(4.3-1.2*t),b*(4.9-1.8*t),z)
    for i,(a,b) in enumerate(signs):
        c,d = signs[(i+1)%4]
        m.beam(leg(a,b,low),leg(a,b,top),.27,STEEL,4)
        for p,q in ((low,mid),(mid,16.9),(16.9,top)):
            r = .13 if m.detail else .18
            m.beam(leg(a,b,p),leg(c,d,q),r,STEEL,4 if m.detail else 3)
            m.beam(leg(c,d,p),leg(a,b,q),r,STEEL,4 if m.detail else 3)
            if m.detail:
                m.beam(leg(a,b,q),leg(c,d,q),.15,STEEL,4)
        if m.detail:
            # Inner bracing carries down to the quay.
            m.beam(at(a*5,b*6,3.4),at(a*3.4,b*4.3,low-.3),.14,STEEL,4)
    if m.detail:
        # Ladder up one side.
        for s in (-.25,.25):
            m.beam(at(-3.6+s,-4.6,low),at(-2.8+s,-3.3,top),.045,GALV,3)
        for i in range(14):
            t = (i+.5)/14
            m.wire(at(-3.85+.8*t,-4.6+1.3*t,low+(top-low)*t),at(-3.35+.8*t,-4.6+1.3*t,low+(top-low)*t),.03,"bcc5c7")
    # Upper gallery and slewing ring.
    m.box(*at(0,0,top-.15),8.6,9.4,.25,GALV,turn)
    for z,u,v in ((low,5.2,6.2),(top+.1,4.2,4.6)):
        pts = [at(a*u,b*v,z) for a,b in signs]
        for p,q in zip(pts,pts[1:]+pts[:1]):
            m.beam((*p[:2],p[2]+1.05),(*q[:2],q[2]+1.05),.045 if m.detail else .07,GALV,4 if m.detail else 3)
            if m.detail:
                m.wire((*p[:2],p[2]+.55),(*q[:2],q[2]+.55),.025,"aeb9bd")
                for i in range(5):
                    x,y,w = mix(p,q,i/5)
                    m.beam((x,y,w),(x,y,w+1.05),.035,GALV,3)
    m.column(CX,CY+.3,top+H+.1,2.5,1.95,STEEL2,14 if m.detail else 8)
    upperworks(m)
    # Floodlights at the feet wash up through the steelwork at night.
    for a,b in ((-1,1),(1,-1)):
        x,y,z = at(a*6.2,b*6.8,2.4)
        m.light(x,y,z+1.2,9,"ffe2bd")
    x,y,z = at(0,0,low)
    m.light(x,y,z+4,7,"ffe2bd",True)


def upperworks(m):
    """Machinery house, mast and boom. The boom points due west."""
    y0 = 32.45
    # House seen from the side: raised counterweight at the back, cab in front.
    side = [(-20.4,23.4),(-20.4,26.1),(-21.1,26.45),(-30.3,26.2),(-32.4,24.7),(-32.4,22.3),(-24.6,22.3),(-23.7,23.1)]
    s,n = y0-3.2,y0+3.2
    for (a,p),(b,q) in zip(side,side[1:]+side[:1]):
        paint = ROOF if min(p,q)>26 else HOUSE
        m.quad((a,s,p+H),(a,n,p+H),(b,n,q+H),(b,s,q+H),paint)
    body = [(-24.6,22.3),(-32.4,22.3),(-32.4,24.7),(-30.3,26.2),(-21.1,26.45),(-20.4,26.1),(-20.4,23.4),(-23.7,23.1)]
    order = ((7,0,1),(7,1,2),(7,2,3),(7,3,4),(7,4,5),(7,5,6))
    for y,flip in ((s,False),(n,True)):
        for i,j,k in order:
            p,q,r = [(body[c][0],y,body[c][1]+H) for c in (i,j,k)]
            m.tri(*((r,q,p) if flip else (p,q,r)),HOUSE)
    for y,d in ((s,-1),(n,1)):
        for x,w,paint in ((-31.3,1.2,lit("ffe2ae") if d<0 else glass("2f4450")),(-28.6,1.1,glass("2f4450")),(-26.4,1.1,glass("2f4450"))):
            v = y+d*.04
            p = [(x-w/2,v,24+H-.6),(x+w/2,v,24+H-.6),(x+w/2,v,24.7+H),(x-w/2,v,24.7+H)]
            m.quad(*(p if d<0 else p[::-1]),paint)
    if m.detail:
        m.quad((-32.44,y0+2.4,23.4+H),(-32.44,y0-2.4,23.4+H),(-32.44,y0-2.4,24.5+H),(-32.44,y0+2.4,24.5+H),glass("2f4450"))
        for x in (-28,-24.5):
            m.box(x,y0,26.3+H,1.3,2.2,.5,HOUSE,bottom=False)
    # A-frame mast above the roof.
    peak = 31.2
    for d in (-1,1):
        m.beam((-29.8,y0+2.1*d,26+H),(-27,y0+.9*d,peak+H),.2,STEEL,4)
        m.beam((-23.4,y0+2.1*d,26.3+H),(-27,y0+.9*d,peak+H),.16,STEEL,4)
        if m.detail:
            m.beam((-28.5,y0+1.5*d,28.45+H),(-25.2,y0+1.5*d,28.75+H),.09,STEEL,4)
    m.beam((-27,y0-1.2,peak+H),(-27,y0+1.2,peak+H),.26,STEEL2,6)
    m.beam((-28.5,y0-1.5,28.45+H),(-28.5,y0+1.5,28.45+H),.1,STEEL,4)
    # Lattice boom, deepest a third of the way out.
    root,tip = (-31.3,23.5),(-53.7,39.9)
    ln = hypot(tip[0]-root[0],tip[1]-root[1])
    dx,dz = (tip[0]-root[0])/ln,(tip[1]-root[1])/ln
    def chord(t,a,b):
        w = 1.55-1.2*t
        h = .25+.62*min(t/.25,1) if t<.25 else .87-.6*(t-.25)/.75
        return (root[0]+dx*ln*t+dz*h*b, y0+w*a, root[1]+dz*ln*t-dx*h*b+H)
    stops = (0,.25,1)
    for a in (-1,1):
        for b in (-1,1):
            for p,q in zip(stops,stops[1:]):
                m.beam(chord(p,a,b),chord(q,a,b),.1 if m.detail else .15,STEEL,4 if m.detail else 3)
    n = 15 if m.detail else 6
    for i in range(n):
        p,q = i/n,(i+1)/n
        f = 1 if i%2 else -1
        for a in (-1,1):
            m.beam(chord(p,a,f),chord(q,a,-f),.055 if m.detail else .1,STEEL,3)
        if m.detail:
            for b in (-1,1):
                m.beam(chord(p,f,b),chord(q,-f,b),.05,STEEL,3)
    x,z = tip
    m.box(x,y0,z+H-.45,1,.9,.75,STEEL2)
    if m.detail:
        m.column(x-.1,y0,z+H+.3,.12,.22,lit("ff6a50"),6)
    else:
        m.box(x-.1,y0,z+H+.3,.3,.3,.22,lit("ff6a50"),bottom=False)
    m.light(x-.1,y0,z+H+.45,4,"ff6a50",True)
    # Luffing ropes to the mast and the two hoist lines.
    for d in (-.6,-.2,.2,.6):
        m.wire((-27,y0+d,peak+H+.2),(x+1.4,y0+d*.6,z+H-.6),.045,"4d5960")
    for sx,drop,r in ((x-.35,4.2,.18),(x+1.5,9.4,.34)):
        for d in (-.15,.15) if r>.2 else (0,):
            m.wire((sx,y0+d,z+H-.4 if r<.2 else z+H-1.4),(sx,y0+d,z+H-drop),.035,"4d5960")
        m.box(sx,y0,z+H-drop-r*3,r*1.5,r*1.3,r*3,FENDER)


def relics(m):
    """Salvaged yard equipment kept inside round railed enclosures."""
    def pen(x,y,r,floor):
        m.column(x,y,G,r,.08,COPING,18 if m.detail else 10,cap=floor)
        ring = circle(x,y,r-.08,14 if m.detail else 8)
        m.rail([(*p,G+1) for p in ring],.05 if m.detail else .08,GALV,4 if m.detail else 3,True)
        if m.detail:
            m.rail([(*p,G+.55) for p in ring],.03,GALV,3,True)
            for p in ring[::2]:
                m.beam((*p,G),(*p,G+1),.04,GALV,4)
    pen(-7.8,40.2,2.9,"b7a98f")
    for i in range(9):
        a,r = 2*pi*i/8,(0 if i==8 else 1.75)
        x,y = -7.8+r*cos(a),40.2+r*sin(a)
        if m.detail:
            m.lathe(x,y,[(.42,G+.08),(.3,G+.25),(.28,G+.72),(.47,G+.86),(.4,G+1.05),(0,G+1.12)],YELLOW,8)
        else:
            m.column(x,y,G+.08,.36,1,YELLOW,5)
    pen(-15.3,38.6,2.1,RUST)                 # tool bed, left plain
    pen(26.4,10.8,1.9,"b7a98f")
    for i,(dx,dy,c) in enumerate(((-.6,-.5,YELLOW),(.7,-.2,"b7a06a"),(0,.75,"4b606b"))):
        m.ellipsoid(26.4+dx,10.8+dy,G+.5,.75,.68,.5,c,8 if m.detail else 5,4 if m.detail else 3,i)
    pen(-19.6,45.4,1.6,"b7a98f")             # deck winch
    m.beam((-20.5,44.4,G+.75),(-18.7,46.4,G+.75),.42,"49758c",8 if m.detail else 5)
    for x,y in ((-20.5,44.4),(-18.7,46.4)):
        m.beam((x-.06,y-.07,G+.75),(x+.06,y+.07,G+.75),.65,"3f6579",10 if m.detail else 6)
        if m.detail:
            m.cap(circle(x,y,.5,8),G+.1,"3f6579")
    # Mooring bollards still in line along the quay.
    for x,y in ((-46.4,13.4),(-50.6,17),(-36.8,27.6),(-22.3,44.2),(31.4,-11.2)):
        m.column(x,y,G,.3,.62,YELLOW,8 if m.detail else 5,.24,cap=YELLOW)


def build(m):
    ground(m)
    landing(m)
    shelter(m)
    crane(m)
    relics(m)
    quay = [(-19.3,52),(-40.9,27.7),(-42.1,27.1),(-43.9,27.1),(-48.5,22.5),(-48.9,17.4),(-51.6,18.8),
            (-52.7,17.8),(-46.4,11.7),(-38.3,20.9),(-31.7,15.2),(-27.4,19.5),(-23.3,16.4),(-5.2,35.4),(12.8,18)]
    railing(m,quay)
    railing(m,[(12.8,18),(10.4,14),(6.1,6.6),(3.8,-3.9)])
    railing(m,[(23.1,-4.6),(33.6,-14.7)])
    for x,y in ((21.6,-1.4),(24.8,17),(9,29.6),(-2.6,39.2),(-13.6,49.6),(-34.4,20),(-44.8,15.2)):
        lamp(m,x,y)
    for t in (.12,.24,.38,.52,.66,.8,.92):
        x,y = mix((33.4,10),(-12.2,49),t)
        bench(m,x-.2,y-.3,atan2(39,-45.6),2.6)
    for i in range(5):
        x,y = mix((23.6,-2.8),(33.4,5.2),(i+.5)/5)
        m.ellipsoid(x,y,G+.32,.36,.36,.36,"b9b3a7",8 if m.detail else 5,5 if m.detail else 3)
