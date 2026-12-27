"""Pier 46 in Hudson River Park. A recessed synthetic lawn on a short pier.

Local x runs along the pier toward Charles Street and y toward the north rail.
Heights are above the river. The map's esplanade is lower than the real one,
so the walks ease down to meet it at the landward end.
"""
from math import atan2, cos, hypot, pi, sin
from art import circle, leaf, lit, metal, pavement, pavers, water
from details import shrub

DECK = 1.25             # raised walks
LAWN = .85              # turf and the paved tree grove beside it
SHORE = .53             # map esplanade at the pier root
W0, W1, W2, W3 = -48.68, 32, 45.2, 50
X0, X1, Y0, Y1 = -26, 33, -5.3, 12.4       # lawn, up to the tree grove

SOUTH = [(-48.68,-13.8),(-33.2,-13.14),(-12.2,-13.17),(33,-13.48),(50,-13.82)]
NORTH = [(-48.68,16.31),(-33.65,16.18),(-7.55,16.28),(19.8,16.03),(50,16.52)]

PLACE = dict(name="Pier 46", at=[-74.0114,40.73416], angle=-3.33, group="park",
             order=60, anchor=[0,3,5], view=[1,1.5,1.5,18.85,54,32], detail=88,
             area=SOUTH+NORTH[::-1], clear=[[0,1.4,99,30.8]], pierCut=[[0,1.4,99.6,31.2]])

PAVING = pavement("cfc8bb")
JOINT = pavement("b5aea2")
SLATE = pavers("9aa0a3")
BAND = "d3cdc1"
STONE = "8f9496"
FASCIA = "a8a398"
PILE = "5f5146"
GRASS = "4b9049"
MULCH = "76604c"
WOOD = "b5865c"
GREEN = metal("8fb5a8")       # pale green lamp posts
POST = metal("9a8f80")
RAIL = metal("c3c8c6")
DARK = metal("3b4446")
SHADE = water("25708f")
LEAVES = ("5f8f48","7da253","4f8046","8aa65a")

# x, y, height, species, estimated by eye
TREES = [(36.6,10.2,8.3),(41.4,10.4,7.9),(36.5,5.4,8.5),(41.3,5.5,8.1),(36.6,.7,7.9),(41.4,.7,8.2)]
GROVE = [(-42.2,9.9,8.6),(-38,12,9),(-29.2,11.6,8.6),(-34.6,5.4,8.4),(-41.2,1.4,8),
         (-33.4,-1.6,8.8),(-42.4,-4.5,7.4),(-31,-4.4,7.8)]
PLANTERS = (-15.5,2.5,20.5)
STREET = [(-18.2,6.6),(.2,7.2),(4.9,6.6),(22.9,6.3)]


def lerp(path, x):
    for (a,b),(c,d) in zip(path,path[1:]):
        if x <= c:
            return b+(d-b)*(x-a)/(c-a)
    return path[-1][1]


def ys(x): return lerp(SOUTH,x)
def yn(x): return lerp(NORTH,x)


def level(x):
    if x <= W1:
        return DECK
    if x <= W2:
        return DECK+(LAWN-DECK)*(x-W1)/(W2-W1)
    return LAWN+(SHORE-LAWN)*(x-W2)/(W3-W2)


