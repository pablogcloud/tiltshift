"""El Árbol · Arboleda, San Pedro Garza García, Nuevo León."""
from art import glass, metal, rectangle, silvered, warm, water


PLACE = dict(
    name='El Árbol',
    at=[-100.35480928, 25.64709136],
    angle=0.6,
    group='building',
    view=[-1.05, -2.14, 65.31, 18.06, 54, 37],
    detail=87,
    replace=[[[-21.3, -36.9], [3.6, -36.9], [3.6, -21.7], [13.64, -21.7], [15.8, -17.5],
      [15.8, 16.7], [13.3, 20.9], [-13.1, 20.9], [-15.51, 17.7], [-15.51, -14.43],
      [-21.3, -14.43]]],
    lot={'ground': [[-22.93, -38.54], [5.24, -38.54], [5.24, -23.3], [14.66, -23.3],
                [17.36, -17.99], [17.36, 17.41], [14.19, 22.51], [-13.85, 22.51],
                [-17.1, 18.36], [-17.1, -12.91], [-22.93, -12.91]],
     'surface': 'plaza'},
    anchor=[0, 1.5, 137.3],
)


STONE = "eeeae0"
MULLION = "d2c4ad"
FASCIA = "dfe0d8"
LOUVER = "52606b"
BRONZE = metal("857d71")
CONCRETE = "b4afa3"
PANE = silvered("8da6b4")
DEEP = glass("365365")
SIDE = glass("597580")
RAIL = glass("6e939a")
HOME = warm("607983")


def bays(w, face, z, levels, pitch, divisions, detail):
    # Alternating deep and shallow reveals flank the tall pale piers.
    span = w.length * (.68 if face in (0,6) else 1)
    step = span / divisions
    height = levels*pitch
    for j in range(divisions):
        x = (j+.5)*step
        if detail or j%2 == 0:
            w.panel(j*step+.13,z,.26 if detail else .42,height,STONE,.08)
        if detail:
            w.panel(x,z,.10,height,BRONZE,.115)
        for floor in range(levels):
            occupied = (17*floor*floor+23*j+7*face+3*floor*j)%61 < 5
            if occupied or detail:
                color = HOME if occupied else (DEEP if (j+face)%4 == 0 else PANE)
                w.panel(x+.10,z+floor*pitch+.40,step*.66,pitch-.76,color,.135)
    if detail:
        for i in range(levels):
            w.panel(span/2,z+i*pitch+.04,span,.25,MULLION,.19)
    for f in (.07, .93):
        w.box(span*f,z,.49,.42,height,STONE,.23)


def corner(m,x,y,z):
    # Open balconies turn the corner between two adjacent window ribbons.
    cx,cy = x*13.33,y*18.15
    m.box(cx,cy,z,3.95,4.55,.28,FASCIA,top=CONCRETE)
    if m.detail:
        m.box(cx,y*20.28,z+.28,3.9,.094,.94,RAIL,top=BRONZE)
        m.box(x*15.15,cy,z+.28,.094,4.4,.94,RAIL,top=BRONZE)
    if m.detail:
        for u,v in ((15.15,20.28),(13.33,20.28),(15.15,18.15)):
            m.wire((x*u,y*v,z+.26),(x*u,y*v,z+1.28),.042,BRONZE)


