"""Pier 64, Hudson River Park. A sloping passive pier in line with West 24th
Street: two lawns split by a diagonal path, oak rows, a crab apple walk and a
paved overlook at the river end.

Local x runs along the pier toward the shore, y toward its north side. Survey
elevations (NAVD88) are lowered by one constant to meet the map's flatter shore.
"""
from math import atan2, cos, hypot, pi, sin
from art import lit, metal, pavers

DROP = .6                   # survey elevation minus model height
STONE = pavers("cdc7bc")
CROSS = pavers("c2bbb0")
CURB = "d9d5cb"
WALL = "a9a398"
LAWN = "86b45c"
FASCIA = "a7a297"
TIMBER = "747660"
PILE = "5d5b4e"
UNDER = "3f474a"
STEEL = metal("b4b9b8")
POST = metal("a39b8c")
TEAL = metal("7fa39d")
MAST = metal("59615f")
SLAT = "9c7a5c"

# Pier deck corners: river end south, shore south, shore north, river end north.
SW, SE, NE, NW = (-74.2,-2.8), (77.2,-2.8), (70.2,27.6), (-80.9,28.5)

PLACE = dict(name="Pier 64", at=[-74.009885,40.750737], angle=-28.8, group="park",
             anchor=[-20,13,9], view=[4,12,3,17.95,56,62], detail=90,
             area=[SW,SE,(104,-1),(106,11),(100,23),NE,NW],
             replace=[[(55.2,4.9),(52.1,23.9),(37.9,15)]],   # BIN 1012254, a zero-height placeholder
             clear=[[(-83,-5),(106,-5),(108,12),(101,24.2),(70.5,29.5),(-83,30.5)]],
             pierCut=[[(-75,-4.5),(77.6,-4.5),(70.6,29.5),(-82.5,29.5)]])

# Lidar ground medians in centimetres, every 8 m from x=-78 to 106.
ROWS = (23.5,20,16,12,8,4,0)
GROUND = (
 (492,475,536,528,523,504,476,455,441,423,398,318,316,360,336,334,315,298,280,261,245,166,185,198),
 (491,477,520,544,551,527,505,478,449,428,405,338,334,372,368,372,371,361,337,297,275,259,185,195),
 (492,479,495,550,573,548,522,491,467,447,420,378,348,361,368,374,373,359,331,300,221,196,182,194),
 (482,482,471,527,568,552,528,506,478,461,435,411,353,313,344,347,336,324,290,226,212,199,185,195),
 (482,482,469,461,509,500,500,475,463,446,434,416,374,300,304,286,262,250,236,225,216,278,279,200),
 (481,481,465,448,438,423,420,398,387,368,354,346,327,288,278,263,260,249,294,285,291,300,260,205),
 (478,478,460,444,428,410,395,379,363,346,328,311,296,283,266,251,263,250,233,228,212,205,206,212))

# Lawn outlines as stations: x, south edge, north edge.
WEST = [(-70,22.4,23.1),(-67,18.4,24.3),(-61,12.2,24.3),(-54,7.4,24.3),(-46,4.6,24.3),
        (-38,3.5,24.3),(-28,3.1,24.3),(-18,3,24.3),(-8,3,24.3),(0,3,24.3),(6.9,2.9,23.6),
        (15,2.8,16),(20,2.8,12),(24,3.4,9),(26,5,7.3)]
EAST = [(13.7,22.8,23.6),(16,19.6,24.3),(20,14.7,24.3),(25,9.2,24.3),(31,6.4,24.3),
        (38.5,6,24.3),(46,7.1,24.3),(56,8.8,24.3),(66,10.8,24.3),(76,13,24),(88,15.6,23.6),
        (98,18.1,22.8),(101,20,21.6)]
SOUTH = [(44,.1,.7),(50,-.7,2.6),(60,-1,4.7),(70,-1,6.7),(78,-1,8.2),(88,-1,10.2),
         (98,-.8,12),(103,.3,12.4),(106,3,10.8)]

