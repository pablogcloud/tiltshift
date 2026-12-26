"""Torre Helicon · San Pedro Garza García, Nuevo León."""
from art import glass, silvered, metal, warm, lit, glow, rectangle, along


PLACE = dict(
    name='Torre Helicon',
    at=[-100.3244118, 25.6446807],
    angle=15,
    group='building',
    view=[5.44, -13.34, 72.47, 17.81, 60, 19],
    detail=87,
    replace=[[[-43, -24], [-35, -33], [-19, -40], [-9, -53], [-3, -64], [8, -69], [40, -38],
      [40, -26], [20, -5], [17, 17], [-10, 18], [-43, -14]]],
    lot={'ground': [[-45, -24], [-37, -35], [-20, -42], [-10, -55], [-4, -66], [8, -72],
                [42, -39], [42, -24], [22, -4], [19, 19], [-10, 21], [-45, -13]],
     'surface': 'plaza'},
    anchor=[-0.45, -5.3, 156.2],
)


# The garage turns diagonally across the site. The tower faces the
# northern approach. Its smaller, higher roof is offset to the south.
PARKING = [(-43,-24),(-35,-33),(-19,-40),(-9,-53),(-3,-64),(8,-69),
           (40,-38),(40,-26),(20,-5),(17,17),(-10,18),(-43,-14)]
TERRACE = [(-41,-20),(-32,-28),(5,-29),(4,-35),(-9,-45),(-3,-59),
           (8,-65),(37,-36),(36,-28),(26,-17),(17,-14),(16,15),
           (-9,16),(-36,-9)]
EDGE = metal("a6b4b5")
DARK = glass("132638")
GREEN = silvered("266066")


def slit_wall(m,ring,z,height):
    for i,w in enumerate(m.walls(ring)):
        width = w.length
        if width<4:
            continue
        if i in (1,6):
            w.panel(width/2,z,width-.38,height-.3,GREEN,.09)
            for j in range(1,8):
                w.panel(width/2,z+j*height/8,width-.39,.14,metal("355257"),.18)
        elif i in (2,3,7):
            for j in range(4):
                w.panel(width*.53,z+1.5+j*(height-2)/4,width*.47,.82,GREEN,.13)
        else:
            n = max(2,round(width/4.3))
            for j in range(n):
                k = j%2
                for f in range(2 if m.detail else 1):
                    bottom = z+height*(.03+.17*k+.44*f)
                    h = min(z+height-.45-bottom,height*(.29 if m.detail else .68))
                    w.panel((j+.5)*width/n,bottom,.48,h,DARK,.12)


def plinth(m):
    m.prism(PARKING,0,16.3,"d1d0c6",cap="afbab8")
    slit_wall(m,PARKING,0,16.3)
    m.prism(TERRACE,16.3,33.8,"e0dfd8",cap="c6c5b8")
    slit_wall(m,TERRACE,16.3,17.5)
    # Dark openings at the lower parking access.
    for j in (0,4):
        w = m.walls(PARKING)[j]
        w.panel(w.length*.5,.08,7.65,4.1,DARK,.19)
        w.box(w.length*.5,4.2,8.4,.96,.32,EDGE,.41)
        m.light(*w.xy(w.length*.5,.53),3.9,7,"ffd8ac")
    # North-facing arrival and the elevated lift lobby on the garage.
    w = m.walls(PARKING)[9]
    w.panel(13.1,.12,20,10.8,silvered("325361"),.28)
    w.panel(13.1,.12,9.28,4.9,warm("987e58"),.4)
    w.box(13.1,5,15.5,2.05,.4,EDGE,.52)
    for x in (-8,4):
        m.light(x,17.96,4.91,8,"ffc78a")
    if m.detail:
        w.row(13,.13,10.45,.11,EDGE,margin=3.36,out=.51)
        for a in m.walls(TERRACE):
            a.box(a.length*.5,33.8,a.length,.23,.64,EDGE,.02)
        for x,y in ((-24,-20),(11,-48),(22,-30)):
            m.box(x,y,33.8,5.7,3.2,1.7,"a6ada9",top="d9d9d2",bottom=False)
            for j in (-1,0,1):
                m.box(x+j*1.7,y,35.5,1.16,2.5,.19,"6e7977",bottom=False)
    m.box(.55,1,33.8,21,19,9.47,silvered("304858"),bottom=False)
    m.box(-1,-8.9,33.8,9,1.24,6.2,warm("8e8375"),bottom=False)
    m.box(-1,-11.3,40,14,6.55,.62,EDGE,top="687b82")
    for x in (-11.5,-4,4,11.5):
        m.box(x,-13.6,33.8,.65,.78,17.3,"c1c4c1",bottom=False)
    m.box(0,-13.6,43.15,24,.69,.45,EDGE)
    m.light(-1,-12.8,39.85,9.4,"efd2a1")