def residences(m):
    base,pitch,count = 23.7,3.46,26
    top = base+count*pitch
    shaft = [
        (-11.65,-20.1),(11.65,-20.1),(11.65,-16.4),(14.8,-16.4),
        (14.8,16.4),(11.65,16.4),(11.65,20.1),(-11.65,20.1),
        (-11.65,16.4),(-14.8,16.4),(-14.8,-16.4),(-11.65,-16.4),
    ]
    m.prism(shaft,base,top,DEEP,CONCRETE)
    for face,w in enumerate(m.walls(shaft)):
        side = w.length
        if side < 5:
            if m.detail:
                w.panel(side*.56,base,.14,top-base,BRONZE,.09)
            continue
        # Smaller street ends carry an extra dark vertical joint.
        w.panel(side/2,base,side,top-base,MULLION if m.detail else PANE,.045)
        bays(w,face,base,count,pitch,6 if face in (0,6) else 14,m.detail)
        if face in (0,6):
            # The narrow end is divided between a stone picture frame
            # and the continuous glass blade beside the corner terraces.
            high = top
            w.box(side*.844,base,side*.318,.67,top-base,
                  silvered("7597a8"),.60)
            w.box(side*.681,base,.88,.72,top-base,STONE,.67)
            w.box(.26,base,1.08,.78,top-base,STONE,.68)
            w.box(side*.344,base,side*.691,.88,.97,STONE,.70)
            w.box(side*.344,top-1,side*.691,.91,1.0,STONE,.70)
            if m.detail:
                for k in range(1,count+1):
                    w.panel(side*.844,base+k*pitch,side*.32,.122,
                            metal("a3b4b9"),.96)
                for f in (.792,.90):
                    w.panel(side*f,base,.091,high-base,BRONZE,.97)
        else:
            w.box(side*.47,base,.86,.53,top-base,STONE,.39)
            w.box(side*.035,base,1.36,.51,top-base,DEEP,.31)
        w.box(side/2,base,side+.86,.61,.72,STONE,.35)
        w.box(side/2,top-.63,side+.86,.75,.65,STONE,.42)
    for k in range(count):
        for x in (-1,1):
            for y in (-1,1):
                if m.detail:
                    corner(m,x,y,base+k*pitch)
                elif k%2 == 0:
                    m.box(x*13.33,y*18.15,base+k*pitch,3.95,4.55,.68,FASCIA)
    return top


def lobby(m):
    ring = [(-18.9,-33.6),(1.0,-33.6),(1,-17.2),(12.7,-17.2),
            (12.7,18.4),(-12.4,18.4),(-12.4,-13.5),(-18.9,-13.5)]
    m.prism(ring,0,4.8,DEEP,False)
    for i,w in enumerate(m.walls(ring)):
        count = int(w.length/2.5)
        if m.detail:
            w.row(count,.29,4.31,w.length/count-.31,SIDE,.16,.095)
        if i in (0,4):
            s = .54*w.length
            w.row(4,.23,3.82,1.58,HOME,(w.length-7.4)*.5,.21)
            w.box(s,3.92,10.75,4.41,.43,BRONZE,1.79)
            if m.detail:
                for off in (-4.64,4.64):
                    w.box(s+off,0,.3,.3,4,STONE,3.24)
            m.light(*w.pt(s,3.48,2.29),7.7)
    for x,y in ((-20,-35.1),(2.15,-35.1),(-20,-15),(-14.4,10.1),(14.4,10.1),
                (-14.4,-12),(14.4,-12),(-11,19.9),(11,19.9),(13.5,-19.6)):
        m.box(x,y,0,.87,.87,4.84,STONE)


def garden_wing(m):
    # Five floors with apartments and terraces wrap a south-facing deck.
    ring = [(-21,-36.13),(3.2,-36.13),(3.2,-20.68),(13.25,-20.68),
            (15.1,-17.13),(15.1,16.1),(12.6,20.5),(-12.6,20.5),
            (-15.03,16.1),(-15.03,-15.0),(-21,-15.0)]
    m.prism(ring,4.8,23.7,SIDE,CONCRETE,bottom=True)
    for j,w in enumerate(m.walls(ring)):
        span = w.length
        count = max(1,round(span/3.32))
        for h in range(5):
            z = 4.8+h*3.78
            if m.detail:
                w.row(count,z+.36,3.2,span/count*.90,
                      lambda k: HOME if (k*7+h*19+j)%13 == 0 else DEEP,.25,.13)
            else:
                for i in range(count):
                    if (i*7+h*19+j)%13 == 0:
                        w.panel((i+.5)*span/count,z+.42,span/count*.83,2.93,HOME,.15)
            if m.detail:
                w.box(span*.5,z+.02,span,.55,.32,FASCIA,.20)
        for k in range(count+1):
            w.box(k*span/count,4.8,.34,.52,18.94,STONE,.22)
        w.box(span/2,23.27,span,.69,.56,STONE,.29)
        if j in (0,5,7,9,10):
            for f in (.25,.75):
                w.box(span*f,4.8,1.39,.83,18.94,"c7b899",.40)
        if j in (0,1,9):
            w.box(span*.48,4.8,span*.08,.8,18.94,STONE,.42)
            w.box(.65,4.8,1.61,.97,18.94,MULLION,.48)
            w.box(span*.5,20.47,span*.39,.77,3.27,"d3c0a8",.44)


