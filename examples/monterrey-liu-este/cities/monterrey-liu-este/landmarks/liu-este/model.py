"""LIU East · San Pedro Garza García, Nuevo León."""
from art import curtain, glass, metal, rectangle, silvered


PLACE = dict(
    name='LIU East',
    at=[-100.3220747, 25.6428388],
    angle=-6.5,
    group='building',
    view=[-5.29, -9.92, 82.64, 17.76, 60, 154],
    detail=87,
    replace=[[[-34.48, -16.35], [30, -30.3], [30, 18.82], [-34.48, 19.4]]],
    lot={'ground': [[-34.78, -54.55], [-7.36, -59.9], [-7.36, -36.72], [30.55, -36.72],
                [30.55, -27.11], [30.85, 19.82], [-34.78, 20.35]],
     'surface': 'plaza'},
)


SAND = "d8c29f"
SILVER = metal("abc0cc")
PALE = "dfdbc9"
GLASS = glass("45637a")
DARK = glass("233a4e")
RAIL = silvered("789db1")


def plaza(m):
    # The lower planted terrace reaches toward KOI. Only the taller portion
    # of the common service deck continues east under the office shaft.
    garden = [(-34.37,-53.93), (-7.82,-59.21), (-7.82,-36.19), (30.04,-36.19),
              (30.04,19.12), (-34.37,19.69)]
    terrace = [(-34.19,-16.79), (29.87,-30.27), (29.87,18.85), (-34.19,19.45)]
    m.prism(garden, 0, 11.82, "c9c7be", "dad7ca")
    m.prism(terrace, 11.81, 14.5, "d1d2c7", "dedacd")
    for k, wall in enumerate(m.walls(garden)):
        mid = wall.length/2
        if k == 4:
            wall.panel(mid, .27, wall.length-2.1, 10.87, "566b77", .11)
            for j in range(12 if m.detail else 5):
                wall.panel(mid, .64+j*(10.2/(11 if m.detail else 4)), wall.length-1.5,
                           .19 if m.detail else .44, SILVER, .22)
        else:
            for i in range(3):
                wall.panel(mid, 1.52+i*3.11, wall.length-.8, 1.56, DARK, .106)
        if m.detail:
            wall.row(max(2, round(wall.length/3.8)), .51, 11.2, .31, "e1ddcc", out=.29)
    for a, b in ((-22, -43), (-16,-48), (-11,-39), (0,-31), (18,-33)):
        m.tree(a, b, 12.14, 4.1)
    plant = [[(-33.2,-52.58),(-24.3,-54.25),(-12.22,-47.75),(-12.5,-40.1),(-18.79,-30.8),(-23,-29.15)],
             [(-20,-53.46),(-9.11,-56.95),(-8.69,-35.88),(28.23,-35.88),(28.23,-32.2),(-6.16,-26.5),(-15.43,-31.5)]]
    for ring in plant:
        m.prism(ring, 11.81, 12.22, "a5a18c", "779957")
    for side in (-1, 1):
        m.box(side*24.58,-1.99,14.5,5.77,29.9,.62,"b6b9a3",top="799558")
        if m.detail:
            for y in (-12.87,-3.55,6.86):
                m.tree(side*24.58, y, 15.11, 4.36)
    m.box(-6.56,18.29,0, 11.3,2.89,13.02, DARK)
    m.box(-6.56,19.78,1.13, 9.2,.16,8.43, glass("3a5663"))
    m.box(-6.56,19.84,8.59, 11.2,.47,.44, SILVER)
    if m.detail:
        for x in (-10.72,-8.02,-5.12,-2.43):
            m.box(x,19.88,1.14,.22,.16,10.37,SILVER)
    for x in (-10, -3.44):
        m.light(x,19.88,5.57,7.46,"ffce90")
    m.box(0,0,14.46, 29.17,25.78,6.38, GLASS)
    m.box(-2.23,-15.1,19.44, 17.55,7.8,.52, SILVER)
    for x in (-9.05,4.53):
        m.column(x,-17.91,14.47,.37,5.2,"ddd9ca", 7)
        m.light(x,-17.44,18.05,6.44,"ffd29b")


