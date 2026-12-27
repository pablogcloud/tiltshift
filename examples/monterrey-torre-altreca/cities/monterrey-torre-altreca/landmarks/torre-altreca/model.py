"""Torre Altreca · Monterrey, Nuevo León."""
from art import curtain, glass, metal, silvered


PLACE = dict(
    name='Torre Altreca',
    at=[-100.355959, 25.6734197],
    angle=180,
    group='building',
    view=[2.98, 0.36, 68.27, 18.03, 60, -146],
    detail=87,
    replace=[[[-17.65, -27.01], [11.6, -31], [12.1, -25.7], [17.08, -23.26], [15.71, 28.54],
      [10.6, 33.06], [-8.75, 33.06], [-11.2, 26.3], [-17.72, 22.1]]],
    lot={'ground': [[-19, -27.9], [12.8, -32.35], [13.3, -26.5], [18.35, -24], [17, 29.3],
                [11.4, 34.2], [-9.7, 34.2], [-12.1, 27.1], [-18.8, 23.1]],
     'surface': 'plaza'},
    anchor=[0.6, -10.5, 139],
)


SLATE = "54606e"
LIGHT = "d8dad7"
EDGE = metal("b5c1c8")
GLASS = curtain("457b88")
RECESS = glass("263f4e")
STRIP = "2c4854"


def base(m):
    # San Jerónimo entrance at the narrow end. The opposite end has its own
    # low terrace with planting above a slightly taller parking return.
    lot = [(-17.28,-26.62), (11.17,-30.68), (11.72,-25.35), (16.72,-22.89),
           (15.4,28.16), (10.36,32.52), (-8.34,32.52), (-10.75,25.84), (-17.31,21.72)]
    m.prism(lot, 0, 21.15, "a9afb1", "c4c9c7")
    for k, wall in enumerate(m.walls(lot)):
        c = wall.length/2
        if k == 0:
            wall.panel(c, 5.94, wall.length, 15.06, "293643", .085)
            for dx in (-10.48, -5.47):
                wall.panel(c+dx,.01,4.64,4.42,RECESS,.13)
                wall.box(c+dx,4.45,5.25,.65,.31,SLATE,out=.13)
            wall.panel(c+5.84,.06,15.6,8.27,glass("7b929b"),.128)
            wall.box(c+5.21,8.23,17.38,1.88,.49,EDGE,out=.16)
            for i in range(28 if m.detail else 15):
                dx = (.5+i)/(28 if m.detail else 15)*wall.length
                z = 8.31 if dx >= 12.6 else 4.63
                width = (.31,.76,.58,.92,.62)[i%5] if m.detail else 1.09
                wall.box(dx,z,width,.48,21.16-z,SLATE,out=.2)
            if m.detail:
                for i in range(9):
                    wall.box(c-1.64+i*1.88,.05,.16,.16,8.24,LIGHT,out=.21)
                for z in (3.16,5.66):
                    wall.panel(c+5.84,z,15.6,.17,LIGHT,.25)
                for dx in (4.38,7.06):
                    wall.box(c+dx,.03,.19,.29,3.55,EDGE,out=.24)
            for dx in (1.21,6.09,11.02):
                m.light(*wall.xy(c+dx,.62),5.72,7.2,"ffcf98")
        elif k in (3, 8):
            for j in range(5):
                z = 2.36+j*3.69
                for dx in (-17.74,-11.21,-4.68, 3.48):
                    wall.panel(c+dx,z,4.59,.97,"2e3c45",.11)
            if m.detail:
                for j in range(6):
                    wall.panel(c,.8+3.61*j,wall.length,.1,"8d989c",.083)
        elif k == 5:
            wall.panel(c,15.3,wall.length-.81,2.92,SLATE,.17)
    m.box(0,27.59,21.12,16.36,9.31,3.89,"acb0b2",top="d0d1ce")
    for x in (-10,-2,7.1):
        m.box(x,16.62,21.14,5.28,3.17,.69,"888d88",top="729456")
        if m.detail:
            m.tree(x,16.52,21.78,3.75)
    m.box(-2.53,21.89,21.12,17.81,1.07,.42,"acaca5")


