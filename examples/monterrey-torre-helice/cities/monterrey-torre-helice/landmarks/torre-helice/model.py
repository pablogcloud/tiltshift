"""Hélice San Jerónimo · Monterrey, Nuevo León."""
from art import along, glass, metal, rectangle, silvered, warm


PLACE = dict(
    name='Hélice San Jerónimo',
    at=[-100.36501509, 25.67409421],
    angle=-179.4,
    group='building',
    view=[-18.38, 2.92, 58.33, 17.75, 53, 149.4],
    detail=90,
    replace=[[[-34.2, -69.32], [-12.22, -69.32], [-15.08, -57.66], [-14.22, -49.44], [-9.34, -42.81],
      [-2.37, -38.76], [17.31, -38.76], [18.28, -26.02], [21.04, -20.73], [-28.8, -20.73],
      [-32.23, -31.53]],
     [[-28.76, -20.68], [21.07, -20.68], [22.83, -17.6], [22.83, 18.62], [22.05, 20.41],
      [-25.02, 20.41], [-27.18, 12.27]],
     [[-24.99, 20.46], [22.02, 20.46], [20.96, 26.46], [21.37, 51.6], [-24.99, 79.84]]],
    lot={'ground': [[-35.85, -70.88], [-10.17, -70.88], [-13.46, -57.51], [-12.64, -50.08],
                [-8.19, -44.03], [-1.71, -40.35], [18.87, -40.35], [19.81, -26.55],
                [24.44, -18], [24.44, 19.12], [22.59, 26.88], [23.0, 52.47], [-26.6, 82.68],
                [-26.6, 20.82], [-28.76, 12.67], [-30.41, -20.42], [-33.83, -31.36]],
     'surface': 'plaza'},
    anchor=[0, 0, 150],
)


PLAZA, BASE, DECK = PLACE["replace"]
SAND = "cdbfae"
PIER = "e4dccf"
COPING = "b6b7ae"
SLOT = "333544"
BRONZE = metal("685e59")
ALLOY = metal("9caeb5")
MIRROR = silvered("387782")
SEA = silvered("447a80")
FRAME = glass("234753")
SHOP = glass("394652")
PANE = warm("46767e")
GRASS = "729955"
SOIL = "7b8062"
DECK_Z = 21.72


def parking(m):
    m.prism(BASE,0,DECK_Z,PIER,COPING)
    m.prism(DECK,0,DECK_Z,SAND,"c4b6a0")
    for ring in (BASE,DECK):
        for j,w in enumerate(m.walls(ring)):
            if w.length < 5 or (ring is BASE and j in (0,4)) or (ring is DECK and j == 0):
                continue
            width = w.length
            if ring is BASE or j == 4:
                for row in range(6):
                    w.panel(width/2,.54+row*3.49,width-1.85,1.74,SLOT,.12)
                if m.detail:
                    for col in range(1,round(width/5)):
                        w.box(width*col/round(width/5),0,.44,.38,20.92,PIER,.22)
            elif m.detail:
                for col in range(1,int(width/2)):
                    w.panel(col*2,0,.135,21.41,"af9e87",.11)
            if m.detail:
                w.box(.5*width,21.25,width,.44,.57,COPING,.16)
    # Arrival passage on the west wall. Side openings stay clear of the shops.
    w = m.walls(BASE)[2]
    w.box(8.5,0,9,.38,4.83,SLOT,.52)
    w.box(8.5,4.8,10.36,1.11,.57,BRONZE,.6)
    m.light(*w.pt(8.5,3.75,.7),5.5)


