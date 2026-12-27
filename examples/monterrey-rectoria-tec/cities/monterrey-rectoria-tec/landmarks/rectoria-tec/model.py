"""Rectoría del Tecnológico de Monterrey · Monterrey, Nuevo León."""
from art import ashlar, clear_glass, glass, lit, metal, rectangle, silvered, warm


PLACE = dict(
    name='Rectoría del Tecnológico de Monterrey',
    at=[-100.29085, 25.65145],
    angle=-90,
    group='building',
    view=[1.88, -3.11, 2.24, 19.69, 69, 125],
    detail=78,
    replace=[[[-16.67, -25.38], [16.67, -25.38], [16.67, 6.9], [17.16, 6.9], [17.16, 18.6],
      [16.67, 18.6], [16.67, 23.83], [-16.67, 23.83], [-16.67, 18.6], [-17.16, 18.6],
      [-17.16, 6.9], [-16.67, 6.9]]],
    lot={'ground': [[-17.53, -26.24], [17.53, -26.24], [17.53, 6.04], [18.02, 6.04],
                [18.02, 19.46], [17.53, 19.46], [17.53, 24.69], [-17.53, 24.69],
                [-17.53, 19.46], [-18.02, 19.46], [-18.02, 6.04], [-17.53, 6.04]],
     'surface': 'plaza'},
)


# Point the entrance west. Positive X is the side facing the CETEC.
BASE = "cbb9a5"
TRIM = "ede8db"
RIM = "ded1bd"
ASH = ashlar("a6998c")
PINK = ashlar("b9a38f")
SHADE = "695f56"
IRON = metal("685e52")
STEEL = metal("adadab")
GRANITE = "72675b"
FIN = "edece5"
SILL = "d9d9d0"
LIGHT = "ffdfa8"
ROOM = "a68363"
DARK = "514637"
FROST = silvered("49636b")
BLUE = glass("33525f")
LAMP = warm("566e73")
LOBBY = clear_glass("abdcd9")
WOOD = "a06e40"
GROUND = .36
MEZZ = 2.98
SOFFIT = 5.56
PARAPET = 13.6