def deck(m):
    xs = sorted({p[0] for p in SOUTH+NORTH}|{X0,W1,W2})
    for a,b in zip(xs,xs[1:]):
        p,q = level(a),level(b)
        def strip(y0,y1):
            m.quad((a,y0(a),p),(b,y0(b),q),(b,y1(b),q),(a,y1(a),p),PAVING)
        if b <= X0 or a >= W2:
            strip(ys,yn)
        else:
            strip(ys,lambda x: Y0)
            strip(lambda x: Y1,yn)
            # Low walls down to the lawn.
            if p > LAWN:
                m.quad((b,Y0,LAWN),(a,Y0,LAWN),(a,Y0,p),(b,Y0,q),STONE)
                m.quad((a,Y1,LAWN),(b,Y1,LAWN),(b,Y1,q),(a,Y1,p),STONE)
        m.quad((a,ys(a),p-.55),(b,ys(b),q-.55),(b,ys(b),q),(a,ys(a),p),FASCIA)
        m.quad((b,yn(b),q-.55),(a,yn(a),p-.55),(a,yn(a),p),(b,yn(b),q),FASCIA)
    m.quad((W0,yn(W0),DECK-.55),(W0,ys(W0),DECK-.55),(W0,ys(W0),DECK),(W0,yn(W0),DECK),FASCIA)
    m.quad((X0,Y0,LAWN),(X0,Y1,LAWN),(X0,Y1,DECK),(X0,Y0,DECK),STONE)
    # Dark threshold where the pier leaves the bulkhead, and wide slab joints.
    def stripe(a,b,y0,y1,tint):
        p,q = level(a)+.022,level(b)+.022
        m.quad((a,y0,p),(b,y0,q),(b,y1,q),(a,y1,p),tint)
    stripe(47.4,48.9,-13.2,15.9,SLATE)
    if m.detail:
        for i in range(24):
            x = -45.5+3.8*i
            inside = X0-.5 < x < W2
            for y0,y1 in (((ys(x)+.4,Y0-1.55),(Y1+.4,yn(x)-.4)) if inside else ((ys(x)+.4,yn(x)-.4),)):
                stripe(x,x+.09,y0,y1,JOINT)
        for a,b in ((W0+.4,W1),(W1,W2)):
            for y in (-11.6,-9.3):
                stripe(a,b,y,y+.09,JOINT)
        for y in (-7,-3.2,.6,4.4,8.2,12):
            stripe(W0+.4,X0-.4,y,y+.09,JOINT)
    # River in the shadow of the deck, with timber piles along the open sides.
    m.quad((W0+.1,ys(W0)+.1,.2),(49,ys(49)+.1,.2),(49,yn(49)-.1,.2),(W0+.1,yn(W0)-.1,.2),SHADE)
    n = 29 if m.detail else 10
    for i in range(n):
        x = -47.9+92*i/(n-1)
        for y in (ys(x)-.02,yn(x)+.02):
            m.column(x,y,-1,.2 if m.detail else .27,level(x)+.62,PILE,6 if m.detail else 4)
    for i in range(9 if m.detail else 4):
        m.column(W0,-12.6+27.8*i/(8 if m.detail else 3),-1,.2 if m.detail else .27,DECK+.62,PILE,6 if m.detail else 4)


def lawn(m):
    # Turf wraps past the south side of the tree grove.
    grass = [(X0,Y0),(W2,Y0),(W2,-2.2),(X1,-2.2),(X1,Y1),(X0,Y1)]
    m.cap(grass,LAWN,GRASS)
    m.cap([(X1,-2.2),(W2,-2.2),(W2,Y1),(X1,Y1)],LAWN,SLATE)
    if m.detail:
        # Pale paving bands between the trees.
        for y in (3,7.9):
            m.box(39,y,LAWN,11.9,1,.025,BAND,bottom=False)
        m.box(39,5.1,LAWN,.95,14.5,.03,BAND,bottom=False)
    # Stone coping on the long north side and the river end.
    m.box((X0+W1)/2,Y1+.16,DECK,W1-X0,.36,.07,STONE,bottom=False)
    m.box(X0-.16,(Y0+Y1)/2,DECK,.36,Y1-Y0+.7,.07,STONE,bottom=False)
    m.box(X0+.24,(Y0+Y1)/2,LAWN,.48,Y1-Y0,.2,STONE,bottom=False)
    # A step fills each gap between the raised planters.
    ends = [X0+.48]+[x+s*4.5 for x in PLANTERS for s in (-1,1)]+[31]
    for a,b in zip(ends[::2],ends[1::2]):
        m.box((a+b)/2,Y0+.26,LAWN,b-a,.52,.2,STONE,top="b4b7b6",bottom=False)
    for i,x in enumerate(PLANTERS):
        m.box(x,Y0-.35,LAWN,9,2.3,.78,STONE,top="a5a9a9",bottom=False)
        m.box(x,Y0-.35,LAWN+.78,8.5,1.8,.05,MULCH,bottom=False)
        if m.detail:
            for j,u in enumerate((-3.7,-1.5,.95,3.6)):
                shrub(m,x+u,Y0-.35+.25*(j%2),LAWN+.8,.5+.09*((i+j)%3),leaf(LEAVES[(i+j)%4]),5)
    # Planted strip behind the tree grove.
    m.box(44.55,5.1,LAWN,1.1,14,.35,STONE,top=MULCH,bottom=False)
    for i in range(9 if m.detail else 0):
        shrub(m,44.55,-1.1+1.55*i,LAWN+.33,.52+.06*(i%3),leaf(LEAVES[i%4]),5)


