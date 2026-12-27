"""Pier 9A, Brooklyn Marine Terminal. A bare, out-of-service finger pier: one
broad concrete deck on timber piles, a landward crane rail with no cranes left
on it, and four tall light masts down the middle.

Local x runs from the river (-) to Columbia Street (+), y toward Pier 8.
Heights follow the lidar survey, in metres above the harbor datum.
"""
from math import cos, pi, sin
from art import lit, metal

WEST, EAST, SOUTH, NORTH = -98.1, 115.4, -44.6, 52.8
CHAMFER = 4.2
# Deck height across the pier: it sheds water from a low crown.
CROWN = [(-44.6,2.65),(-40.4,2.68),(-25,2.81),(-10,2.95),(5,3.05),(20.9,2.90),(22.3,2.89),
         (34,2.76),(46,2.65),(47.7,2.63),(48.1,2.63),(48.6,2.62),(52.8,2.60)]
MASTS = [-67.6,-18.3,30.3,78.5]
MAST_Y, MAST_TOP = -9.7, 22.4
LAND = 1.0             # the map's yard, flatter and lower than the surveyed 2.1 m

OUTLINE = [(WEST,SOUTH+CHAMFER),(WEST+CHAMFER,SOUTH),(EAST,SOUTH),(EAST,-13),(133.4,-13),
           (133.4,17.5),(138.3,17.5),(138.3,NORTH),(WEST+CHAMFER,NORTH),(WEST,NORTH-CHAMFER)]

PLACE = dict(name="Pier 9A", at=[-74.0055,40.6889], angle=-20.2, group="attraction",
             anchor=[0,0,6], view=[-4,2,3,17.55,57,-52], detail=70, area=OUTLINE,
             # The survey's hand-drawn placeholder block, which stands on open deck.
             replace=[[(-101,53.7),(112.3,61.4),(116.3,-44.5),(-97,-52.2)]],
             clear=[OUTLINE],
             pierCut=[[(WEST-1,SOUTH-1),(EAST+.6,SOUTH-1),(EAST+.6,NORTH+1.2),(WEST-1,NORTH+1.2)],
                      [(EAST+.5,-13.6),(139.2,-13.6),(139.2,NORTH+1.2),(EAST+.5,NORTH+1.2)]])

SLAB = ("cbbdaa","c9bba7","cec0ad","c6b8a5")
EDGE = "b3a797"        # weathered strip along the river end
ASPHALT, WORN = "7d7f80", "96948f"
TRENCH, RAIL = "8b8f86", "6c6660"
CURB = "d9d2c4"
PILE, DEEP, WALE = "5d5148", "3b3f40", "74675a"
YELLOW = "e0b63c"
STEEL = metal("a7aaa7")
BLOCK = "d6d0c4"


def level(y):
    for (a,p),(b,q) in zip(CROWN,CROWN[1:]):
        if y <= b:
            return p+(q-p)*(y-a)/(b-a)
    return CROWN[-1][1]


def tone(i, j, x, y, fine):
    """Every patch of deck is one face, so nothing is laid on top of it."""
    if 20.9 < y < 22.3 and x > -72:
        return TRENCH
    if 47.7 < y < 48.1:
        return RAIL
    if -57 < x < 0 and 34 < y < 46:
        return ASPHALT if x < -28 or y < 46 else SLAB[0]
    if x > 88 and -25 < y < 20.9:
        return ASPHALT if x > 101 or y > -10 else WORN
    if x < WEST+CHAMFER or y > 48.6:
        return EDGE
    if not fine:
        return SLAB[0]
    if (i,j) in ((6,1),(16,1),(17,6)):
        return WORN
    return SLAB[(i*7+j*5+i*j)%4]


def deck(m):
    xs = [WEST,WEST+CHAMFER,-72,-57,-42.5,-28,-14,0,14,28,42,56,72,88,101,EAST]
    if m.detail:
        # Slab joints split the wider bays.
        xs = sorted(xs+[-83,-49.7,-35,-21,-7,7,21,35,49,64,80])
    for j,((y0,z0),(y1,z1)) in enumerate(zip(CROWN,CROWN[1:])):
        start = 0
        paints = [tone(i,j,(a+b)/2,(y0+y1)/2,m.detail) for i,(a,b) in enumerate(zip(xs,xs[1:]))]
        for i in range(1,len(paints)+1):
            if i < len(paints) and paints[i] == paints[start]:
                continue
            a,b,paint = xs[start],xs[i],paints[start]
            if start == 0 and j in (0,len(CROWN)-2):
                # Clipped river corners.
                c = xs[1]
                if j == 0:
                    m.tri((a,y1,z1),(c,y0,z0),(c,y1,z1),paint)
                else:
                    m.tri((a,y0,z0),(c,y0,z0),(c,y1,z1),paint)
                a = c
            if b > a:
                m.quad((a,y0,z0),(b,y0,z0),(b,y1,z1),(a,y1,z1),paint)
            start = i
    # The root of the pier eases down onto the upland yard.
    ys = [(-13,133.4),(5,133.4),(17.5,133.4),(17.5,138.3),(34,138.3),(NORTH,138.3)]
    for (a,xa),(b,xb) in zip(ys,ys[1:]):
        if a == b:
            continue
        paint = WORN if b > 30 else ASPHALT
        m.quad((EAST,a,level(a)),(xa,a,LAND),(xb,b,LAND),(EAST,b,level(b)),paint)
    foot = [(SOUTH,122),(-25,122),(-13,122)]
    for (a,xa),(b,xb) in zip(foot,foot[1:]):
        m.quad((EAST,a,level(a)),(xa,a,LAND),(xb,b,LAND),(EAST,b,level(b)),SLAB[0])
    m.tri((EAST,SOUTH,LAND-.4),(122,SOUTH,LAND),(EAST,SOUTH,level(SOUTH)),EDGE)
    # Side cheeks where one ramp runs farther inland than the next.
    m.tri((EAST,-13,level(-13)),(122,-13,LAND),(133.4,-13,LAND),EDGE)
    m.tri((EAST,17.5,level(17.5)),(133.4,17.5,LAND),(138.3,17.5,LAND),EDGE)
    # Skirts close the small gap below the ramps.
    rim = [(122,SOUTH),(122,-13),(133.4,-13),(133.4,17.5),(138.3,17.5),(138.3,NORTH)]
    for a,b in zip(rim,rim[1:]):
        m.quad((*a,.4),(*b,.4),(*b,LAND),(*a,LAND),EDGE)
    m.quad((138.3,NORTH,-1),(EAST,NORTH,-1),(EAST,NORTH,2.6),(138.3,NORTH,LAND),EDGE)