def porch(m):
    # The little plinth belongs to the building. Leave the long approach open.
    if m.detail:
        for i in range(3):
            m.box(0, -19.32+.207*i, .12*i, 33.3-.404*i, 12.12-.41*i, .12, BASE)
    else:
        m.box(0, -18.98, 0, 33.32, 11.42, GROUND, BASE)
    for i in range(6):
        x = (i-2.5)*5.72
        m.beam((x,-23.22,GROUND), (x,-23.22,SOFFIT), .29, GRANITE,
               16 if m.detail else 7)
        if m.detail:
            for z in (GROUND, SOFFIT-.094):
                m.prism([(x+u,-23.22+v) for u,v in rectangle(0,0,.63,.63)],
                        z,z+.096, IRON)
    for y in (-15.56,-8.46,-1.36,5.74,12.84,19.94):
        for side in (-1,1):
            m.beam((14.22*side,y,0), (14.22*side,y,MEZZ), .277, GRANITE,
                   12 if m.detail else 6)
    # The split stair is visible through the new glass west wall.
    m.box(0, 2.4, 0, 22.04, 33.27, MEZZ, PINK)
    m.box(0, 2.91, MEZZ-.205, 32.55, 37.57, .207, SILL)
    m.box(0, 3.53, MEZZ, 33.12, 38.1, SOFFIT-MEZZ, ASH)
    m.box(0,22.568,MEZZ,33.12,.361,SOFFIT-MEZZ,SHADE)
    m.box(0,-15.32,.32,17.53,2.53,5.2,WOOD)
    for i in range(-8,9):
        m.box(i*1.01,-16.63,.4,.18,.159,5.11,ROOM)
    m.box(0,-16.77,.38,3.68,.166,2.32,LAMP)
    for sign in (-1,1):
        m.box(sign*11.24, -17.76, MEZZ-.255, 10.56, 5.98, .256, SILL)
        m.box(sign*6.55, -17.88, .31, .49, 5.79, 5.24, TRIM)
        m.box(sign*12.06, -17.11, MEZZ, 8.76, .17, 2.56, FROST)
        if m.detail:
            for j in range(6):
                m.box(sign*(8.01+1.525*j), -17.25, MEZZ, .065, .12, 2.56, SILL)
            m.box(sign*12.05,-17.24,4.51,8.73,.131,.08,FIN)
        if m.detail:
            for j in range(15):
                m.box(sign*(1.83+.298*j), -19.69, GROUND+j*.1746-.201,
                      .301, 1.46, .379, TRIM)
            for y in (-20.433,-18.937):
                def p(x,z):
                    return (sign*x,y,z)
                m.quad(p(1.68,.46),p(6.12,3.037),p(6.12,3.839),p(1.68,1.262),LOBBY)
                m.beam(p(1.68,1.266), p(6.12,3.845), .034, STEEL, 6)
                m.beam(p(1.68,.32),p(6.12,2.91),.19,FIN,5)
        else:
            m.beam((sign*1.63,-19.65,.48),(sign*6.14,-19.65,MEZZ),.22,TRIM,4)
        m.box(11.86*sign,-20.63,MEZZ,8.85,.075,2.52,LOBBY)
        # Continue the glazed mezzanine round the corner, up to the first fins.
        m.box(16.265*sign,-18.043,MEZZ,.09,5.15,2.54,LOBBY)
        for y in (-20.63,-17.99,-15.49):
            m.box(16.279*sign,y,MEZZ,.139,.108,2.55,SILL)
        m.box(7.46*sign,-18.79,.34,.093,4.1,2.67,LOBBY)
        m.box(16.262*sign,-17.98,5.447,.189,5.57,.117,TRIM)
        m.box(1.66*sign,-20.92,.36,.059,.103,2.45,STEEL)
        m.box(1.22*sign,-20.95,1.27,.05,.074,.55,IRON)
    w = m.wall((0,-20.83), (1,-20.83))
    w.panel(0, GROUND, 14.84, SOFFIT-GROUND, LOBBY)
    w.box(0, 2.76, 3.38, .085, .118, STEEL, .086)
    for i in range(-4,5):
        if m.detail or abs(i)==4:
            w.box(i*1.836, GROUND, .032, .062, 5.16, STEEL, .08)
    for x in (-7.23,0,7.23):
        m.light(x,-21.47,2.21,4.85,"ffad45")
    for x in (-11.48,-6,-1.95,1.95,6,11.48):
        if m.detail:
            m.box(x,-21.568,5.524,.108,.108,.052,lit(LIGHT))
        m.light(x,-21.568,5.14,6.89,"ffc16a")
    for x in (-4.22,0,4.22):
        m.light(x,-19.67,2.84,6.38,"ffbd56")


def west_frame(m):
    # Leave the entire 32.4 × 7 m field free of the protected relief.
    w = m.wall((0,-24.33), (1,-24.33))
    w.box(0, SOFFIT, 33.37, .53, 8.02, RIM, .082)
    w.panel(0, 5.96, 32.58, 7.21, SHADE, .376)
    if m.detail:
        for i in range(18):
            for j in range(4):
                color = ("c9b295","cdb89f","c7b398","ccb697")[(i+3*j+i*j)%4]
                w.panel((i-8.5)*1.8, 6.065+j*1.75, 1.8, 1.75, color, .424)
        for i in range(1,18):
            x = (i-9)*1.8
            m.wire(w.pt(x,6.07,.456), w.pt(x,13.055,.456), .014, GRANITE)
        for j in range(1,4):
            y = 6.068+j*1.75
            m.wire(w.pt(-16.2,y,.456), w.pt(16.2,y,.456), .014, GRANITE)
        for y in (6.02,13.08):
            w.box(0,y,32.56,.109,.048,BASE,.421)
        for i in range(-10,11):
            for z in (5.58,13.15):
                w.panel(i*1.56, z, .014, .337, GRANITE, .373)
    else:
        w.panel(0, 6.06, 32.4, 7, "cdb69d", .425)
    w.box(0, 13.52, 33.46, .812, .101, IRON, .03)
    w.box(0, 5.55, 33.1, .69, .096, TRIM, .018)