def ring_bench(m, x, y):
    """Faceted timber seat around a tree."""
    if not m.detail:
        outer,inner = circle(x,y,1.6,6),circle(x,y,.95,6)
        m.cap(outer,LAWN+.47,WOOD,[inner])
        return
    m.column(x,y,LAWN,.9,.035,MULCH,8)
    for r in (1.0,1.23,1.46):
        a,b = circle(x,y,r,6),circle(x,y,r+.18,6)
        for i in range(6):
            j = (i+1)%6
            m.quad((*a[i],LAWN+.47),(*b[i],LAWN+.47),(*b[j],LAWN+.47),(*a[j],LAWN+.47),WOOD)
    m.sides(circle(x,y,1.64,6),LAWN+.38,circle(x,y,1.64,6),LAWN+.47,WOOD)
    for px,py in circle(x,y,1.3,6):
        m.column(px,py,LAWN,.055,.42,DARK,4,cap=False)


def long_bench(m, x, y, w=9):
    if not m.detail:
        m.box(x,y,DECK+.36,w,.55,.1,WOOD,bottom=False)
        return
    for v in (-.2,0,.2):
        m.box(x,y+v,DECK+.4,w,.16,.08,WOOD,bottom=False)
    for i in range(5):
        m.box(x+(i-2)*w*.235,y,DECK,.09,.5,.4,DARK,top=False,bottom=False)


def picnic(m, x, y, turn):
    def at(u,v):
        return x+u*cos(turn)-v*sin(turn),y+u*sin(turn)+v*cos(turn)
    m.box(x,y,DECK+.7,2.3,.78,.08,WOOD,turn,bottom=False)
    for v in (-.72,.72):
        m.box(*at(0,v),DECK+.42,2.3,.3,.07,WOOD,turn,bottom=False)
    if m.detail:
        for u in (-.75,.75):
            m.box(*at(u,0),DECK+.34,.09,1.6,.08,DARK,turn,bottom=False)
            for s in (-1,1):
                m.beam((*at(u,s*.6),DECK),(*at(u,s*.25),DECK+.7),.045,DARK,3)


def river_end(m):
    """Curving beds, picnic tables and shade trees beyond the lawn."""
    beds = [[(-43.9,8.3),(-41.6,7.4),(-39.2,9.6),(-35.6,11.2),(-35.8,13),(-39.4,13.2),(-42.6,11.6)],
            [(-31,10),(-28.2,8.3),(-27.4,9.2),(-27.4,12.9),(-30.5,13)],
            [(-36.6,4.6),(-34.8,3.6),(-32.8,4.4),(-32.3,6),(-33.8,7.4),(-36,6.8)],
            [(-44.6,-5.6),(-43,-6.7),(-40.7,-5.9),(-39.6,-2.4),(-39.9,2),(-41.6,2.8),(-42.8,.6),(-44.4,-2)],
            [(-35.3,-4.8),(-31.5,-6),(-27.6,-5.7),(-29.6,-2.2),(-32.4,.3),(-34.6,-.6)]]
    for i,ring in enumerate(beds):
        m.prism(ring,DECK,DECK+.16,STONE,cap=MULCH)
        cx,cy = (sum(p[k] for p in ring)/len(ring) for k in (0,1))
        for j,(x,y) in enumerate(ring if m.detail else []):
            shrub(m,x+(cx-x)*.34,y+(cy-y)*.34,DECK+.13,.55+.13*((i+j)%3),leaf(LEAVES[(2*i+j)%4]),5)
    for x,y,a in ((-46.2,4.8,1.45),(-38.6,5.6,.7),(-30.6,3.2,1.2),(-37,-3.2,1.7),(-36.6,.9,.15),(-46.1,-8.6,1.6)):
        picnic(m,x,y,a)


