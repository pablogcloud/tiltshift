"""Torre Hospital Ángeles Valle Oriente · San Pedro Garza García, Nuevo León."""
from art import glass, metal, rectangle, silvered, warm


PLACE = dict(
    name='Torre Hospital Ángeles Valle Oriente',
    at=[-100.32102617, 25.64446212],
    angle=-36.3,
    group='building',
    view=[2.71, 3.9, 68.78, 18.19, 55, 68],
    detail=87,
    replace=[[[-18.87, -15.88], [18.98, -15.88], [18.98, 15.84], [-18.87, 15.84]]],
    lot={'ground': [[-20.19, -17.27], [20.28, -17.27], [20.28, 17.24], [-20.19, 17.24]],
     'surface': 'plaza'},
)


FROST = "9fbfc2"
RIB = "c3d4d2"
WHITE = "e0e2de"
SCREEN = metal("7c8d96")
STEEL = metal("b9c1c1")
SHADOW = "354450"
DARK = glass("274657")
ENTRY = glass("3d6167")
BLUE = silvered("879fac")
PEARL = silvered("9caeb9")
HONEY = warm("869da6")
COPPER = "865a49"


def threshold(m):
    # Clear the short drop-off beneath the projecting clinic levels.
    foot = [(-17.86,-13.81),(-11.72,-13.81),(-11.72,-12.28),
            (7.6,-12.28),(7.6,-13.28),(16.68,-13.28),
            (16.68,14.7),(-17.86,14.7)]
    m.prism(foot,0,5.88,ENTRY,False)
    for j,w in enumerate(m.walls(foot)):
        length = w.length
        if j in (0,1,3,4,5):
            w.panel(length/2,0,length,5.68,COPPER,.084)
            if m.detail:
                w.row(max(1,int(length/.8)),.05,5.47,.11,"6a493e",out=.116)
            if j == 5:
                w.box(length*.68,.25,5.38,.33,3.08,SHADOW,.2)
                if m.detail:
                    w.row(14,.38,2.78,.24,SCREEN,(length-5.04)/2,.39)
        elif j == 2:
            w.row(8,.12,4.12,2.19,lambda b: HONEY if b in (2,4,5) else DARK,.44,.15)
            w.box(length*.5,4.39,length+.5,4.0,.38,SCREEN,2.3)
            if m.detail:
                for k in range(7):
                    w.box(length*(k+1)/8,0,.21,.24,4.46,SCREEN,.24)
        elif m.detail:
            w.row(12,.45,4.76,length/12*.85,DARK,.15,.12)
    for x,y in ((-17.63,-14.06),(-11.85,-14.06),(7.6,-14.06),(16.82,-14.06),
                (-17.63,14.6),(16.82,14.6)):
        m.box(x,y,0,.74,.74,5.88,"bdc6c2")
    m.box(-2,-16.41,4.36,19.53,.25,.47,COPPER)
    m.light(-2,-15.72,3.56,8.2,"ffd6a4")


def clinics(m):
    # The podium has its own vertical module and three broad glass bands.
    border = rectangle(.08,0,37.59,31.46)
    m.prism(border,5.8,21.25,FROST,WHITE,bottom=True)
    for j,w in enumerate(m.walls(border)):
        length = w.length
        units = 13 if j%2 == 0 else 11
        stride = length/units
        for floor in range(3):
            z = 6.78+4.54*floor
            for k in range(units):
                occupied = (5*k+13*j+2*floor)%17 == 5
                tone = HONEY if occupied else (DARK if k%3 else ENTRY)
                width = stride*(.57 if (k+j)%4 != 3 else .84)
                w.panel((k+.49)*stride,z,width,4.12,tone,.123)
                if m.detail:
                    w.panel((k+.45)*stride,z,.085,4.14,SCREEN,.17)
            if m.detail:
                w.panel(length*.5,z+4.12,length,.18,RIB,.15)
        for n in range(1,units,4):
            w.box(n*stride,6.63,.34,.28,13.41,RIB,.19)
        w.box(length*.5,5.69,length+.87,.61,1.08,WHITE,.23)
        w.box(length*.5,20.05,length+.87,.61,1.22,WHITE,.23)