def spine(m):
    # Blind pale side and a narrow stack of shaded landings behind it.
    m.box(11.68,-7.13,21.08,4.21,29.78,118.92,"c1c4c5",top="e3e5e4")
    m.box(9.06,-5.89,21.08,1.4,28.7,91.6,"a9b0b6")
    m.box(12.12,-22.46,21.09,3.11,1.18,117.6,LIGHT)
    rear = m.wall((13.8,7.8),(9.68,7.8))
    rear.panel(2.06,21.52,3.61,109.61,RECESS,.096)
    side = m.wall((13.81,-21.87),(13.81,7.84))
    side.panel(2.16,22.8,3.32,109.63,RECESS,.098)
    for j in range(24):
        z = 21.85+4.59*j
        side.box(2.16,z,3.45,.72,.36,"aab3b2",out=.27)
        rear.panel(2.06,z,3.63,.42,LIGHT,.18)
        if m.detail:
            side.panel(15.35,z,26.54,.095,"a4aeb0",.1)
    if m.detail:
        for s in (4.23,10.08,15.93,21.78,27.63):
            side.panel(s,21.41,.097,118.24,"adb5b8",.089)


def office_run(m, ring, start, count):
    z = 21.15+4.59*start
    top = z+4.59*count
    m.prism(ring, z, top, GLASS, "91a19f", bottom=True)
    for wall in m.walls(ring):
        mid = wall.length/2
        if m.detail:
            wall.row(max(1,round(wall.length/1.93)),z,top-z,.097,"6e9095",out=.075)
        for j in range(count):
            level = z+4.59*j
            wall.panel(mid,level,wall.length,1.04,STRIP,.104)
            if m.detail:
                wall.panel(mid,level+1.04,wall.length,.12,"9cb3b7",.127)


def frame(m, x, y, w, d, i, side):
    # The white soffits project past the blue glass at alternating corners.
    z = 21.15+4.59*i
    for h in (z,z+9.18):
        m.box(x,y,h-.17,w,d,.58,LIGHT,top="c7c9c7")
    m.box(x+side*(w/2-.27),y,z+.18,.54,d,9.09,EDGE)
    if m.detail:
        m.box(x,y-d*.5+.22,z+.55,w-.55,.13,1.17,silvered("79969c"))
        m.box(x,y-d*.5+.22,z+1.71,w-.45,.17,.14,EDGE)
        m.box(x-side*(w/2-.22),y,z+.49,.15,d-.39,1.15,silvered("7896a1"))
        for k in range(5):
            m.box(x+w*(k-2)/5.3,y,z+8.94,.15,d-.62,.14,"a49c8d")


def build(m):
    base(m)
    spine(m)
    # Solids on each side of the terraces leave real air below the upper plates.
    low = [(-13.85,-21.92),(10.06,-21.92),(10.06,6.34),(-13.85,6.34)]
    notch = [(-13.85,-12.49),(-4.75,-12.49),(-4.75,-21.92),(10.06,-21.92),
             (10.06,6.34),(-13.85,6.34)]
    waist = [(-6.37,-21.92),(10.06,-21.92),(10.06,6.34),(-6.37,6.34)]
    high = [(-13.85,-21.92),(10.06,-21.92),(10.06,1.39),(-13.85,1.39)]
    slot = [(-13.85,-21.92),(-1.88,-21.92),(-1.88,-14.27),(10.06,-14.27),
            (10.06,1.39),(-13.85,1.39)]
    office_run(m,low,0,7)
    office_run(m,notch,7,2)
    office_run(m,low,9,3)
    office_run(m,waist,12,2)
    office_run(m,low,14,4)
    office_run(m,slot,18,2)
    office_run(m,high,20,4)
    frame(m,-9.3,-17.65,10.48,10.21,7,1)
    frame(m,4.26,-18.46,13.22,9.19,18,1)
    for x in (-12.28,-10.44):
        for y in (-19.8,-10.94,-2.08,5.13):
            m.column(x,y,76.21,.31,9.59,LIGHT,7)
    for z in (76.28,85.46):
        m.box(-10.89,-7.62,z,10.52,30.98,.64,LIGHT,top="b3bdb7")
    m.box(-11.93,6.91,103.64,8.38,3.16,.56,EDGE)
    m.box(-1.68,-10.17,131.29,25.07,24.98,.58,EDGE)
    m.box(2.19,-9.85,131.82,15.96,18.08,1.11,"93a0a1",top="b1bcbd")
    m.box(4.68,-13.5,132.89,7.37,14.63,2.21,"9aa4a2",top="d1d4d0")
    if m.detail:
        for y in (-15,-9.85,-4.69):
            m.column(-2.57,y,132.89,2.08,.76,"c0c5c6",10,cap="546469")
        for i in range(6):
            m.box(3.14+i*.82,-13.56,135.05,.19,12.84,.22,"c9cec8")