# Lidar crown tops: x, y, height. The two rows of oaks, then the crab apples.
OAKS = [(-66.8,24.4,6.8),(-59.8,22.8,9.5),(-51.5,23,9.4),(-45.2,23.2,10.4),(-34.8,22.8,8.8),
        (-27.2,22.8,8.8),(-17.8,19,9.5),(-15.2,23.2,9.4),(-5.2,20.4,8.8),(1.8,22,8.7),
        (20.2,21,10.2),(26.8,23.4,10),(37.8,22.2,11.1),(48.2,22.8,12),(55,20,10.6),(61.8,21.8,11.4),
        (-41.8,10.5,8.6),(-37.8,6.2,8.9),(-29.8,5.4,9.5),(-21.2,6.8,8.6),(-9.8,5.4,9.7),
        (1.8,8.2,9.5),(10.2,5.8,9.9),(15.5,6.5,9),(20.8,4.4,9.6)]
APPLES = [(48.8,8.8,5.5),(53.8,9.8,5.2),(58.8,10.8,5.4),(63.4,11.8,5.4),(67.8,12.8,5.7),
          (72.8,13.8,5),(77.2,14.8,5.1),(82.2,15.8,5.9),(86.8,16.8,5.5),(91.2,18.2,5.6),(97.2,20.6,5.8),
          (50.2,1.2,4.2),(55.2,2.2,4.6),(59.8,3.2,4),(64.2,4.2,4.6),(69.8,5.6,4.9),(74.8,6.4,5.6),
          (79.2,7.2,5.5),(84.2,8.2,5.7),(87.8,8.8,5.3),(93.8,9.8,4.6),(98.2,11,5.2)]
# Slim poles found in the lidar, then five more that continue the spacing.
MASTS = [(-71.8,6.9),(-68.1,2),(-62.1,8.3),(-58.8,3.7),(-53.3,1.8),(-46.1,1.2),(29.8,.3),
         (36,4.4),(44.7,4.4),(57.8,-.9),(70.2,-.8),(58.8,7.2),(71,9.5),(82.8,11.8),
         (-34,.9),(-21,.9),(-8,.9),(5,.9),(17.5,.9)]


def deck(x):
    """Height of the evenly sloping walks."""
    return max(1.92,min(4.83,4.83-.0203*(x+70)))-DROP


def ground(x, y):
    u = max(0,min(22.999,(x+78)/8))
    i,t = int(u),u%1
    row = [r[i]+(r[i+1]-r[i])*t for r in GROUND]
    if y>=ROWS[0]: z = row[0]
    elif y<=0: z = row[-1]
    else:
        j = next(j for j in range(6) if ROWS[j+1]<=y)
        z = row[j+1]+(row[j]-row[j+1])*(y-ROWS[j+1])/(ROWS[j]-ROWS[j+1])
    return max(z/100-DROP,deck(x))


def turf(x, y):
    return max(ground(x,y),deck(x)+.1)+.06


def lawn(m, stations, wall):
    n = 6 if m.detail else 3
    def line(s):
        x,a,b = s
        return [(x,a+(b-a)*i/n,turf(x,a+(b-a)*i/n)) for i in range(n+1)]
    rows = [line(s) for s in stations]
    for p,q in zip(rows,rows[1:]):
        for i in range(n):
            m.quad(p[i],q[i],q[i+1],p[i+1],LAWN)
    south,north = [r[0] for r in rows],[r[-1] for r in rows]
    rim = south+north[::-1]
    for k,(p,q) in enumerate(zip(rim,rim[1:]+rim[:1])):
        base = [min(deck(p[0])-.1,p[2]-.2),min(deck(q[0])-.1,q[2]-.2)]
        m.quad((p[0],p[1],base[0]),(q[0],q[1],base[1]),q,p,CURB if k<len(south) else wall)
    if m.detail:
        # Granite curb around the grass.
        for p,q in zip(rim,rim[1:]+rim[:1]):
            m.beam((*p[:2],p[2]+.01),(*q[:2],q[2]+.01),.13,CURB,4)


