"""Metropolitan Center Torre II · San Pedro Garza García, Nuevo León."""
from art import glass, glow, metal, silvered, warm


PLACE = dict(
    name='Metropolitan Center Torre II',
    at=[-100.3332014, 25.6496816],
    angle=-17,
    group='building',
    view=[-8.03, 14.44, 87.02, 17.67, 59, 44],
    detail=87,
    replace=[[[-39.45, -19.33], [16.6, -16.99], [16.6, 45.68], [-39.45, 45.68]]],
    lot={'ground': [[-40.26, -20.3], [17.45, -17.83], [17.45, 46.36], [-40.26, 46.36]],
     'surface': 'plaza'},
)


EDGE = metal("e5e2d7")
GLAZING = glass("154768")
SMOKE = glass("273c49")
SILL = silvered("526a79")
ALLOY = "8b989f"


def podium(m):
    # Eastern end of the common base. The south face has the continuous
    # parking vents. The north side meets the hotel at an expansion joint.
    base = PLACE["replace"][0]
    m.prism(base, 0, 21.83, "c6bcb0", "c6bda8")
    for i,w in enumerate(m.walls(base)):
        mid = w.length/2
        if i == 2:
            for z in (4.37,8.61,12.85,17.09,21.33):
                w.panel(mid,z,w.length,.42,"b8af9f",.07)
            continue
        for floor in range(5):
            z = .42+4.24*floor
            if i == 0 or (floor > 1 and i == 1):
                w.row(6,z+1.21,1.86,(w.length-12.52)/6,SMOKE,margin=.31,out=.07)
                if m.detail:
                    for j in range(6):
                        s = .31+(j+.5)*(w.length-.62)/6
                        w.panel(s,z+1.96,(w.length-12.52)/6,.13,"8d8881",.16)
            else:
                w.panel(mid, z+.24, w.length-.42, 3.49, SMOKE, .09)
                w.panel(mid, z+3.73, w.length-.05, .21, "927451", .19)
                if m.detail:
                    w.row(26, z+.24, 3.58, .14, "c3b498", out=.26)
        if i == 3:
            # Retail steps and planting return to the central terrace.
            for z in (4.17,8.47,12.69):
                w.box(39.36, z, 39.2, .52, .61, "806244", .28)
                w.panel(39.36, z, 38.92, .13, glow("e8ab69"), .58)
            for j in range(5):
                w.panel(22.5+j*7.4, .54, 2.13, 3.15, warm("6f6656"), .16)
                if m.detail:
                    w.box(23.75+j*7.4, 12.86, 6.17, .48, 6.89,
                          "547044" if j%2 else "638549", .3)
            w.box(12.01, 4.26, 16.6, .97, .74, EDGE, .21)
            m.light(*w.xy(12.01,.9), 4.15, 6.52, "ffc88c")
    # Planted amenity deck. Keep the service slots clear on the south side.
    for x,y,width,depth in ((-36.57,15,3.2,57),(-25.19,42.58,19.7,3.7),
                            (-25.4,14.07,13.2,4.37),(2.4,41.96,24.3,4.23)):
        m.box(x,y,21.81,width,depth,.64,"bfa980",top="728b52")
        for i in range(3 if width > depth else 6):
            t = (i+.5)/(3 if width>depth else 6)-.5
            m.tree(x+t*width if width>depth else x,y if width>depth else y+t*depth,
                   22.42,4.41+(i%3)*1.15,"palm")
    m.box(-24.78,-6.19,21.78,13.27,15.73,4.52,SMOKE)
    m.box(-24.78,-6.19,26.24,14.44,16.84,.49,EDGE)
    m.box(-6.44,23.19,21.82,16.2,13.16,5.38,"b5ab9c")
    m.box(-6.44,23.19,27.16,16.62,13.38,.3,"c7c4b7")
    if m.detail:
        for i in range(4):
            m.box(-11.9+i*3.7,23.19,27.45,2.74,9.18,.27,"91abb3")
        for i in range(6):
            m.box(-31+i*1.17,22.16,25.77,.51,8.9,.34,"8a6b47")
        for x in (-31,-25.17):
            for y in (18.07,26.25):
                m.column(x,y,21.81,.22,3.98,"82715a",6)


def crest(m, wall, za, zb, skirt=False):
    n = 8 if m.detail else 3
    def edge(i, inset, out):
        t = i/n
        z = za+(zb-za)*t-5.6*t*(1-t)
        return wall.pt(wall.length*t, z-inset, out)
    for i in range(n):
        out = .88 if skirt else .095
        width = 1.74 if skirt else 1.27
        m.quad(edge(i,width,out), edge(i+1,width,out),
               edge(i+1,0,out), edge(i,0,out), EDGE)
        if skirt:
            a,b = edge(i,0,.065), edge(i+1,0,.065)
            p,q = edge(i,0,-1.79), edge(i+1,0,-1.79)
            m.quad((*a[:2],133.07), (*b[:2],133.07), b, a, GLAZING)
            m.quad(edge(i,0,out),edge(i+1,0,out),q,p,EDGE)
            m.quad(edge(i,width,.065),edge(i+1,width,.065),edge(i+1,width,out),
                   edge(i,width,out),ALLOY)
        else:
            p,q = edge(i,0,0),edge(i+1,0,0)
            a,b = edge(i,0,-.66),edge(i+1,0,-.66)
            m.quad((*p[:2],168.9), (*q[:2],168.9), q,p,GLAZING)
            m.quad((*b[:2],168.9),(*a[:2],168.9),a,b,"98a4a4")
            m.quad(p,q,b,a, EDGE)