def pool(m):
    m.box(-9.41,-28,23.7,17.86,7.42,.23,"e9e4d6",top=water("63adb9"))
    for u in (-17.63,-.69):
        for y in (-32.3,-23.69):
            m.box(u,y,23.7,.49,.54,3.34,STONE)
        m.box(u,-28,27.04,1.37,9.16,.48,STONE)
        m.box(u,-28,23.7,.98,8.62,.51,BRONZE)
    for x in (-13.5,-11,-8.5,-6,-3.5):
        if m.detail:
            m.box(x,-33.4,23.7,.91,2.31,.29,"e1daca")
            m.box(x,-34.46,23.99,.91,.42,.29,"d2c8b2")
    for x,y,w,d in ((-8.9,-35.9,24.1,.10),(-20.8,-26,.10,19.8),(2.95,-28.5,.10,14.9)):
        m.box(x,y,23.8,w,d,1.12,RAIL,top=BRONZE)
    m.light(-9,-28,25.1,6.55,"85cdda")


def penthouses(m,z):
    # Successively smaller plates, then two much smaller levels for plant.
    profiles = [
        (.14,-1.24,29.34,37.72,3.85),(1.1,-3.09,27.55,33.9,3.88),
        (3.64,-4.51,21.0,31.1,4.35),(4.02,-6.53,20.17,26.95,4.35),
    ]
    for j,(x,y,b,d,h) in enumerate(profiles):
        ring = rectangle(x,y,b,d)
        m.prism(ring,z,z+h,PANE,"a6a499")
        for i,w in enumerate(m.walls(ring)):
            width = w.length
            w.box(width/2,z,width+.57,.92,.36,STONE,.28)
            if m.detail:
                w.row(9,z+.35,h-.48,width/9*.78,
                      lambda u: HOME if (u*5+i*3+7*j)%17 == 2 else SIDE,.38,.14)
                w.box(width*.16,z,.47,.46,h,STONE,.3)
                w.box(width*.84,z,.47,.46,h,STONE,.3)
                if i in (0,2):
                    w.box(width/2,z+.36,width+.07,.11,.98,RAIL,.71)
        z += h
    # Glazed lift screen hides the service terrace on the south side.
    m.box(7.89,-19.6,113.66,7.31,2.65,17.1,silvered("7395a7"))
    m.box(7.65,-19.8,130.52,8.19,3.51,.54,STONE)
    m.box(4.1,-9.2,z,14.8,16.9,4.59,LOUVER,top=CONCRETE)
    if m.detail:
        for w in m.walls(rectangle(4.1,-9.2,14.8,16.9)):
            w.row(12,z+.29,3.99,w.length/12*.69,BRONZE,.16,.09)
            w.box(w.length/2,z+4.46,w.length+.38,.46,.29,MULLION,.18)
    m.box(2.16,-9.41,z+4.59,6.6,8.97,2.62,"91928b",top="b6bab9")
    if m.detail:
        for y in (-13.61,-9.54,-5.48):
            m.box(8.48,y,z+4.59,3.4,3.7,1.16,"949993")
            m.column(8.48,y,z+5.75,1.24,.21,LOUVER,10)


def build(m):
    lobby(m)
    garden_wing(m)
    pool(m)
    top = residences(m)
    penthouses(m,top)