def end(y):
    """x at the skewed river end and at the shore, for a given y."""
    t = (y+2.8)/31
    return SW[0]+(NW[0]-SW[0])*t, SE[0]+(NE[0]-SE[0])*t


def structure(m):
    xs = [None,-70,73.4,None]
    def edge(i, south):
        x = xs[i]
        if x is None: x = (SW if south else NW)[0] if i==0 else (SE if south else NE)[0]
        if i==2 and not south: x = 66.5
        y = -2.8 if south else 28.5 if x<60 else 27.6
        return x,y
    for i in range(3):
        a,b,c,d = edge(i,1),edge(i+1,1),edge(i+1,0),edge(i,0)
        m.quad(*[(*p,deck(p[0])) for p in (a,b,c,d)],STONE)
        m.quad(*[(*p,deck(p[0])-.95) for p in (d,c,b,a)],UNDER)
        for p,q in ((a,b),(c,d)):
            m.quad((*p,deck(p[0])-.95),(*q,deck(q[0])-.95),(*q,deck(q[0])),(*p,deck(p[0])),FASCIA)
    top = deck(-80)
    m.quad((*NW,top-.95),(*SW,top-.95),(*SW,top),(*NW,top),FASCIA)
    # Ease the shore end down to the map's promenade.
    a,b = deck(77),deck(70)
    m.quad((*SE,a),(SE[0]+2.4,-2.6,a-.5),(NE[0]+2.4,27.4,b-.5),(*NE,b),STONE)
    # Edge piles and the timber fender that wraps the three water sides.
    step = 4.6 if m.detail else 13.8
    for i in range(int(148/step)+1):
        x = -72.5+i*step
        for y in (-2.1,27.7):
            if y>0 and x>68: continue
            m.column(x,y,-1.4,.3,deck(x)+.6,PILE,6 if m.detail else 4,cap=False)
        if m.detail:
            m.box(x,-1.7,deck(x)-1.4,.6,1.9,.5,FASCIA)
    for i in range(6 if m.detail else 3):
        y = 1+(5 if m.detail else 12)*i
        m.column(end(y)[0]+.7,y,-1.4,.3,top+.6,PILE,6 if m.detail else 4,cap=False)
    sides = [((-74.4,-3.02),(77,-3.02)),((70,27.95),(-60,28.72)),((-60,28.72),(-81.1,28.72)),((-81.12,28.6),(-74.42,-2.9))]
    for p,q in sides:
        length = hypot(q[0]-p[0],q[1]-p[1]); turn = atan2(q[1]-p[1],q[0]-p[0])
        for d in ((.55,1.25) if m.detail else (.9,)):
            m.beam((*p,deck(p[0])-d),(*q,deck(q[0])-d),.17 if m.detail else .3,TIMBER,4)
        if m.detail:
            for i in range(int(length/3.1)+1):
                t = min(1,i*3.1/length)
                x,y = p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t
                m.box(x+.12*sin(turn),y-.12*cos(turn),-.9,.32,.32,deck(x)+.72,TIMBER,turn)


def crossing(m):
    """The diagonal path over the saddle between the lawns."""
    west = [(7.3,24.4),(15.2,16.2),(20.2,12.2),(24.2,9.2),(26.2,7.3)]
    east = [(13.6,23.6),(19.8,14.8),(24.8,9.2),(28,7.7),(31,6.3)]
    for a,b,c,d in zip(west,east,east[1:],west[1:]):
        m.quad(*[(*p,max(ground(*p),deck(p[0]))+.05) for p in (a,d,c,b)],CROSS)