def ribbon(m, side, y0, y1, z, h, n, split=False):
    w = m.wall((16.59*side, 0), (16.59*side, side))
    a, b = side*y0, side*y1
    c, span = .5*(a+b), abs(b-a)
    w.panel(c, z, span, h, BLUE)
    if m.detail:
        for i in range(n):
            if i%11 in (1,2,7):
                w.panel(a+(b-a)*(i+.5)/n, z+.09, span/n-.08, h-.18, LAMP, .064)
            elif i%6 in (1,3):
                w.panel(a+(b-a)*(i+.5)/n, z+.09, span/n-.08, h-.18, FROST, .064)
    for t in [z,z+h-.105]+([z+.5*h-.052] if split else []):
        w.box(c, t, span+.18, .561, .107, FIN, .239)
    count = n if m.detail else n//3
    for i in range(count+1):
        w.box(a+(b-a)*i/count, z+.107, .121, .53, h-.21, SILL, .249)
    if m.detail:
        w.box(c, z-.058, span+.26, .553, .066, STEEL, .233)


def east_stair(m, side):
    # Cantilevered stair at the back of each narrow finned elevation.
    m.box(side*14.96, 14.35, 0, 2.18, 8.13, 13.75, PINK)
    w = m.wall((side*16.087,0), (side*16.087,side))
    m.box(16.446*side,6.52,0,1.374,1.24,.211,BASE)
    for j,z in enumerate((.211,MEZZ,SOFFIT,9.45)):
        h = (MEZZ,SOFFIT,9.45,13.35)[j]-z
        begin, end = (7.1,15.68) if j%2==0 else (15.68,7.1)
        a, b = (side*16.48,begin,z+.012), (side*16.48,end,z+h)
        if m.detail:
            for i in range(21):
                y = begin+(end-begin)*(i+.5)/21
                m.box(16.446*side,y,max(.003,z+h*(i+1)/21-.264),1.32,
                      abs(end-begin)/21+.013,.263,SILL)
            for level in (.076,.59,.985):
                m.wire((17.098*side,begin,z+level),
                       (17.098*side,end,z+h+level),.031,STEEL)
            for i in range(6):
                y = begin+(end-begin)*i/5
                m.beam((17.09*side,y,z+h*i/5), (17.09*side,y,z+h*i/5+.99),
                       .026,STEEL,4)
        else:
            m.beam(a,b,.193,TRIM,4)
        m.box(16.41*side, end+(1 if j%2==0 else -1)*.65,z+h-.191,
              1.36,1.33,.199,FIN)
        if m.detail:
            m.beam((16.025*side,begin,z), (16.025*side,end,z+h),.162,SILL,6)
        if m.detail:
            w.panel(side*14.27, z+.321, 1.9, h-.632, FROST)
    m.box(15.2*side,14.17,13.58,2.88,6.26,1.26,ASH)
    m.box(15.2*side,14.17,14.82,3.06,6.48,.146,SILL)
    if m.detail:
        for i in range(4):
            w.panel(side*(12.97+i*.79),13.96,.57,.58,FROST,.585)


def flanks(m):
    # Light filters in front of the old reading rooms.
    for side in (-1,1):
        for z in (6.48,10.31):
            ribbon(m,side,-20.73,8.52,z,2.36,26)
        ribbon(m,side,-15.14,6.65,3.22,2.15,21,True)
        east_stair(m,side)
        w = m.wall((side*16.59,0),(side*16.59,side))
        for z in (6.25,10.26):
            w.panel(20.34*side,z,3.94,2.58,BLUE)
            for i in range(4):
                w.box((18.39+i*1.3)*side,z,.169,.36,2.58,SILL,.113)
        w = m.wall((side*11.02,0),(side*11.02,side))
        for i in range(6):
            w.panel(side*(i*4.81-10.8),.464,4.52,1.96,FROST)
            if m.detail:
                w.box(side*(i*4.81-10.8),.415,.069,.082,2.18,STEEL,.105)
        if m.detail:
            for y in (-14.3,5.6,17.6):
                m.light(side*12.03,y,2.51,3.86,"fbdfb0")