def offices(m):
    # Main black glass slab, 20 deep office bands and a smaller glazed
    # projection at the eastern return.
    block = rectangle(.7,1.2,26.8,23.2)
    m.prism(block,43.1,128.05,silvered("203747"),cap="616b72",bottom=True)
    for i,w in enumerate(m.walls(block)):
        length = w.length
        for j in range(20):
            z = 43.1+4.235*j
            w.panel(length/2,z,length,.91,DARK,.115)
            if j in (3,12,18) and i!=0:
                a = (.23,.47,.74)[(j+i)%3]
                w.panel(a*length,z+1.19,7.65,2.46,warm("80837b"),.17)
            if m.detail:
                w.panel(length/2,z+3.85,length,.12,metal("40535d"),.125)
        if m.detail:
            count = round(length/1.8)
            for k in range(count):
                w.panel((k+.5)*length/count,43.1,.106,84.55,metal("263e4a"),.23)
    m.box(12.56,8.04,82.4,5.83,8.4,13.25,DARK,top="54616a")
    w = m.wall((15.49,3.84),(15.49,12.24))
    for k in range(5):
        w.panel(.84+1.68*k,82.85,1.57,12.38,silvered("456276"),.12)
    if m.detail:
        for z in (86.52,90.72):
            w.panel(4.2,z,8.4,.15,EDGE,.24)
    # The thin canopy floats above, exposing the underside and posts.
    m.box(-.2,6.49,132.13,29.44,17.8,.91,metal("b9b4a7"),top="8c9293")
    m.box(-.2,6.48,132.07,29.1,17.66,.14,glow("cba677"))
    for x in (-12.3,11.9):
        m.column(x,8.6,128.05,.28,4.1,EDGE,8)
    if m.detail:
        for y in (-1,3,7,11):
            m.box(-.2,y,131.88,29.1,.14,.21,EDGE)
        for x in (-12.35,13.7):
            m.box(x,5.65,128.06,.2,13.51,1.15,glass("6b8c95"))
        m.box(.51,12.46,128.06,26,.21,1.15,glass("6b8c95"))


def spine(m):
    # Sloping toes terminate in a triangulated soffit over the columns.
    # Tall irregular pale panels line the blade and remain brighter than
    # the black glass to either side. Its upper screen alone is illuminated.
    base = [(-14.46,-19.2,53.3),(14.05,-19.2,53.3),
            (14.05,2.1,46.16),(-14.46,2.1,46.16)]
    edge = [(-14.46,-9.54,155.8),(14.05,-9.54,155.8),
            (14.05,-1.19,155.8),(-14.46,-1.19,155.8)]
    m.quad(*base[::-1],metal("89969a"))
    m.quad(*edge,metal("9ca7aa"))
    for i in range(4):
        k = (i+1)%4
        m.quad(base[i],base[k],edge[k],edge[i],glass("76909e"))
        n = (17 if i%2==0 else 6) if m.detail else (9 if i%2==0 else 3)
        dx,dy = ((0,-.12),(.12,0),(0,.12),(-.12,0))[i]
        def pt(s,t):
            x,y,z = along(along(base[i],base[k],s),along(edge[i],edge[k],s),t)
            return (x+dx,y+dy,z)
        for j in range(20):
            if i==2 and j<15:
                continue
            for u in range(n):
                index = (3*u+u*u+5*j+(j//3)+i)%7
                color = ("627c8c","b2c4c6","88a0a9","9db1b8","6e91a0","c3cece","92acb8")[index]
                tint = (lit(color) if index in (1,4) else glow(color)) if j>=15 else glass(color)
                a,b = (u+.025)/n,(u+.975)/n
                c,d = (j+.05)/20,(j+.959)/20
                m.quad(pt(a,c),pt(b,c),pt(b,d),pt(a,d),tint)
    south_glass(m)
    if m.detail:
        for i in range(7):
            a = along(base[0],base[1],i/7)
            b = along(base[3],base[2],(i+1)/7)
            m.beam(a,b,.13,EDGE,5)
    for x in (-13.15,12.9):
        m.box(x,-5.3,155.8,1.31,7.4,.4,EDGE,bottom=False)
        m.light(x,-5.2,156.2,2.32,"ff4939",True)


def south_glass(m):
    # The office envelope intersects the tilting blade. The lower white
    # panel remains exposed above the columns on the parking elevation.
    def panel(a,b,z,t,color,relief=.28):
        def corner(x,h):
            y = -19.2+9.66*(h-53.3)/102.5-relief
            return (x,y,h)
        m.quad(corner(a,z),corner(b,z),corner(b,t),corner(a,t),color)
    panel(-10.16,13.06,73.36,127.84,silvered("233848"))
    for k in range(13):
        level = 73.4+k*4.19
        panel(-10.16,13.06,level,level+.91,DARK,.41)
        if k in (2,10):
            x = 4.15 if k==2 else -6.44
            panel(x,x+4.28,level+1.32,level+3.47,warm("849083"),.43)
    if m.detail:
        for i in range(14):
            left = -10.16+1.776*i
            panel(left,left+.109,73.36,127.86,metal("354a59"),.49)


def build(m):
    plinth(m)
    offices(m)
    spine(m)