# River edge, counterclockwise from the inland end of the Pier 8 side.
RIVER = [(EAST,NORTH),(WEST+CHAMFER,NORTH),(WEST,NORTH-CHAMFER),(WEST,SOUTH+CHAMFER),
         (WEST+CHAMFER,SOUTH),(EAST,SOUTH)]
# The lip along the river end climbs over the crown.
LIP = RIVER[:3]+[(WEST,y) for y in (34,21.6,5,-10,-25)]+RIVER[3:]


def walk(a, b, step, inset=0):
    """Evenly spaced points from a to b, moved toward the deck by inset."""
    length = ((b[0]-a[0])**2+(b[1]-a[1])**2)**.5
    ux,uy = (b[0]-a[0])/length,(b[1]-a[1])/length
    n = max(1,round(length/step))
    for i in range(n):
        t = (i+.5)*length/n
        yield a[0]+ux*t-uy*inset, a[1]+uy*t+ux*inset


def edge(m):
    def at(p, d):
        """Move a corner of the outline d metres inward."""
        return (p[0] if p[0] == EAST else p[0]*(1-d/98.1),
                p[1]-d*(p[1]-4.1)/48.7)
    for a,b in zip(LIP,LIP[1:]):
        za,zb = level(a[1]),level(b[1])
        # The deck edge, then the shadowed bents behind the fender piles.
        m.quad((*a,za-1),(*b,zb-1),(*b,zb),(*a,za),EDGE)
        c,d = at(a,1.1),at(b,1.1)
        m.quad((*c,-1.2),(*d,-1.2),(*d,zb-1),(*c,za-1),DEEP)
        m.quad((*c,za-1),(*d,zb-1),(*b,zb-1),(*a,za-1),DEEP)
        # Low concrete string-piece at the lip.
        c,d = at(a,.5),at(b,.5)
        m.quad((*a,za),(*b,zb),(*b,zb+.32),(*a,za+.32),CURB)
        m.quad((*a,za+.32),(*b,zb+.32),(*d,zb+.32),(*c,za+.32),CURB)
        m.quad((*d,zb),(*c,za),(*c,za+.32),(*d,zb+.32),CURB)
    for a,b in zip(RIVER,RIVER[1:]):
        for x,y in walk(a,b,3.2 if m.detail else 12.8,-.12):
            r = .21 if m.detail else .34
            m.column(x,y,-1.2,r,level(min(max(y,SOUTH),NORTH))+1.05,PILE,5 if m.detail else 4)
        if m.detail:
            m.beam((*at(a,-.35),1.15),(*at(b,-.35),1.15),.17,WALE,4)
        for x,y in walk(a,b,17.5,1.15):
            if abs(b[0]-a[0]) < 5 and abs(b[1]-a[1]) < 5:
                continue
            z = level(y)
            if m.detail:
                m.column(x,y,z,.42,.1,RAIL,7)
                m.column(x,y,z+.1,.24,.5,YELLOW,7,.2,cap=False)
                m.column(x,y,z+.6,.38,.2,YELLOW,7)
            else:
                m.column(x,y,z,.45,.8,YELLOW,4)


def mast(m, x):
    y,z = MAST_Y,level(MAST_Y)
    # Loose concrete blocks guard the foot of each pole.
    if m.detail:
        for i in range(4):
            a = pi/4+i*pi/2
            m.box(x+1.55*cos(a),y+1.55*sin(a),z,1.9,.75,.85,BLOCK,a+pi/2,bottom=False)
        m.column(x,y,z,.62,.9,BLOCK,8)
    else:
        m.box(x,y,z,3.2,3.2,.85,BLOCK,bottom=False)
    m.column(x,y,z+.8,.3,MAST_TOP-z-1.3,STEEL,8 if m.detail else 4,.16,cap=False)
    m.column(x,y,MAST_TOP-.5,.34,.5,STEEL,6 if m.detail else 4)
    n = 8 if m.detail else 4
    for i in range(n):
        a = i*2*pi/n
        c,s = cos(a),sin(a)
        if m.detail:
            m.beam((x+.2*c,y+.2*s,MAST_TOP-.3),(x+1.9*c,y+1.9*s,MAST_TOP-.12),.06,STEEL,4)
        w = .95 if m.detail else 2
        m.box(x+(2.2 if m.detail else 1.4)*c,y+(2.2 if m.detail else 1.4)*s,MAST_TOP-.26,w,.46,.2,STEEL,a,bottom=False)
        m.quad(*[(x+(u*c-v*s),y+(u*s+v*c),MAST_TOP-.27) for u,v in
                 ((1.8,.18),(2.6,.18),(2.6,-.18),(1.8,-.18))],lit("ffe3b5"))
    m.light(x,y,z+3.2,17,"ffc98d")


def build(m):
    deck(m)
    edge(m)
    for x in MASTS:
        mast(m,x)