def east_grid(m):
    # Deep regularly framed windows behind the east gallery.
    back = m.wall((0,22.76),(-1,22.76))
    for i in range(10):
        back.box((i-4.5)*3.64, 2.87, .224, 1.07, 10.7, SILL, .458)
    for z in (2.86,5.36,9.27,13.33):
        back.box(0,z,33.12,1.214,.242,TRIM,.458)
    for j,z in enumerate((3.06,5.57,9.47)):
        h = (2.3,3.7,3.86)[j]
        for i in range(-4,5):
            tint = (FROST,LAMP,BLUE,BLUE,BLUE)[(3*j+i)%5]
            x = 3.64*i
            back.panel(x,z,3.55,h,tint)
            if m.detail:
                back.box(x,z+.065,3.52,.31,.67,ASH,.18)
                back.box(x,z+.62*h,3.5,.12,.072,STEEL,.117)
                for s in (-1,0,1):
                    back.box(x+.849*s,z+.721,.057,.122,h-.71,STEEL,.107)
    for i in (-1,0,1):
        m.box(7.1*i,20.945,0,6.89,4.5,2.86,PINK)
        back.panel(i*7.1,.462,6.41,1.999,LAMP if i==0 else BLUE,.486)
        if m.detail:
            for j in range(-2,3):
                back.box(i*7.1+j*1.1,.448,.063,.076,2.053,STEEL,.58)
    m.box(0,23.444,0,6.76,.71,.228,BASE)
    m.light(0,23.69,2.48,6.25,LIGHT)


def shell(m):
    # The lower center of the roof is also visible in the historical survey.
    floor = [(16.59,-24.17),(16.59,6.9),(15.83,6.9),(15.83,18.45),
             (16.59,18.45),(16.59,22.76)]
    shell = floor+[(-x,y) for x,y in reversed(floor)]
    m.prism(shell,SOFFIT,10.29,ASH,cap=SHADE,bottom=True)
    well = rectangle(0,5.02,15.5,10.56)
    m.sides(shell,10.29,shell,13.444,ASH)
    m.sides(well[::-1],10.29,well[::-1],13.444,SHADE)
    m.cap(shell,13.444,"9c9384",[well])
    for side in (-1,1):
        m.box(16.37*side,-8.71,13.42,.39,30.97,.173,TRIM)
        m.box(16.37*side,20.61,13.42,.39,4.23,.173,TRIM)
        m.box(7.79*side,5.01,13.42,.198,10.85,.16,BASE)
        m.box(0,5.02+5.32*side,13.42,15.69,.172,.16,BASE)
        m.box(side*7.69,5.02,10.44,.046,9.36,2.33,BLUE)
        if m.detail:
            for i in range(6):
                m.box(side*7.62,.42+1.86*i,10.48,.126,.086,2.56,STEEL)
            for i in range(4):
                m.box(side*10.32,-18.1+3.06*i,13.433,1.02,1.28,.084,SHADE,top=BASE)
    m.box(0,-23.99,13.426,33.15,.226,.17,TRIM)
    m.box(0,22.594,13.432,33.17,.326,.168,RIM)
    m.box(-5.26,13.18,13.414,3.7,4.72,2.174,ASH)
    m.box(-5.26,13.18,15.56,3.94,5.04,.24,TRIM)
    if m.detail:
        for sign in (-1,1):
            for i in range(5):
                m.box(-5.26+sign*1.869,11.78+.713*i,14.46,.09,.474,.708,IRON)
        for i in range(3):
            m.box(6+i*1.37,15.27,13.426,1.118,3.318,.437,SHADE,top=STEEL)
            for k in range(4):
                m.box(6+i*1.37,14.42+k*.55,13.851,.93,.181,.057,IRON)


def build(m):
    porch(m)
    shell(m)
    west_frame(m)
    flanks(m)
    east_grid(m)