def arcade(m):
    # Recess the doors behind a chain of gallery balconies following the court.
    inner = [PLAZA[0],(-16.42,-69.32),(-19.55,-57.44),(-18.39,-48),
             (-12.13,-39.67),(-3.51,-34.15),(17.71,-34.15)]+PLAZA[7:]
    m.prism(inner,0,19.51,SHOP,COPING)
    for k,z in enumerate((0,6.48,12.95,19.36)):
        m.prism(PLAZA,z,z+.42,PIER,"b3ad9c",bottom=k>0)
    for j,(w,doors) in enumerate(zip(m.walls(PLAZA),m.walls(inner))):
        width = w.length
        inside = doors.length
        n = max(2, round(inside/3.2))
        if j <= 5:
            for floor in range(3):
                z = .52+6.46*floor
                for k in range(n):
                    bright = (5*k+7*j+floor)%9 in (1,2,5,8)
                    if bright or m.detail:
                        doors.panel((k+.5)*inside/n,z+.14,inside/n*.83,4.86,
                                    PANE if bright else FRAME,.12)
                if j and m.detail:
                    w.box(width*.5,z+5.28,width,1.02,.98,SAND,-.32)
                    if floor:
                        w.panel(width/2,z,width,.93,glass("74837d"),.08)
                        w.box(width/2,z+.95,width,.13,.13,BRONZE,.1)
            for a in range(max(1,round(width/6))):
                s = width*a/max(1,round(width/6))
                w.box(s,0,.65,.79,19.66,SAND,-.38)
            if m.detail and j in (1,3,5):
                m.light(*w.pt(width*.5,3.9,-.88),5.6)
        elif j != 8:
            w.panel(width*.5,.04,width,19.7,SAND,.17)
            if m.detail and width > 5:
                for z in (1.8,8.3,14.72):
                    w.panel(width*.5,z,width-3.4,1.55,SHOP,.22)
    # Lift enclosures and the tall markers framing the portal.
    m.box(-22.91,-43.1,19.74,8.48,8.1,4.71,SAND,top=COPING)
    m.box(-9.74,-30.5,19.74,8.77,7.41,3.05,SAND,top=COPING)
    for x,y in ((-17.6,-66.4),(-29.6,-66.4),(13.75,-34.9)):
        m.box(x,y,0,2.66,5.83,21.38,PIER,top=COPING)
    if m.detail:
        for x in (-17.61,-29.58):
            for z in (3,9.4,15.7):
                m.box(x,-69.41,z,1.35,.17,3.8,SHOP)


def court(m,x,y):
    z = DECK_Z
    m.box(x,y,z+.01,10,20,.11,"519f82")
    m.box(x,y,z+.12,10,.14,.87,ALLOY)
    if not m.detail:
        return
    for off in (-6.95,6.95):
        m.box(x,y+off,z+.12,9.82,.125,.03,"eceada")
    m.box(x,y,z+.12,.11,13.9,.03,"eceada")
    for side in m.walls(rectangle(x,y,10,20)):
        width = side.length
        for k in range(round(width/2.5)):
            dx = k*2.5
            m.wire(side.pt(dx,z+.12),side.pt(dx,z+3.36),.067,BRONZE)
        for h in (1.67,3.33):
            m.wire(side.pt(0,z+h),side.pt(width,z+h),.055,ALLOY)
        if width < 11:
            side.panel(width*.5,z+.13,width,2.44,glass("74aca0"),.04)
    m.light(x,y,z+4.62,9.6,"b0e5e1")


def garden(m):
    # The padel courts run down the long east side of the triangular garage.
    for y in (35.05,55.55):
        court(m,-17.23,y)
    z = DECK_Z
    grass = [(-9.87,29),(2,28.65),(9,31.4),(13.26,38),(12.6,44),
             (6.33,51.48),(-2,54.58),(-9.87,50.39)]
    m.prism(grass,z,z+.13,GRASS)
    for i,w in enumerate(m.walls(DECK)):
        if i not in (2,3,4):
            continue
        width = w.length
        w.box(width*.5,z,width,.25,1.08,PIER,-.12)
        w.box(width*.5,z,width-2.3,1.18,.61,SOIL,-.88,top=GRASS)
        if m.detail:
            for t in range(1,int(width/5)):
                x,y = w.xy(t*5,-1.22)
                m.tree(x,y,z+.55,2.58+(t%3)*.21)
            for t in range(1,int(width/10)):
                m.light(*w.pt(t*10,z+1.33,-.51),3.66)
    # A small double-curved shade sail spans the central gathering area.
    a,b,c,d = (-6.4,38,z+3.4),(7,37,z+5.43),(9.1,50,z+3.41),(-4.61,53,z+5.07)
    for p in (a,b,c,d):
        m.beam((p[0],p[1],z),p,.097,ALLOY,5)
    count = 7 if m.detail else 2

    def sail(i,j):
        u,v = i/count,j/count
        x,y,h = along(along(a,b,u),along(d,c,u),v)
        return (x,y,h-2.1*(u*(1-u)+v*(1-v)))

    for i in range(count):
        for j in range(count):
            m.quad(sail(i,j),sail(i+1,j),sail(i+1,j+1),sail(i,j+1),"e7e3db")
    m.light(.36,45.86,z+3.0,7.5)


