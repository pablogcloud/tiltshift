"""Torre KOI · San Pedro Garza García, Nuevo León."""
from art import curtain, glass, metal, silvered, lit, warm, water, scale


PLACE = dict(
    name='Torre KOI',
    at=[-100.3218909, 25.6421374],
    angle=-6.5,
    group='building',
    view=[-13.98, 7.94, 138.75, 17.11, 61, -22.5],
    detail=90,
    replace=[[[-33, -43], [-9, -49], [7, -42], [14, -23], [25, -18], [25, 37], [-33, 37]]],
    lot={'ground': [[-34, -44], [-9, -51], [8, -43], [15, -24], [26, -19], [26, 38], [-34, 38]],
     'surface': 'plaza'},
    anchor=[-3, -4, 279.1],
)


# The Siqueiros end of VAO. The edges toward LIU stop on the lower connecting terrace.
DECK = [(-33,-43),(-9,-49),(7,-42),(14,-23),(25,-18),(25,37),(-33,37)]
OFFICES = [(-18,-23),(11,-20),(14,-16),(22,-15),(22,21),(-21,22),(-22,-11)]
HOMES = [(-15.6,-21.2),(9.6,-18.5),(12.6,-13.8),(19.6,-13.8),
         (19.6,18.8),(-18.6,18.8),(-19.4,-12.7)]
PENTHOUSES = [(-15.6,-21.2),(9.6,-18.5),(12.6,-13.8),(12.6,10.6),
              (-17.1,10.6),(-19.4,-12.7)]
SILVER = metal("c2cfd5")
SLATE = metal("536d7c")
REVEAL = glass("1d3447")


def garden(m):
    m.prism(DECK,0,13.9,"aeb5af",cap="dedacd")
    m.prism(scale(DECK,1.006),13.9,14.5,metal("e2e3d9"),cap="d7d6c9")
    for i,w in enumerate(m.walls(DECK)):
        s = w.length/2
        if i in (1,2):
            w.panel(s,.2,w.length-.7,5.5,REVEAL,.11)
            w.box(s,5.7,w.length-.3,1,.42,SILVER,.32)
            m.light(*w.xy(s,.5),4,8,"ffcc8e")
        else:
            for f in range(3):
                w.panel(s,1.3+4.01*f,w.length-1,1.9,glass("374652"),.1)
        if m.detail:
            count = max(2,round(w.length/2.3))
            for j in range(count):
                w.panel((j+.5)*w.length/count, .65, .31,12.7,metal("b3bfbd"),.21)
    # Landscaped edges and a small reflection basin at plaza level.
    for x,y,w,d in [(-28,1,6,47),(-16,31,27,6),(15,31,14,7),(-16,-37,22,8)]:
        m.box(x,y,14.5,w,d,.64,"b6b9a3",top="72935f",bottom=False)
    m.box(3,30,14.5,5.8,10,.22,"a2b6b9",top=water("4c929c"),bottom=False)
    if m.detail:
        for x,y in [(-28,-18),(-28,-7),(-28,5),(-28,16),(-24,31),(-13,31),(16,31),(-18,-37)]:
            m.tree(x,y,15.14,4.8)
    lobby = scale(OFFICES,.87)
    m.prism(lobby,14.5,19.8,silvered("416878"),cap=False)
    for x,y in [(-16,-20),(-9,-20),(8,-19),(16,-14.5)]:
        m.column(x,y,14.5,.66,5.3,"c4cece",8)
    m.box(-2,-22,18.1,23,9,.55,SLATE,top="c6d2d3")
    m.box(-2,-26.45,18.17,22,.12,.19,lit("f0d7ae"))
    for x in (-8,4):
        m.light(x,-24,17.95,8,"ffdaab")
    if m.detail:
        for x in (-11,-7,-3,1,5,9):
            m.box(x,-25.35,14.5,.2,.2,3.6,SILVER)
        for j in range(7):
            m.box(-.2,-29.3-j*1.5,14.5,6.3,1.36,.08,"b9b9af",bottom=False)
        for x,y in ((-4.8,-33),(4.8,-33),(-4.8,-39),(3.6,-39)):
            m.light(x,y,15.15,3.75,"ffcb86")
    m.box(-2,-18.9,14.5,8.6,1.4,3.58,warm("a88957"))