def balcony(m, wall, s, width, start, levels, face):
    wall.panel(s, start, width, levels*3.71, SMOKE, .12)
    for i in range(levels):
        z = start+i*3.71
        wall.panel(s,z+.17,width,1.08,SILL,.38)
        if m.detail:
            wall.box(s,z,width,.66,.18,ALLOY,.21)
            wall.panel(s,z+1.32,.094,2.34,"9ca7a3",.24)
            wall.panel(s,z+1.24,width,.096,"9faaa7",.41)
        if (i+face) % 13 == 2:
            wall.panel(s-1.36,z+1.39,1.94,2.04,warm("71675d"),.27)


def rounded_loggias(m, side):
    # On the penthouse side, bowed balconies rise behind the diagonal belt.
    n = 9 if m.detail else 5
    x = -13.6 if side < 0 else 12.34
    arc = [(x+side*2.07*(1-(2*i/n-1)**2), side*(11.2*i/n-5.6))
           for i in range(n+1)]
    m.prism(arc, 135.83, 168.9, SMOKE, ALLOY, bottom=True)
    for i in range(9):
        z = 136.49+i*3.55
        for a,b in zip(arc,arc[1:]):
            w = m.wall(a,b)
            w.panel(w.length/2, z, w.length, .32, EDGE, .13)
            w.panel(w.length/2, z+.31, w.length, 1.03, SILL, .12)
            if m.detail:
                w.panel(w.length/2,z+1.31,w.length,.11,"a9b5b2",.14)


def build(m):
    podium(m)
    shaft = [(-15.28,-14.67), (13.67,-14.67), (13.67,14.58), (-15.28,14.58)]
    m.prism(shaft, 21.79, 133.91, GLAZING, "b5bcb9")
    # The smaller penthouse volume shares its western corner with the frame.
    head = [(-13.68,-13.42), (12.57,-13.42), (12.57,13.45), (-13.68,13.45)]
    m.prism(head, 133.84, 168.96, GLAZING, "aeb8b7")
    peaks = (181,172.37,181,172.37,181)
    sills = (133.84,142.74,133.84,142.74,133.84)
    for j,(w,h) in enumerate(zip(m.walls(shaft),m.walls(head))):
        mid = w.length/2
        topmid = h.length/2
        w.panel(mid, 21.98, w.length-.9, 111.81, glass("1d5674"), .05)
        for row in range(29):
            for bay in range(12):
                s = (bay+.5)*w.length/12
                if j in (0,2) and 2.2 < abs(s-mid) < 11.22:
                    continue
                if j in (1,3) and abs(s-mid) < 4:
                    continue
                if (row*19+bay*13+j*5+row*bay*3) % 47 < 6:
                    w.panel(s,23.19+row*3.71,1.8,1.9,warm("4f6875"),.13)
        if j in (0,2):
            for d in (-1,1):
                balcony(m,w,mid+6.76*d,6.77,22.02,30,2*j+d)
            balcony(m, h, topmid, 5.42, 136.44, 8, 7+j)
        else:
            balcony(m,w,mid,6.46,22.02,30,3*j)
            for d in (-1,1):
                for i in range(6):
                    w.panel(mid+d*8.8,31.19+i*18.55,11.1,1.47,EDGE,.16)
        if m.detail:
            w.row(14,22.01,111.77,.072,"46667b",out=.09)
            h.row(13,133.91,34.78,.09,"345970",out=.09)
            for i in range(30):
                w.panel(mid,25.31+i*3.71,w.length-.41,.084,"173950",.096)
            for i in range(9):
                h.panel(topmid,137.31+i*3.71,h.length-.27,.085,"153a55",.096)
        # The white lower frame dips into the crease above the last floor.
        crest(m,w,sills[j],sills[j+1],True)
        crest(m,h,peaks[j],peaks[j+1])
        x,y = shaft[j]
        u,v = head[j]
        m.box(x,y,21.75,1.28,1.31,sills[j]-21.75,EDGE)
        m.box(u,v,133.86,1.07,1.12,peaks[j]-133.86,EDGE)
        if j in (0,2):
            m.light(u,v,180.96,1.41,"ff7055",bulb=True)
    for side in (-1,1):
        rounded_loggias(m,side)
    m.box(-1.14,.7,168.93,10.46,13.28,4.93,"a6b0af",top="d2d0c5")
    if m.detail:
        for x in (-9.1,7.51):
            for y in (-7.11,-2.37,2.37,7.11):
                m.box(x,y,168.92,4.15,4.01,1.85,"bfbbb1")
                m.column(x,y,170.71,1.55,.43,"637578",10)