def lamp(m, x, y, z, way, h=6.9):
    """Fluted post, a side arm toward the lawn and a bell-shaped shade."""
    n = 8 if m.detail else 4
    if m.detail:
        m.lathe(x,y,[(.3,z),(.3,z+.18),(.21,z+.3),(.18,z+1.3),(.1,z+1.45)],GREEN,8)
    m.column(x,y,z+(1.4 if m.detail else 0),.095 if m.detail else .13,h-(1.4 if m.detail else 0),GREEN,6 if m.detail else 4,.05)
    top = z+h-.85
    hx,hy = x+1.35*way[0],y+1.35*way[1]
    m.beam((x-.45*way[0],y-.45*way[1],top),(hx,hy,top),.05 if m.detail else .08,GREEN,4 if m.detail else 3)
    if m.detail:
        m.beam((x,y,top-.6),(x+.75*way[0],y+.75*way[1],top),.03,GREEN,3)
        m.lathe(hx,hy,[(.42,top-.42),(.33,top-.27),(.1,top-.12),(.07,top+.05)],GREEN,n)
        m.lathe(hx,hy,[(0,top-.66),(.17,top-.56),(.2,top-.4)],lit("fff0cb"),n)
    else:
        m.column(hx,hy,top-.55,.36,.42,lit("ffeac2"),4,.12,cap=GREEN)
    m.light(hx,hy,top-.55,12,"ffc987",True)


def railing(m, path):
    for a,b in zip(path,path[1:]):
        length,turn = hypot(b[0]-a[0],b[1]-a[1]),atan2(b[1]-a[1],b[0]-a[0])
        up = lambda p,h: (*p[:2],p[2]+h)
        m.beam(up(a,1.08),up(b,1.08),.06 if m.detail else .09,RAIL,4 if m.detail else 3)
        if m.detail:
            for h in (.25,.52,.79):
                m.wire(up(a,h),up(b,h),.025,RAIL)
        n = max(1,round(length/(2.45 if m.detail else 9)))
        for i in range(n):
            x,y,z = (p+(q-p)*i/n for p,q in zip(a,b))
            m.box(x,y,z,.11,.2,1.1,POST,turn,bottom=False)


def build(m):
    deck(m)
    lawn(m)
    river_end(m)
    i = .3
    railing(m,[(49.2,ys(49.2)+i,level(49.2)),(W2,ys(W2)+i,LAWN),(W1,ys(W1)+i,DECK),(-12.2,-13.17+i,DECK),
               (-33.2,-13.14+i,DECK),(W0+i,-13.8+i,DECK),(W0+i,16.31-i,DECK),(-33.65,16.18-i,DECK),
               (-7.55,16.28-i,DECK),(19.8,16.03-i,DECK),(W1,yn(W1)-i,DECK),(W2,yn(W2)-i,LAWN),(49.2,yn(49.2)-i,level(49.2))])
    for x in PLANTERS:
        long_bench(m,x-3.5,-10.7)
        lamp(m,x+.7,Y0-.8,LAWN+.8,(0,1),6.5)
        lamp(m,x+.7,Y1+.8,DECK,(0,-1))
    for x,y,way in ((-44.6,14.6,(0,-1)),(-30.8,14.6,(0,-1)),(-45.6,-10.8,(0,1)),(-29.4,-7.4,(0,1)),
                    (38.6,Y1+.8,(0,-1)),(38.6,Y0-.8,(0,1))):
        lamp(m,x,y,level(x),way)
    for x,y,h in TREES:
        ring_bench(m,x,y)
        m.tree(x,y,LAWN,h,"honeylocust")
    for x,y,h in GROVE:
        m.tree(x,y,DECK+.1,h)
    for x,h in STREET:
        m.tree(x,Y0-.35,LAWN+.8,h)
