"""DANA · San Pedro Garza García, Nuevo León."""
from art import glass, glow, metal, rectangle, silvered, warm, water


PLACE = dict(
    name='DANA',
    at=[-100.35533363, 25.64879163],
    angle=2.9,
    group='building',
    view=[0.35, 0.23, 42.08, 18.63, 54, -29],
    detail=89,
    replace=[[[-18.4, -17.85], [24.7, -17.85], [25.62, 12.2], [24.6, 18.5], [7.7, 19.6],
      [-13.2, 21.42], [-24.41, 20.97], [-23.4, 5.43]]],
    lot={'ground': [[-19.75, -19.36], [26.07, -19.36], [27.17, 12.31], [25.96, 19.91],
                [7.77, 21.17], [-13.22, 23.02], [-26.11, 22.52], [-24.95, 5.19]],
     'surface': 'plaza'},
    anchor=[0, -4, 88.81],
)


INK = "29292f"
CHARCOAL = metal("49494f")
MULLION = "242832"
METAL = metal("73787d")
PALE = "b1aca4"
BOARD = "ac9181"
DECK = "a18e83"
EARTH = "786351"
WHITE = "ece9de"
SHRUB = "6c8b55"
SHOP = glass("334448")
LOBBY = warm("665853")
WINDOW = warm("485365")
CLOUD = silvered("6c7a87")
DUSK = silvered("424e61")
DEEP = glass("303743")
BRIDGE = glow("91684d")
ROOF = "696f71"
WATER = water("538c9e")
PATIO = 10.88
PILOTIS = 16.68


def galleries(m):
    plaza = PLACE["replace"][0]
    m.prism(plaza,0,PATIO,SHOP,DECK)
    for j,w in enumerate(m.walls(plaza)):
        length = w.length
        n = max(1,round(length/5.32))
        step = length/n
        w.box(length/2,4.12,length,.58,1.18,CHARCOAL,.2)
        w.box(length/2,9.85,length,.57,1.07,INK,.16,top=PALE)
        for k in range(n):
            x = k*step
            w.box(x,.03,.44,.55,10.66,INK,.21)
            if m.detail:
                for i in (1,2):
                    w.panel(x+step*i/3,.18,.13,9.98,CHARCOAL,.12)
                if (k+3*j)%4 == 1:
                    w.panel(x+step*.5,.31,step-.74,3.31,LOBBY,.14)
                if j in (0,1,3,6):
                    w.box(x+step*.5,3.66,step-.08,.98,.29,CHARCOAL,.47)
        if j in (0,1,6):
            w.box(length/2,PATIO-.08,length,.96,.53,EARTH,-.5,top=SHRUB)
    # Door at the passage off Boulevard Sofía, outside the retail rhythm.
    w = m.walls(plaza)[0]
    w.box(15.44,.01,6,.72,3.79,INK,.34)
    for x in (14.3,16.58):
        w.box(x,.04,2.03,.25,3.47,LOBBY,.81)
    w.box(15.44,3.74,7.11,1.45,.38,CHARCOAL,.67,top=METAL)
    m.light(*w.pt(15.44,3.09,.98),4.52)
    if m.detail:
        for x in (2.41,8.26,22.61,35.27):
            w.box(x,.04,2.66,.91,.53,EARTH,.84,top=SHRUB)
            m.tree(*w.pt(x,.56,.77),3.74)


def terrace(m):
    # N3 is common to the residential tower. The pool runs along the east edge.
    m.box(19.23,.61,PATIO,10.09,32.23,.08,BOARD)
    m.box(21.2,.34,PATIO+.08,5.65,28.58,.17,PALE,top=WATER)
    m.box(24.22,.34,PATIO+.06,.12,29.64,1.07,glass("7e9599"))
    m.box(24.22,.34,PATIO+1.13,.16,29.64,.09,CHARCOAL)
    for i in range(3):
        m.box(-18.62,1.31+i*6.57,PATIO+.01,3.42,5.64,.58,EARTH,top=SHRUB)
    if m.detail:
        for y in (-11,-8,-5,4.7,7.7,10.7):
            m.box(16.77,y,PATIO+.09,2.06,.88,.43,WHITE)
            m.box(15.99,y,PATIO+.48,.57,.89,.42,WHITE)
        for y in (-11.82,0,11.82):
            m.light(17.66,y,PATIO+1.58,4.4,"bed9d4")
        for i in range(10):
            m.box(24.23,-13.9+i*3.18,PATIO+.09,.12,.1,1.07,CHARCOAL)
        for y in (2.6,9.51,15.18):
            m.tree(-18.81,y,PATIO+.57,3.28)
    m.box(.41,.46,PATIO,22.85,25.05,PILOTIS-PATIO,SHOP)
    for y in (-14.38,-4.17,5.57,15.52):
        for x in (-11.84,12.02):
            m.box(x,y,PATIO,1.13,1.2,PILOTIS-PATIO+.03,PALE)
    m.box(11.74,.56,PATIO+2.99,2.84,27.41,.26,PALE,top=DECK)
    m.box(13.08,.56,PATIO+3.23,.14,27.5,.96,CHARCOAL)