def offices(m):
    m.prism(OFFICES,19.8,98.1,curtain("326883"),cap="b8c9cc",bottom=True)
    for i,w in enumerate(m.walls(OFFICES)):
        length = w.length
        divisions = max(2,round(length/2.6))
        for j in range(divisions):
            start = 19.85 if j%2==0 else 22.1
            end = 98 if j%3 else 94.9
            if m.detail or j%2==0:
                w.panel(length*j/divisions+.11,start,.24,end-start,SILVER,.16)
        if m.detail:
            for j in range(1,19):
                w.panel(length/2,19.8+j*4.12,length,.32,metal("39586c"),.07)
        if length>20:
            w.panel(length/2,93.8,length,.5,SLATE,.1)
    m.prism(scale(OFFICES,.955),98.1,102,glass("284559"),cap="bcc9cc")
    for x in (-14,-6,2,10):
        m.box(x,20,99,3.7,.65,2.35,REVEAL)
    m.prism(scale(OFFICES,.988),102,102.65,SILVER,cap="c9d2cf",bottom=True)


def apartments(m,ring,z,stories):
    # Thin, bright projecting slab edges cross the glass, but balcony slots
    # are recessed visually and have their own narrow projecting guards.
    pitch = 4.2
    top = z+stories*pitch
    m.prism(ring,z,top,glass("457590"),cap="8498a0",bottom=True)
    for i,w in enumerate(m.walls(ring)):
        length = w.length
        middle = length/2
        if length>20:
            slot = middle if i==0 else .70*length
            w.panel(slot,z,3.3,top-z,REVEAL,.095)
            # Continuous flanking glazing keeps the balcony back walls
            # dark. Only occupied rooms use the apartment window shader.
            for a,b in ((0,slot-1.7),(slot+1.7,length)):
                w.panel((a+b)/2,z,b-a,top-z,curtain("5085a1"),.052)
            if m.detail:
                for side in (-1,1):
                    w.box(slot+side*1.72,z,.14,1.28,top-z,SLATE,.58)
            if m.detail:
                for j in range(1,round(length/4.4)):
                    w.panel(j*length/round(length/4.4),z,.14,top-z,metal("64869a"),.101)
        for f in range(stories):
            level = z+pitch*f
            w.panel(middle,level,length,.52,SILVER,.23)
            if m.detail:
                w.panel(middle,level+.54,length,.16,SLATE,.17)
                if length>20:
                    w.box(slot,level,3.62,1.41,.42,SILVER,.68)
                    w.panel(slot,level+.44,3.45,1.05,glass("89a7b6"),1.37)
                    w.panel(slot,level+1.5,3.49,.13,SILVER,1.4)
        if length>20:
            w.panel(.34,z,.48,top-z,SLATE,.16)
            w.panel(length-.32,z,.35,top-z,SILVER,.16)
    if m.detail:
        # Shallow ledges at both narrow corners give the stacked profile.
        for idx in (1,len(ring)-1):
            w = m.walls(ring)[idx]
            for f in range(stories):
                w.box(w.length/2,z+f*pitch,w.length+.35,1.22,.42,SILVER,.54)
                w.panel(w.length/2,z+f*pitch+.49,w.length,.9,glass("768e9b"),1.09)
    return top


def crown(m,z):
    m.prism(PENTHOUSES,z,269.7,silvered("354f65"),cap="525f64")
    # Tall inner grating behind the outer silver fins.
    m.prism(scale(PENTHOUSES,.945,-3,-4),269.7,278.6,glass("253c50"),cap="526471")
    inner = scale(PENTHOUSES,.78,-3,-4)
    m.prism(inner,277.9,278.74,"52616b",cap="88969b")
    m.box(-4,-3,278.74,12,9,.21,metal("879499"),bottom=False)
    m.box(-4,-3,278.95,7,4,.15,"606c71",bottom=False)
    for i,w in enumerate(m.walls(PENTHOUSES)):
        length = w.length
        n = max(2,round(length/1.85))
        for j in range(n):
            u = length*(j+.5)/n
            if m.detail:
                w.box(u,z,.36,.56,279.1-z,SILVER,.18)
            else:
                w.panel(u,z,.41,279.1-z,SILVER,.22)
        for level in (z+.1,264.6,269.6,273.2,276.1,278.52):
            w.panel(length/2,level,length,.47,SLATE if level<269 else SILVER,.52)
        if i in (0,2,3):
            w.panel(length/2,269.7,length-.55,.23,lit("89c4d8"),.55)
    for x,y in ((-17,10),(12,-13)):
        m.light(x,y,278.9,2.2,"ff6048",True)


def build(m):
    garden(m)
    offices(m)
    z = apartments(m,HOMES,102.65,24)
    # The northeast shoulder breaks away before the smaller upper shaft.
    m.prism(scale(PENTHOUSES,.955,-3,-4),z,z+3.15,REVEAL,cap=False)
    m.box(15,2,z,4,19,1.2,SLATE,top="8ea2aa",bottom=False)
    m.box(-2,14,z,21,4,1.1,SLATE,top="8ea2aa",bottom=False)
    z = apartments(m,PENTHOUSES,z+3.15,13)
    crown(m,z)
