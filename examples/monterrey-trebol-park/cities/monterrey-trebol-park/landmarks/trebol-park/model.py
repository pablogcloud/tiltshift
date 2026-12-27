"""Trébol Park · San Pedro Garza García, Nuevo León."""
from math import cos, pi, sin, sqrt
from art import circle, floodlit, glass, lit, metal, scale, silvered, warm


PLACE = dict(
    name='Trébol Park',
    at=[-100.33278315, 25.65220285],
    angle=-27.55,
    group='building',
    view=[-0.08, -15.86, 37.75, 18.07, 57, 14],
    detail=87,
    replace=[[[-52, 20], [-47, 11], [-59, 10], [-47, -7], [-45, -18.9], [-41, -19], [-36, -13],
      [-31, -19], [-26, -17], [-22, -6], [-13, 5], [-19, 9], [-16, 17]],
     [[18, 16], [19, 7], [11.7, 6], [26, -24.5], [30, -24.5], [34, -17], [42, -23],
      [59.15, 1.1], [49.4, 4.48], [54.54, 13.86]],
     [[-19, 28], [-10.3, 7.8], [9.4, 6.3], [15.02, 20.43], [11.85, 23.15]],
     [[-60.45, -45], [-55, -54], [-45, -57.4], [-36.3, -52], [-33, -42], [-37, -34],
      [-48, -31.5], [-57, -36]],
     [[25, -51], [28, -59], [38, -65], [46, -64], [52, -54], [50, -43], [40, -39],
      [30, -41]]],
    lot={'ground': [[-66, -30], [-63, -54], [-53, -63], [-28, -66], [-23, -74], [5, -78],
                [18, -74], [36, -75], [55, -67], [61, -53], [62, 6], [56, 18], [41.2, 18.6],
                [17.9, 24.2], [15, 26], [-20.5, 31], [-21.96, 28.78], [-38.1, 22.77],
                [-51, 23], [-62, 13]],
     'surface': 'plaza'},
    anchor=[0, -12, 42],
)


STONE = "d2cfbf"
WALL = "b5b2a8"
EDGE = metal("566571")
WASH = floodlit("d5d1c5")
BLACK = glass("273543")
REVEAL = glass("162632")
BLUE = silvered("668492")
PAVER = "d7d6cc"


def tower(m, x, y, r, height, hotel):
    # Both towers have three independent corner cores. Their paired concrete
    # blades project beyond the mullioned glass to leave a deep vertical slot.
    u, v = r*sqrt(3)/2, r*.5
    body = [(x,y-r),(x+u,y+v),(x-u,y+v)]
    glass_top = height-3.63
    m.prism(body, 5.14, glass_top, BLACK, "747e84")
    for i, wall in enumerate(m.walls(body)):
        length = wall.length
        floors = 25 if hotel else 21
        spacing = (glass_top-9.8)/floors
        for j in range(floors):
            level = 9.8+j*spacing
            wall.panel(length/2, level, length, spacing*.29, "222e3b", .07)
            if m.detail:
                wall.panel(length/2, level+.06, length, .1, EDGE, .13)
            if (j*7+3*i+int(hotel))%13 in (0,3,6):
                bay = 1+(j*5+i*3)%9
                for k in range(1+int((j+i)%5 == 0)):
                    wall.panel(length*(bay+k+.5)/12,level+spacing*.38,length*.073,spacing*.52,
                               warm("45505b"),.12)
        if m.detail:
            wall.row(18,5.4,glass_top-5.41,.128,"364655",out=.16)
            for k in range(7):
                wall.box(length*(k+.5)/7,5.42,.13,.44,glass_top-5.66,"344151",out=.21)
        for end in (0,1):
            run = length if end else 0
            d = 1 if end else -1
            top = height if end else height-1.34
            wall.box(run+d*1.36,5.21,5.12,1.66,top-6.35,REVEAL,out=-.76)
            wall.box(run+d*3.75,5.18,5.59,1.47,top-5.54,STONE,out=-1.16)
            wall.box(run+d*2.52,4.91,8.35,1.22,top-4.91,WASH,out=.44,top="dfded5")
            if m.detail:
                wall.box(run+d*6.58,5.32,.24,1.61,top-5.41,STONE,out=.35)
                for j in range(1,13):
                    wall.panel(run+d*2.52,5.53+j*6.77,8.21,.077,"bcbdb4",1.1)
                wall.panel(run-d*1.62,6,.31,top-7,WALL,1.11)
            if end:
                m.column(*wall.xy(run+d*5.81,.43),top-.01,.26,.39,lit("f35347"),6)
    m.prism(scale(body,.93,x,y),glass_top-.08,glass_top+.31,EDGE,"616f72")
    if hotel:
        # Daylight through a triangular lattice above the atrium between the hotels.
        atrium = scale(body,.71,x,y)
        m.prism(atrium,glass_top+.3,glass_top+.83,EDGE,BLUE)
        if m.detail:
            a, b, c = atrium
            for start, p, q in ((a,b,c),(b,c,a),(c,a,b)):
                for i in range(1,9):
                    def pt(end):
                        return (start[0]+(end[0]-start[0])*i/9,
                                start[1]+(end[1]-start[1])*i/9,glass_top+.88)
                    m.beam(pt(p),pt(q),.078,"acb5b2",4)
    else:
        m.box(x,y,glass_top+.28,10,8,.84,"a4aaa5",top="b4b9b5")
        if m.detail:
            for dx in (-2.4,2.4):
                m.column(x+dx,y,glass_top+1.12,1.7,.36,"b5c0bc",10,cap="566668")


