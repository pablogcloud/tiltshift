"""Hunts Point Riverside Park Pier on the Bronx River.

A small timber fishing deck, a hinged aluminum gangway and a floating dock.
Local x runs out from the bank, y upstream along the float. Metres.
"""
from math import atan2, cos, hypot, pi, sin
from art import metal, water

Z = 1.4                 # fixed deck
FLOAT = .52             # floating dock
BOARDS = ("b98d72", "ad8268")
FBOARDS = ("b7977f", "ab8b74")
BEAM = "8c9076"         # weathered green treated timber
PILE = "6f6455"
BRACE = "5b5044"
POST = "8b8478"
CAP = "80614c"          # flat timber handrail
MESH = "a3a69f"
ALU = metal("ccd2d0")
WHITE = "eceee8"
STEEL = "d5d8d2"
BLACK = "3a3b3d"
ROPE = "a9673f"
STONE = "ded8cc"
SHADE = water("2f6f7c")

# Survey outline of the fixed deck. The notch at the gangway is judged by eye.
DECK = [(-5.81,.21), (.8,.2), (7.34,-2), (9.66,-1.96), (9.63,1.75), (8.45,1.75),
        (8.45,.95), (7.32,.95), (7.32,2.77), (-5.81,2.78)]
DOCK = (7.33, 10.42, 2.15, 15.38)

PLACE = dict(name="Hunts Point Riverside Park Pier", at=[-73.8813,40.8179], angle=43.5,
             group="park", anchor=[4,3,3], view=[3.5,6,1,20.4,58,14], detail=60,
             area=[(-6,0),(.8,0),(7.3,-2.2),(9.9,-2.2),(10.6,1),(10.6,15.6),(7.1,15.6),(7.1,3),(-6,3)],
             clear=[[(-6,0),(.8,0),(7.3,-2.2),(9.9,-2.2),(10.6,1),(10.6,15.6),(7.1,15.6),(7.1,3),(-6,3)]],
             pierCut=[[(-5.9,.1),(.8,.1),(.8,2.9),(-5.9,2.9)],
                      [(.8,.1),(7.3,-2.2),(9.9,-2.2),(10.6,1),(10.6,2.9),(.8,2.9)],
                      [(7.1,2.85),(10.6,2.85),(10.6,15.6),(7.1,15.6)]])


