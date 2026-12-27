"""Torre Ciudadana · Monterrey, Nuevo León."""
from art import glass, metal, silvered, warm, lit, scale


PLACE = dict(
    name='Torre Ciudadana',
    at=[-100.2922564, 25.6757058],
    angle=-6.8,
    group='building',
    view=[-2.35, 6, 93.46, 17.76, 61, -19],
    detail=87,
    replace=[[[-31, -9], [-20, -9], [-20, -15], [-12, -18], [0, -20], [12, -18], [20, -15], [20, -9],
      [31, -9], [31, 9], [-31, 9]]],
    lot={'ground': [[-33, -12], [-22, -12], [-21, -18], [-13, -21], [0, -23], [13, -21],
                [21, -18], [22, -12], [33, -12], [33, 12], [-33, 12]],
     'surface': 'plaza'},
)


IVORY = "e3dfd2"
TRIM = metal("adbcbc")
SHADE = "adaba2"
LAGOON = glass("458994")
SLOT = glass("263c4a")


def plate(segments):
    # South is a shallow bow. Behind it the north elevation returns to
    # the straight wall contained between the two end piers.
    xs = [19.75*(2*j/segments-1) for j in range(segments+1)]
    return [(x,-20.05+6.17*(x/19.75)**2) for x in xs]+[(19.75,7.82),(-19.75,7.82)]


def pier(m,side):
    # The outer edge is nearly plumb. The portal narrows toward the base.
    def cheek(sign,z):
        inner = 19.35+.023*z
        x0,x1 = sorted([side*inner,30.65*side])
        y0,y1 = sorted([2.74*sign,8.75*sign])
        return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    for sign in (-1,1):
        base,roof = cheek(sign,0),cheek(sign,180)
        m.prism(base,0,180,IVORY,cap="d3cec0",roof=roof)
        if m.detail:
            for z in range(3,178,4):
                x0,x1 = sorted([side*(19.47+.023*z),30.55*side])
                y = sign*8.81
                m.quad((x0,y,z),(x1,y,z),(x1,y,z+.064),(x0,y,z+.064),"d9d4c7")
            for y in (3.5,6.54):
                m.box(side*30.68,y*sign,0,.06,.064,178,"d2cec3",bottom=False)
        m.light(side*25.5,sign*9.4,18,39,"e947bc")
        m.light(side*25.5,sign*9.4,49,44,"9f4a9d")
    m.box(side*21.3,0,0,3.63,15.12,158.33,SLOT,top="798b91",bottom=False)
    # Recessed end glazing stops at a solid upper service panel.
    m.box(side*24.2,0,0,10.47,5.72,143, SLOT, bottom=False)
    m.box(side*26.42,0,143,6.28,5.75,33.8,"aba9a0",bottom=False)
    m.box(side*26.24,0,176.8,6.12,5.72,1.63,TRIM,bottom=False)
    w = m.wall((29.455*side,-2.71*side),(29.455*side,2.71*side))
    for j in range(33):
        z = 3.94+j*4.18
        w.panel(2.71,z,5.31,1.11,"414e57",.06)
        if j%7==1:
            w.panel(2.5,z+1.43,1.94,1.96,warm("8f9790"),.12)
    if m.detail:
        w.panel(2.71,0,.18,141.9,TRIM,.23)
        for i in range(3):
            m.box(25.5*side,0,178.5+.58*i,1.12,5.66,.13,TRIM)


def ribbons(m,ring):
    height = (153.4-7.2)/34
    wider = scale(ring,1.009,0,-3)
    for j in range(34):
        z = 7.2+j*height
        b = z+height*.46
        # Alternating pale apron and a continuous, thin teal window.
        m.sides(ring,z,wider,z+.08,TRIM)
        m.sides(wider,z+.08,wider,b,IVORY)
        m.sides(wider,b,ring,b+.08,TRIM)
        m.sides(ring,b+.08,ring,z+height,LAGOON if j%4!=1 else glass("40838d"))

    for i,w in enumerate(m.walls(ring)):
        n = max(1,round(w.length/1.72))
        if m.detail:
            for k in range(n):
                w.panel((k+.85)*w.length/n,7.24,.105,146.13,metal("658b8e"),.084)
        if i in (len(ring)-1,len(ring)-3):
            continue
        for j in (2,5,11,12,19,26,29,32):
            if i==len(ring)-2:
                pos = 2.1+((17*j)%34)
                w.panel(pos,7.2+height*(j+.54),3.54,1.67,warm("9caa99"),.119)
            else:
                suites = {2:(-.42,.15),5:(.72,.1),11:(.42,.21),12:(-.32,.17),
                          19:(.35,.12),26:(-.62,.23),29:(.41,.16),32:(-.14,.15)}
                center,span = suites[j]
                if abs((i+.5)*2/(len(ring)-3)-1-center) < span:
                    w.panel(w.length/2,7.2+height*(j+.53),w.length*.94,1.72,warm("869c91"),.12)
    m.prism(ring,153.4,158.3,silvered("55969b"),cap="647e81")
    m.prism(scale(ring,.977,0,-3),158.3,158.82,"9bb6b7",cap="889597")
    if m.detail:
        for w in m.walls(ring):
            for k in range(max(1,round(w.length/2.5))):
                w.panel(k*w.length/max(1,round(w.length/2.5)),153.4,.09,4.9,TRIM,.09)


def bridge(m):
    # Open to the sky on both sides beneath a solid high lintel.
    m.box(0,0,171,47,17.48,9,IVORY,top="c8c4b8",bottom=False)
    m.box(0,0,170.82,46.56,17.5,.19,"454c52",top=False)
    for x in (-24,24):
        m.light(x,0,179.82,1.9,"ec7266",True)
    for sign in (-1,1):
        m.box(0,sign*8.759,179.58,46,.12,.36,"d3cfc6",bottom=False)
    if m.detail:
        m.box(0,0,179.98,40,12,.11,"adaba3",bottom=False)
        for x in (-16,-5,6,17):
            m.box(x,0,180,2.9,4.6,.25,"b8b9b4",bottom=False)


def base(m,ring):
    lobby = scale(ring,.945,0,-2)
    m.prism(lobby,0,7.2,silvered("3b606c"),cap=False)
    m.prism(ring,6.67,7.2,IVORY,cap=False,bottom=True)
    for x in (-14,-7,7,14):
        y = -19.21+5.7*(x/19.75)**2
        m.column(x,y,0,.44,6.9,IVORY,n=8)
    m.box(0,-19.38,0,10.1,.85,4.92,warm("728681"),bottom=False)
    m.box(0,-19.1,4.9,15.1,4.85,.55,TRIM,top="d4d9d2")
    m.box(0,-21.65,4.98,14.89,.23,.17,lit("efdcb6"))
    m.box(0,8,0,12,1.64,4.2,SLOT,bottom=False)
    m.box(0,8,4.1,14.6,5.14,.47,TRIM)
    for x in (-5.9,5.9):
        m.light(x,-20.9,4.68,9,"fbd4a9")
        m.light(x,9.8,4,6.5,"ffdea8")
    if m.detail:
        for j in range(-3,4):
            m.box(j*1.61,-19.9,0,.14,.21,4.9,TRIM,bottom=False)
        for j in range(3):
            m.box(0,-20.2-j*.49,0,10.2+j,.67,.43-j*.14,"d8d3c6",bottom=False)
    for x in (-16,16):
        m.light(x,-15,22,38,"bc4f9a")


def build(m):
    ring = plate(18 if m.detail else 8)
    base(m,ring)
    for side in (-1,1):
        pier(m,side)
    ribbons(m,ring)
    bridge(m)