def pavilion(m, x, y, r):
    # Low circular commercial pavilions with rim canopies and split roof gardens.
    n = 28 if m.detail else 12
    m.column(x,y,0,r,5.59,WALL,n,cap=PAVER)
    m.column(x,y,5.57,r-.91,5.81,glass("354a52"),n,cap="83966b")
    m.column(x,y,10.93,r+.24,.51,STONE,n,cap="c8c9b8")
    m.column(x,y,11.41,r-.81,.21,"a8af9f",n,cap="7d935e")
    m.column(x,y,11.59,2.05,.48,STONE,12,cap="aab8ad")
    for k in range(5):
        a = k*2*pi/5
        m.box(x+(r*.44)*cos(a),y+(r*.44)*sin(a),11.7,r*.97,.68,.4,STONE,angle=a)
    m.light(x,y-r+1,7.95,8.9,"ffd39a")
    if m.detail:
        path = circle(x,y,r-.68,n)
        for i, side in enumerate(m.walls(path)):
            side.box(0,5.61,.19,.39,5.39,EDGE)
            if i%7 in (1,4):
                side.panel(side.length/2,5.85,side.length*.87,3.66,warm("536564"))
        for t in (.24,2.82,4.74):
            m.tree(x+6*cos(t),y+6*sin(t),11.61,3.27)