def offices(m):
    # Full-width office glazing with a dark off-axis stack on the street side.
    body = [(-16.38,-14.53),(16.38,-14.53),(16.38,14.53),(-6.99,14.53),
            (-6.99,11.68),(-11.56,11.68),(-11.56,14.53),(-16.38,14.53)]
    m.prism(body, 20.6, 93.16, curtain("4f779a"), "b3bec1", bottom=True)
    for i, wall in enumerate(m.walls(body)):
        mid = wall.length/2
        if i in (3, 4, 5):
            wall.panel(mid,20.67,wall.length,72.35,DARK,.09)
        elif m.detail:
            wall.row(max(2,round(wall.length/1.77)),20.73,72.16,.085,"92a4b2",out=.071)
        if i % 2 and i not in (3, 5):
            for sign in (-1, 1):
                wall.box(mid+sign*2.27, 20.61, 2.34,.51,72.5,SAND, out=.27)
        for j in range(18):
            z = 20.68+4.01*j
            wall.panel(mid,z,wall.length,.48,"304c61" if i%2 else "7090a5",.11)
            if m.detail:
                wall.panel(mid,z+.47,wall.length,.12,SILVER,.13)
    for i in range(18):
        z = 20.7+4.01*i
        m.box(-9.28,13.06,z,4.61,3,.32,"8d9699")
        if m.detail:
            m.box(-9.28,14.63,z+.3,4.5,.12,1.04,RAIL)
    m.box(0,0,92.92,33.46,29.92,.56,SILVER,top="bec7c5")


def homes(m):
    body = rectangle(0,0,27.82,24.26)
    m.prism(body, 93.41, 168.79, curtain("557c9c"), "8e9ea3")
    for i, wall in enumerate(m.walls(body)):
        mid = wall.length/2
        verticals = (-5.27,5.27) if i % 2 == 0 else (-2.21,2.21)
        for dx in verticals:
            wall.box(mid+dx,93.4,1.23 if i%2==0 else 1.96,.61,75.68,SAND,out=.26)
        if m.detail:
            wall.row(13,93.66,74.83,.092,"a0b0b9",out=.084)
        balconies = [(mid-11.77, 4.2), (mid, 5.62), (mid+11.77, 4.2)] if i%2==0 else [(mid-9.88,4.43),(mid+9.88,4.43)]
        for k in range(19):
            z = 93.57+3.94*k
            wall.panel(mid,z,wall.length,.57,"344e62",.14)
            if m.detail:
                wall.panel(mid,z+.57,wall.length,.134,SILVER,.167)
            for s, w in balconies:
                wall.box(s,z,w,1.96,.26 if m.detail else .42,PALE,out=.93)
                if m.detail:
                    wall.panel(s,z+.25,w,1.03,RAIL,1.86)
                    wall.panel(s,z+1.23,w,.09,SILVER,1.93)
                    if i%2==0 and s == mid:
                        wall.panel(s,z+.33,w,3.53,DARK,.23)
                        for dx in (-2.74,2.74):
                            wall.box(s+dx,z+.23,.155,1.98,3.84,GLASS,out=.91)
    m.box(0,0,168.37,32.36,28.82,.73,PALE,top="bfc8c4")
    m.box(1.19,.21,169.1,16.74,13.71,2.9,"a8acaa",top="c9cdc3")
    m.box(-5.39,9.58,169.1,14.67,2.41,1.79,"8a9b9c",top="c9cfc7")
    if m.detail:
        for x in (-12.52,12.52):
            for y in (-8.03,-2.74,2.55,7.84):
                m.column(x,y,169.1,1.9,.74,"adbab7",10,cap="637578")
        for i in range(8):
            m.box(-5.23+i*1.88,-1,171.99,1.26,9.41,.12,"afb9b7")


def build(m):
    plaza(m)
    offices(m)
    homes(m)