def railing(m):
    paths = [[(77,-2.55),(-70,-2.55),(-73.95,-2.55),(-80.55,28.2),(-70,28.2),(-20,28.2),(69.8,27.35)]]
    for path in paths:
        for p,q in zip(path,path[1:]):
            a,b = deck(p[0]),deck(q[0])
            m.beam((*p,a+1.08),(*q,b+1.08),.06 if m.detail else .1,STEEL,5 if m.detail else 3)
            if m.detail:
                for h in (.3,.55,.8):
                    m.wire((*p,a+h),(*q,b+h),.02,STEEL)
            n = max(1,round(hypot(q[0]-p[0],q[1]-p[1])/(2.6 if m.detail else 10)))
            turn = atan2(q[1]-p[1],q[0]-p[0])
            for i in range(n):
                x,y = p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n
                m.box(x,y,deck(x),.13,.2,1.04,POST,turn,bottom=False)


def arm_lamp(m, x, y):
    """Park lamp: a square plinth, tapered pole and one bracket over the walk."""
    z = deck(x)
    if m.detail:
        m.box(x,y,z,.42,.42,1.1,TEAL,bottom=False)
    m.column(x,y,z,.13,6.9,TEAL,6 if m.detail else 4,.05)
    m.beam((x,y-.5,z+6),(x,y+1.55,z+6.15),.06,TEAL,4)
    if m.detail:
        m.beam((x,y,z+5.3),(x,y+.8,z+6.05),.045,TEAL,4)
        m.lathe(x,y+1.5,[(.42,z+5.72),(.16,z+5.95),(.07,z+6.15)],TEAL,8)
        m.lathe(x,y+1.5,[(.05,z+5.42),(.2,z+5.6),(.2,z+5.73)],lit("ffe6b8"),7)
    else:
        m.column(x,y+1.5,z+5.6,.3,.3,lit("ffe6b8"),4,cap=TEAL)
    m.light(x,y+1.5,z+5.5,10,"ffc987",True)


def mast(m, x, y):
    z = max(ground(x,y),deck(x))
    m.column(x,y,z,.08,6.05,MAST,6 if m.detail else 3,.06,cap=False)
    m.column(x,y,z+6.05,.1,.45,lit("ffe6b8"),6 if m.detail else 4,cap=MAST)
    m.light(x,y,z+6.1,9,"ffc987",True)


def bench(m, x, y, turn):
    z = deck(x)
    def at(u,v): return x+u*cos(turn)-v*sin(turn), y+u*sin(turn)+v*cos(turn)
    if not m.detail:
        m.box(x,y,z+.3,2.3,.5,.16,SLAT,turn,bottom=False)
        return
    for u in (-1.05,0,1.05):
        m.box(*at(u,.08),z,.1,.56,.42,CURB,turn,bottom=False)
        m.box(*at(u,.32),z+.42,.1,.1,.45,CURB,turn,bottom=False)
    m.box(*at(0,-.02),z+.42,2.3,.44,.06,SLAT,turn)
    m.box(*at(0,.25),z+.6,2.3,.05,.26,SLAT,turn)


def benches(m):
    # Benches back onto the grass and face the river.
    for a,b in zip(WEST[2:11],WEST[3:12]):
        turn = atan2(b[1]-a[1],b[0]-a[0])
        for t in (.3,.7):
            x,y = a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t
            bench(m,x+.75*sin(turn),y-.75*cos(turn),turn)


def build(m):
    structure(m)
    for stations in (WEST,EAST,SOUTH):
        lawn(m,stations,WALL)
    crossing(m)
    railing(m)
    benches(m)
    for i in range(7):
        x = -67+21.3*i
        arm_lamp(m,x,24.75)
    for x,y in MASTS:
        mast(m,x,y)
    for x,y,h in OAKS:
        m.tree(x,y,turf(x,y)-.05,h,"oak")
    for x,y,h in APPLES:
        m.tree(x,y,turf(x,y)-.05,h,"crabapple")