def court(m):
    front = [(-59.2,-52.77),(-50.6,-60.75),(-29,-60.1),(-19.8,-63.73),
             (16.99,-64.9),(36.84,-68.18),(52.74,-61.38),(58,-48.12),
             (58,-4.28),(53.2,15.4),(14.39,24.73),(-19.74,29.22),(-52.37,16.52),(-61.72,5.99)]
    m.prism(front,0,5.29,"c6c1b2",PAVER)
    for i in (0,3,5,6,7,11,12,13):
        side = m.walls(front)[i]
        side.panel(side.length/2,.64,side.length-.82,2.28,"697475",.11)
    # Stairs from the avenue. Retain the two planted side wedges and the median.
    for j in range(24 if m.detail else 8):
        count = 24 if m.detail else 8
        depth = 10.12/count
        z = (j+1)*5.31/count
        m.box(-.92,-73.32+(j+.5)*depth,0,31.94,depth+.054,z,STONE,top="e5e2d2")
    for x in (-17.2, -1.01, 15.4):
        m.beam((x,-73.04,.51),(x,-62.64,5.51),.33,STONE,5)
    for side in (-1,1):
        for x,y,w,d in ((11,-45.8,11.9,8.9),(14.1,-20.7,16,12.3),(26.7,-33.8,8.7,11.5)):
            m.box(side*x-2,y,5.28,w,d,.38,"b7b39d",angle=side*.47,top="829e5e")
        for x,y in ((14,-20.9),(18,-24.3),(25.7,-33.44),(14.3,-46.5)):
            m.tree(side*x-2,y,5.62,3.94)
    # Broad diagonal bands converge from the tower lobbies toward the stair.
    for sign in (-1,1):
        for a, b in (((-1,-62),(sign*30,-12)), ((sign*31,-51),(-1,-5))):
            side = m.wall(a,b)
            side.box(side.length/2,5.275,side.length,3.36,.08,"aaaead")
            if m.detail:
                for i in range(1,10):
                    side.box(side.length*i/10,5.344,.09,3.32,.043,"d4d3c7")
        bed = [(sign*4.31,-49.35),(sign*32.46,-55.2),(sign*23.78,-44.31),(sign*19.15,-44.16)]
        if sign < 0:
            bed.reverse()
        m.prism(bed,5.28,5.58,"cdc8b8","7d9b56")
        m.box(sign*13.74,-3,5.28,19.55,6.14,.51,"bbb8a8",top="75934f")
        for i in range(3):
            xg = sign*(6.24+i*6.33)
            m.tree(xg,-2.64,5.77,5.08)
            if m.detail:
                m.tree(sign*(11+i*5.11),-51.2,5.58,3.52)
                m.box(xg,-6.64,5.28,3.92,.82,.53,"bac0b8",top="937354")
                m.column(xg,-6.85,5.29,.09,2.65,"636c66",6)
                m.light(xg,-6.85,7.98,5.1,"ffd599",bulb=True)
        m.box(sign*29.17,-19.28,9.24,10.98,6.3,.57,EDGE)
        for dx in (-3.45,3.45):
            m.column(sign*29.17+dx,-21.87,5.28,.21,4.02,EDGE,6)
        m.light(sign*29.17,-20.42,8.11,7.1,"ffdb9a")
    # Central escalator pavilion, two shallow landings and a bridge across the plaza.
    x, y = -2.64, -30.18
    m.box(x,y,5.25,8.23,8.61,8.74,glass("667d80"))
    m.column(x,y,13.84,10.74,.47,EDGE,28 if m.detail else 12,cap=BLUE)
    for sign in (-1,1):
        m.box(x+sign*22.75,y,9.96,39.58,2.3,.48,EDGE)
        m.beam((x+sign*1.4,y-10.42,5.52),(x+sign*1.4,y-2.94,9.88),1.13,EDGE,4)
        for dx in (7.16,17.8,30.12):
            m.column(x+sign*dx,y,5.2,.17,4.92,"454e4e",6)
        m.light(x+sign*3.09,y-4.5,8.86,6.4,"f9d8ab")
    if m.detail:
        for i in range(-5,6):
            a = 1.76*i
            length = 2*sqrt(10.5**2-a*a)
            m.box(x+a,y,14.28,.18,length,.16,EDGE)
            m.box(x,y+a,14.28,length,.18,.16,EDGE)
        for k in range(12):
            a = pi*k/6
            m.column(x+8.73*cos(a),y+8.73*sin(a),5.28,.089,8.6,EDGE,5)
        for sign in (-1,1):
            for s in (-1,1):
                m.beam((x+sign*1.37+s*1.03,y-10.31,6.33),
                       (x+sign*1.37+s*1.03,y-2.84,10.71),.074,"bac5bf",5)


def build(m):
    court(m)
    rear = [(-18.4,27.63),(-10.3,7.68),(9.11,6.28),(15.01,20.33),(11.42,22.81)]
    m.prism(rear,4.7,18.72,WALL,"c0c0b6")
    for wall in m.walls(rear):
        for z in (5.51,10.01,14.49):
            wall.panel(wall.length/2,z,wall.length-.68,3.2,REVEAL,.067)
    for x,y in ((-46.84,-44.07),(38.54,-51.84)):
        m.box(x,y+19,5.29,16.34,31.83,4.83,glass("384953"),top="9d9f8e")
        m.box(x,y+19,9.89,17.27,32.8,.55,STONE,top="a5b294")
        m.box(x,y+23,10.39,11.78,17.53,2.18,BLACK,top="adb0a1")
        m.box(x,y+23,12.46,13.25,18.11,.41,STONE,top="c4c5bc")
        if m.detail:
            for j in range(8):
                m.box(x-7.92,y+4.2+j*4.08,5.29,.81,.44,4.99,STONE)
                m.box(x+7.92,y+4.2+j*4.08,5.29,.81,.44,4.99,STONE)
        pavilion(m,x,y,12.32)
    tower(m,-35.51,3.02,16.16,97.13,False)
    tower(m,35.11,-1.65,16.98,98.55,True)