def facade(m,w,z,pitch,phase):
    # The narrow vertical panels alternate across adjacent dwellings.
    width = w.length
    cols = max(2,round(width/1.39))
    module = width/cols
    for floor in range(22):
        y = z+floor*pitch
        w.panel(.5*width,y,width,.18 if m.detail else .31,METAL,.135)
        if not m.detail and floor%3:
            continue
        for i in range(cols):
            suite = (i+(floor+1)%3)//2
            pattern = (41*suite+37*floor+3*suite*floor+13*phase+9*floor*floor)%89
            if pattern < 8:
                pane = WINDOW
            elif not m.detail:
                continue
            elif pattern < 16:
                pane = CLOUD
            elif pattern < 36:
                pane = DUSK
            elif (i+phase+floor%3)%5 in (1,2):
                pane = CHARCOAL
            else:
                continue
            w.panel((i+.5)*module,y+.28,module-.12,pitch-.41,pane,.089)
    if m.detail:
        for i in range(1,cols):
            w.panel(module*i,z,.092,22*pitch,MULLION,.123)
    for i in (.22,width-.22):
        w.box(i,z,.43,.42,22*pitch,CHARCOAL,.12)


def park_end(m,top,pitch):
    # A recessed lit stair separates the two wings on the park side.
    m.box(-9.31,.07,PILOTIS,4.63,4.68,top-PILOTIS,INK,top=METAL)
    m.box(-15.22,-11.76,PILOTIS,2.66,8.78,top-PILOTIS+2.97,CHARCOAL)
    m.box(-16.66,-11.66,PILOTIS,.31,.29,top-PILOTIS+2.33,DUSK)
    m.box(-15.52,-4.67,PILOTIS,1.38,4.96,top-PILOTIS,DEEP)
    for i in range(22):
        sill = PILOTIS+i*pitch
        m.box(-15.73,-4.63,sill,1.93,5.14,.24,METAL,top=CHARCOAL)
        if m.detail:
            m.box(-16.72,-4.63,sill+.33,.13,4.92,.98,glass("333e45"))
            m.box(-16.72,-4.63,sill+1.31,.16,5.05,.1,CHARCOAL)
            m.beam((-11.94,-2.14,sill+.16),(-11.94,2.31,sill+pitch-.16),
                   .151,BRIDGE if i%2 else METAL,4)
        elif i%2:
            m.box(-11.64,0,sill+.28,.19,4.31,.33,BRIDGE)
    for y in (-6.93,-2.26):
        m.box(-16.61,y,PILOTIS,.29,.35,top-PILOTIS,CHARCOAL)


def residences(m):
    a = [(-15.97,-15.88),(13.5,-15.88),(13.5,17.01),(-10.61,17.01),
         (-10.61,2.33),(-7.11,2.33),(-7.11,-2.24),(-15.97,-2.24)]
    top = 85.61
    pitch = (top-PILOTIS)/22
    m.prism(a,PILOTIS,top,DEEP,ROOF,bottom=True)
    for j in (0,1,2,3):
        facade(m,m.walls(a)[j],PILOTIS,pitch,j)
    park_end(m,top,pitch)
    m.box(-1.56,-8.94,top-.03,29.81,13.65,3.06,CHARCOAL,top=ROOF)
    m.box(-1.44,-15.76,top-.08,29.05,.36,2.87,DUSK)
    m.box(1.34,9.56,top-.02,22.22,12.58,.31,"696f71",top="8b9291")
    for k in range(2):
        m.box(-2.8,-11.2+4.31*k,88.58,17.41,2.9,.23,"686d72")
    if m.detail:
        for k in range(14):
            m.box(-14.2+2*k,-15.98,top+.07,.14,.22,2.8,MULLION)
        for x in (-6.26,-2.48,1.32,5.12):
            m.box(x,6.21,top+.26,3.07,3.34,.96,CHARCOAL,top=METAL)
            m.column(x,6.21,top+1.2,1.12,.13,INK,9)
        m.box(2.33,12.07,top+.23,13.77,5.44,.75,METAL,top=PALE)


def build(m):
    galleries(m)
    terrace(m)
    residences(m)