def mix(a, b, t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def railing(m, path, step=1.95, pickets=()):
    """Raked timber posts, wire mesh panels and a flat handrail."""
    for k,(a,b) in enumerate(zip(path,path[1:])):
        length, turn = hypot(b[0]-a[0],b[1]-a[1]), atan2(b[1]-a[1],b[0]-a[0])
        x,y = mix(a,b,.5)
        m.box(x,y,Z+1.05,length+.1,.17,.07,CAP,turn)
        n = max(1,round(length/step))
        for i in range(n+1):
            if i == 0 and k: continue
            m.box(*mix(a,b,i/n),Z-.22,.11,.13,1.27,POST,turn,top=False,bottom=False)
        if not m.detail:
            for h in (.35,.75):
                m.wire((*a,Z+h),(*b,Z+h),.02,MESH)
        elif k in pickets:
            m.box(x,y,Z+.12,length,.04,.04,MESH,turn)
            q = round(length/.16)
            for i in range(1,q):
                p = mix(a,b,i/q)
                m.wire((*p,Z+.14),(*p,Z+1.03),.011,MESH)
        else:
            for h in (.14,.94):
                m.box(x,y,Z+h,length,.04,.04,MESH,turn)
            for h in (.3,.46,.62,.78):
                m.wire((*a,Z+h),(*b,Z+h),.008,MESH)
            q = round(length/.2)
            for i in range(1,q):
                p = mix(a,b,i/q)
                m.wire((*p,Z+.16),(*p,Z+.94),.008,MESH)


def planks(m, x0, x1, low, high, z, tints, step):
    """Boards laid across the walk. low and high give y at a position x."""
    n = max(1,round((x1-x0)/step)) if m.detail else 1
    for i in range(n):
        p,q = x0+(x1-x0)*i/n, x0+(x1-x0)*(i+1)/n
        m.quad((p,low(p),z),(q,low(q),z),(q,high(q),z),(p,high(p),z),tints[i%2 if m.detail else 0])


def table(m, x, y, turn):
    """Plain backless bench on two pale legs."""
    def at(u, v): return x+u*cos(turn)-v*sin(turn), y+u*sin(turn)+v*cos(turn)
    m.box(x,y,Z+.44,1.75,.48,.07,CAP,turn)
    for u in (-.62,.62):
        m.box(*at(u,0),Z,.09,.4,.44,WHITE,turn,top=False,bottom=False)


def bent(m, x, y0, y1, braced=True):
    """Row of timber piles with a cap beam and crossed braces."""
    m.box(x,(y0+y1)/2,Z-.78,.32,y1-y0+.3,.34,BEAM)
    for y in (y0+.12,y1-.12):
        m.column(x,y,-1,.17,Z+.3,PILE,8 if m.detail else 5,cap=False)
    if braced and m.detail:
        for s in (-1,1):
            a,b = (y0+.2,y1-.2)[::s]
            m.beam((x+s*.17,a,.02),(x+s*.17,b,Z-.85),.085,BRACE,4)


def shade(m):
    """River below the removed survey deck, laid just over the map's bank."""
    with m.drape():
        for ring in ([(-5.5,-.1),(.8,-.1),(7.2,-2.4),(10.1,-2.4),(10.8,1),(10.8,3.1),(-5.5,3.1)],
                     [(7,3.1),(10.8,3.1),(10.8,15.8),(7,15.8)]):
            m.cap(ring,.06,SHADE)


def deck(m):
    def low(x): return .2 if x < .8 else .2-2.2*min(1,(x-.8)/6.54)
    def high(x): return 2.775
    planks(m,-5.81,.8,low,high,Z,BOARDS,.55)
    planks(m,.8,7.32,low,high,Z,BOARDS,.55)
    planks(m,7.32,8.45,low,lambda x:.95,Z,BOARDS,.55)
    planks(m,8.45,9.65,lambda x:-1.97,lambda x:1.75,Z,BOARDS,.6)
    m.sides(DECK,Z-.44,DECK,Z,BEAM)
    m.cap(DECK[::-1],Z-.44,BRACE)
    for x in (-3.4,-.6,2.4,5.2):
        bent(m,x,low(x)+.08,2.7,x>0)
    bent(m,7.75,-1.85,.85)
    bent(m,9.4,-1.85,1.6)
    if m.detail:                       # long braces along the open river side
        for x0,x1 in ((5.2,7.75),(7.75,9.4)):
            y0,y1 = low(x0)+.08,low(x1)+.08
            m.beam((x0,y0,Z-.85),(x1,y1,.05),.085,BRACE,4)
            m.beam((x0,y0,.05),(x1,y1,Z-.85),.085,BRACE,4)
    # Pale concrete seat where the deck meets the park path, with short wing walls.
    m.box(-6,1.5,-.4,.42,3.3,Z+.39,STONE)
    m.beam((-6.05,3.1,.7),(-5.1,4.9,.35),.16,STONE,4)
    m.beam((-6.05,-.1,.7),(-5.0,-1.9,.35),.16,STONE,4)
    m.quad((-9.8,.45,.5),(-6.2,.35,Z),(-6.2,2.65,Z),(-9.8,2.55,.5),STONE)
    for y,v,s in ((.35,.45,1),(2.65,2.55,-1)):
        m.tri(*((-9.8,v,.5),(-6.2,y,.3),(-6.2,y,Z))[::s],STONE)

    railing(m,[(-5.7,.3),(.8,.3),(7.36,-1.88),(9.54,-1.86),(9.54,1.64)],pickets=(2,3))
    railing(m,[(7.22,1.05),(7.22,2.67),(-5.7,2.67)])
    table(m,4.75,2.0,0)
    table(m,6.45,1.35,pi/2)
    # Blank reading panel and a capped post at the upstream rail.
    m.column(.15,2.9,-.8,.1,Z+2.05,STEEL,7,cap=WHITE)
    m.column(7.42,2.95,-.8,.1,Z+2.05,STEEL,7,cap=WHITE)
    m.quad((-.75,2.3,Z+1.16),(-.05,2.3,Z+1.16),(-.05,2.72,Z+1.36),(-.75,2.72,Z+1.36),"8fae96")


def dock(m):
    x0,x1,y0,y1 = DOCK
    ring = [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    n = 24 if m.detail else 1
    for i in range(n):
        p,q = y0+(y1-y0)*i/n, y0+(y1-y0)*(i+1)/n
        m.quad((x0,p,FLOAT),(x1,p,FLOAT),(x1,q,FLOAT),(x0,q,FLOAT),FBOARDS[i%2])
    m.sides(ring,FLOAT-.2,ring,FLOAT,BEAM)
    inner = [(x0+.12,y0+.12),(x1-.12,y0+.12),(x1-.12,y1-.12),(x0+.12,y1-.12)]
    m.sides(inner,-.3,inner,FLOAT-.2,BLACK)
    # Capped steel guide piles, three on the bank side and four on the river side.
    for x,ys in ((x0-.24,(5.9,9.3,12.9)),(x1+.24,(3.7,7.3,10.6,14.1))):
        for y in ys:
            m.column(x,y,-1,.17,3.72,STEEL,10 if m.detail else 6,cap=False)
            m.column(x,y,2.72,.2,.2,WHITE,10 if m.detail else 6,.05)
            if m.detail:
                m.box(x,y,FLOAT-.12,.52,.52,.1,BLACK)


def dolphin(m, x, y):
    """Leaning cluster of dark timber piles bound with rope."""
    for i in range(3):
        c,s = cos(.5+2.094*i),sin(.5+2.094*i)
        m.beam((x+.5*c,y+.5*s,-1),(x+.2*c,y+.2*s,3.3),.19,BLACK,7 if m.detail else 4)
        m.column(x+.2*c,y+.2*s,3.27,.17,.05,PILE,7 if m.detail else 4)
    if m.detail:
        for z,r in ((1.35,.56),(2.65,.46)):
            m.column(x,y,z,r,.2,ROPE,9,cap=False)


def gangway(m):
    a,b = (9.05,1.75,Z),(9.05,9.15,FLOAT+.1)
    half = .58
    n = 14 if m.detail else 1
    for i in range(n):
        p,q = mix(a,b,i/n),mix(a,b,(i+1)/n)
        m.quad((p[0]-half,*p[1:]),(p[0]+half,*p[1:]),(q[0]+half,*q[1:]),(q[0]-half,*q[1:]),
               ("bcc3bd","b1b9b3")[i%2])
    m.quad((a[0]-half,b[1],b[2]-.09),(a[0]+half,b[1],b[2]-.09),
           (a[0]+half,a[1],a[2]-.09),(a[0]-half,a[1],a[2]-.09),MESH)
    for s in (-1,1):
        def pt(t, h): 
            p = mix(a,b,t)
            return p[0]+s*half,p[1],p[2]+h
        for h in (0,1.07):
            m.beam(pt(0,h),pt(1,h),.055,ALU,4)
        if m.detail:
            m.beam(pt(0,.55),pt(1,.55),.03,ALU,4)
        for i in range(7):
            if m.detail or i in (0,3,6):
                m.beam(pt(i/6,0),pt(i/6,1.07),.035,ALU,4)
            if i < 6 and m.detail:
                m.beam(pt(i/6,0 if i%2 else 1.07),pt((i+1)/6,1.07 if i%2 else 0),.026,ALU,4)


def build(m):
    shade(m)
    deck(m)
    dock(m)
    gangway(m)
    dolphin(m,13.4,-1)
    dolphin(m,11.8,20)