def glazing(m,wall,z,h,rows,count,back=False):
    width = wall.length
    dy = h/rows
    dx = width/count
    for j in range(rows):
        sill = z+j*dy
        wall.panel(.5*width,sill,width,.27 if m.detail else .53,FRAME,.12)
        if m.detail and width > 11:
            wall.panel(.5*width,sill+.29,width,.68,SEA,.09)
            for k in range(count):
                block = (k+j%3)//2
                sequence = 137*j + 21*j*j + 7*block*block + 53*block + 11*block*j + 9*back
                if sequence%97 < (14 if rows == 16 else 5):
                    wall.panel((k+.5)*dx,sill+1.12,dx-.24,dy-1.45,PANE,.13)
        elif j%5 == 2 and width > 11:
            wall.panel(width*(.35 if j%2 else .71),sill+1.12,2*dx,dy-1.5,PANE,.16)
    if m.detail:
        for k in range(1,count):
            wall.panel(k*dx,z,.085,h,ALLOY,.18)
    for x in (.15,width-.15):
        wall.box(x,z,.34,.6,h,BRONZE,.14)


def shaft(m):
    # The deeper lower office bays end with a continuous shadow and a light glass parapet.
    lower = rectangle(1,-.05,38.4,34.06)
    upper = rectangle(1,0,42.56,21.66)
    m.prism(lower,DECK_Z,88.46,MIRROR,FRAME)
    m.prism(upper,DECK_Z,149.62,SEA,"9ba4a3")
    for j,w in enumerate(m.walls(lower)):
        glazing(m,w,DECK_Z,66.74,16,20 if j%2 == 0 else 16,j>=2)
    for j in (0,2):
        w = m.walls(upper)[j]
        glazing(m,w,91.47,57.17,12,20,j==2)
        w.box(w.length*.5,148.57,w.length,.52,1.43,BRONZE,.14)
        w.box(w.length*.5,88.47,w.length-4.02,5.85,1.95,SLOT,2.82)
        w.box(w.length*.5,90.28,w.length-3.81,6.08,1.85,
              silvered("83b5b7"),2.99,top=COPING)
        if m.detail:
            for i in range(1,7):
                w.box(2.06+5.46*i,88.45,.32,5.1,1.82,FRAME,2.51)
            w.box(3.1,92.11,1.4,.86,3.14,SLOT,.02)
    # Each blank end is actually a pair of stone leaves with a continuous inset seam.
    for side in (-1,1):
        x = 1+side*20.59
        m.box(x,0,DECK_Z,1.82,22.16,128.02,BRONZE)
        for y in (-5.94,5.94):
            m.box(x,y,DECK_Z,2.83,10.88,128.28,"b5a99f",top=PIER)
            if m.detail:
                m.box(x+side*1.4,y,DECK_Z,.15,.195,127.7,"94897e")
                for j in range(1,29):
                    m.box(x+side*1.42,y,DECK_Z+4.4*j,.099,10.82,.059,"988e85")
        m.box(x,-11.35,DECK_Z,.62,.61,128.28,BRONZE)
        m.box(x,11.35,DECK_Z,.62,.61,128.28,BRONZE)
    m.box(2,.11,149.59,21.71,11.05,.38,PIER,top="eae7dd")
    if m.detail:
        for i in (0,1,2):
            m.box(-13,-5+i*4.72,149.6,4.44,3.64,.38,"70797e",top="506168")


def build(m):
    parking(m)
    arcade(m)
    garden(m)
    shaft(m)