def undercroft(m):
    # The dark open transfer level makes the long mirror appear detached.
    m.box(0,0,21.24,29.9,24.3,4.36,SHADOW)
    for wall in m.walls(rectangle(0,0,33.3,26.65)):
        span = wall.length
        for k in range(7):
            wall.box(k*span/7,21.19,.54,.47,4.49,"58646a")
        if m.detail:
            wall.panel(span*.5,21.24,span,.97,DARK,.52)
            wall.box(span*.5,22.24,span,.12,.12,STEEL,.53)
            for k in range(13):
                wall.box(k*span/13,21.25,.09,.09,1.02,STEEL,.5)


def mirror_wall(m):
    z = 25.47
    top = 125.12
    pitch = (top-z)/24
    plate = rectangle(0,.05,34.85,28.14)
    m.cap(plate,top,"7c8585")
    m.cap(plate[::-1],z,SHADOW)
    for j,w in enumerate(m.walls(plate)):
        span = w.length
        count = 20 if j%2 == 0 else 16
        dx = span/count
        for i in range(count):
            # Silver returns alternate with slightly cooler north panels.
            pane = PEARL if (i+2*j)%5 in (1,3) else BLUE
            w.panel((i+.5)*dx,z,dx,top-z,pane,0)
            if m.detail:
                w.box(dx*i,z,.096,.185,top-z,STEEL,.15)
            elif i%2 == 0:
                w.panel(dx*i,z,.16,top-z,STEEL,.14)
            for k in range(22):
                if (11*k*k+17*i+7*j+3*k*i)%89 in (2,9,10,37):
                    w.panel((i+.5)*dx,z+pitch*k+.47,dx*.82,2.99,HONEY,.166)
        for k in range(24):
            if m.detail:
                w.panel(span*.5,z+k*pitch,span,.162,SCREEN,.16)
                w.panel(span*.5,z+k*pitch+.163,span,.096,RIB,.16)
            elif k%2 == 0:
                w.panel(span*.5,z+k*pitch,span,.24,SCREEN,.2)
        w.box(span*.5,z-.23,span+.59,.47,.43,SHADOW,.18)
        w.box(span*.5,top-.24,span+.52,.45,.26,STEEL,.16)


def canopy(m):
    # An open perimeter of paired steel arms holds the overhanging deck.
    m.box(0,1.34,125.11,20.47,14.32,3.56,SHADOW)
    for j,w in enumerate(m.walls(rectangle(0,0,31.9,24.49))):
        cols = 5 if j%2 == 0 else 4
        step = w.length/cols
        for k in range(cols):
            x = (k+.5)*step
            fork = w.pt(x,126.76)
            if m.detail:
                m.beam(w.pt(x,125.11),fork,.23,WHITE,5)
                for s in (-1,1):
                    m.beam(fork,w.pt(x+s*2.13,129.28,.87),.175,WHITE,5)
                if k%2 == 0:
                    m.wire(w.pt(k*step,125.22),w.pt(k*step+step,129.22),.079,STEEL)
                    m.wire(w.pt(k*step,129.22),w.pt(k*step+step,125.22),.079,STEEL)
            else:
                w.box(x,125.11,.52,.42,4.3,WHITE)
        w.box(w.length/2,129.04,w.length+.92,.82,.52,STEEL,.59)
    deck = rectangle(0,.06,37.56,30.45)
    m.prism(deck,129.44,129.99,STEEL,"a9b1ad",bottom=True)
    for w in m.walls(deck):
        span = w.length
        if m.detail:
            for k in range(19):
                m.wire(w.pt(span*k/19,129.88),w.pt(span*k/19,131,.52),.05,STEEL)
            m.wire(w.pt(0,130.48,.29),w.pt(span,130.48,.29),.045,STEEL)
        w.box(span*.5,130.88,span+.94,.12,.12,STEEL,.5)
    for x,y in ((-18,-14.6),(18,-14.6),(-18,14.6),(18,14.6)):
        m.light(x,y,130.58,.93,"ff7d66",True)
    if m.detail:
        for delta in (-10.44,0,10.44):
            m.box(delta,0,129.99,.056,30.42,.03,"8d9997",bottom=False)


def build(m):
    threshold(m)
    clinics(m)
    undercroft(m)
    mirror_wall(m)
    canopy(m)
