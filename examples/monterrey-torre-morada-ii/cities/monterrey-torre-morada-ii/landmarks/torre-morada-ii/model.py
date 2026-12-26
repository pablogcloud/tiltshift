"""Oficinas en el Parque II · Monterrey, Nuevo León."""
from art import along, glass, metal, silvered, warm, lit, glow


PLACE = dict(
    name='Oficinas en el Parque II',
    at=[-100.3771629, 25.6707694],
    angle=54,
    group='building',
    view=[-2.14, 8.24, 60.37, 18.35, 59, -20],
    detail=87,
    replace=[[[-25.8, 6], [-19, 2.8], [-8, -14.8], [9.35, -14.4], [19.2, 2.8], [26, 6], [25.6, 12.6],
      [20.1, 13.85], [15, 13.85], [14.5, 17.3], [20.3, 21.6], [12.5, 27.1], [8.8, 26.8],
      [-8.8, 21.2], [-16.6, 14.4], [-24.3, 13.7]]],
    lot={'ground': [[-19.78, 1.93], [-8.61, -15.93], [10.01, -15.51], [20.0, 1.94],
                [27.16, 5.31], [26.67, 13.51], [20.23, 14.97], [15.97, 14.97], [15.7, 16.8],
                [21.98, 21.45], [21.98, 21.79], [12.81, 28.25], [8.58, 27.91], [-9.36, 22.2],
                [-17.06, 15.48], [-25.24, 14.74], [-27.07, 5.36]],
     'surface': 'plaza'},
    anchor=[0, 9.8, 115],
)


# The long purple header is northwest of the low edge of the glazed rake.
# Its thin parapet is taller than the upper return in the 2017 survey.
RIDGE = 115
SILL = 84.4
UPPER = 101.1
FLOORS = 21
FRONT = -14.2
PLATE = [(-7.74,FRONT),(9.08,FRONT),(20.85,5.47),(-20.48,5.47)]
PURPLE = "70477d"
EDGE = metal("846391")
REVEAL = glass("30263b")
BRONZE = metal("b08e62")
DARK = silvered("273b44")


def glazed_faces(m):
    # The folded sides climb toward the raked glass roof. Vary the depth
    # of the horizontal spandrels, with thin vertical mullions at close range.
    pitch = (SILL-5.5)/FLOORS
    for side,w in enumerate(m.walls(PLATE)):
        if side==2:
            continue
        left = SILL if side in (0,1) else UPPER
        right = SILL if side in (0,3) else UPPER
        width = w.length
        m.quad(w.pt(0,4.8),w.pt(width,4.8),w.pt(width,right),w.pt(0,left),DARK)
        n = round(width/1.58)
        for j in range(FLOORS):
            z = 5.38+pitch*j
            w.panel(width/2,z,width,.185,glass("243340"),.085)
            if (j*7+side*4+3)%13 in (0,2,3,5,7,9,12):
                k = (j*5+3*side+3)%(n-3)
                w.panel((k+1.47)*width/n,z+.79,2.91*width/n,1.92,warm("839183"),.105)
                if j%3==1:
                    w.panel((n-k-1.24)*width/n,z+.92,1.97*width/n,1.73,warm("889284"),.117)
            if m.detail:
                w.panel(width/2,z+pitch-.26,width,.072,metal("364a53"),.17)
        if m.detail:
            for j in range(1,n):
                stop = left+(right-left)*j/n
                w.panel(j*width/n,5.1,.103,stop-5.3,metal("344b53"),.18)
            for s in (0,width):
                w.box(s,4.98,.19,.17,(left if s==0 else right)-4.98,metal("46535b"),.09)


def sunroof(m):
    a,b,c,d = [(*p,h) for p,h in zip(PLATE,[SILL,SILL,UPPER,UPPER])]
    m.quad(a,b,c,d,silvered("657986"))
    for u,v in ((a,b),(b,c),(d,a),(c,d)):
        m.beam(u,v,.3,BRONZE,6 if m.detail else 4)
    n = 21 if m.detail else 11
    for k in range(1,n):
        p = along(a,b,k/n)
        q = along(d,c,k/n)
        m.beam(p,q,.112,metal("b0a690"),4)
    if m.detail:
        for j in range(1,10):
            m.beam(along(a,d,j/10),along(b,c,j/10),.082,metal("8f8c81"),4)


def header(m):
    # Independent projecting end pieces frame deep, dark vertical slots.
    m.box(0,9.19,0,41.93,7.7,UPPER+1.13,REVEAL,bottom=False)
    for sign in (-1,1):
        x = sign*22.79
        m.box(x,9.49,0,5.16,6.99,RIDGE,PURPLE,top="8e7693",bottom=False)
        m.box(sign*25.32,9.92,0,.27,1.32,RIDGE-.03,REVEAL,bottom=False)
        m.box(sign*20.38,5.62,0,.62,1.5,RIDGE,EDGE,bottom=False)
        m.box(sign*19.78,11.52,0,1.41,3.23,RIDGE-1.55,PURPLE,bottom=False)
        m.light(x,8.94,RIDGE,1.4,"f55c51",True)
        if m.detail:
            for j in range(FLOORS+2):
                m.box(x,5.95,2.06+j*3.71,4.77,.1,.06,"6e497c",bottom=False)
            for j in range(2,FLOORS,3):
                m.box(sign*19.85,13.19,j*3.7,.85,.12,1.28,glow("d3b17d"),bottom=False)
    # A row of small recessed openings below a solid, unlettered sign band.
    level = UPPER+.86
    m.box(0,8.96,level,40.51,7.44,RIDGE-level,PURPLE,top="946c98",bottom=False)
    m.box(0,5.02,UPPER-.05,40.26,.64,1.55,EDGE)
    w = m.wall((-20.2,5.19),(20.2,5.19))
    for i in range(17):
        tint = warm("9a8357") if i in (3,4,11) else REVEAL
        w.panel(2.18+i*2.23,level+.74,1.49,2.25,tint,.146)
    m.box(0,5.06,level+.23,39.87,.25,.34,EDGE)
    if m.detail:
        m.box(0,9.2,RIDGE-.13,37.26,5.06,.21,"81637e",bottom=False)
        for x in (-15,-8,0,8,15):
            m.box(x,9.23,RIDGE+.08,2.2,1.9,.18,metal("917e90"),bottom=False)
    # Fibra's rear aerial distinguishes the punched rear wall from
    # the full-height glass on the other three elevations.
    m.box(0,13.05,0,40.76,.63,RIDGE,PURPLE,top="906993",bottom=False)
    back = m.wall((20.3,13.38),(-20.3,13.38))
    if m.detail:
        for i in range(1,28):
            back.panel(20.3,i*3.97,40.56,.093,"6b427b",.056)
        for i in range(10):
            back.panel(2.32+4*i,.06,.073,RIDGE-.2,"704375",.065)
    for j in range(21):
        for k in (4.85,8.4,32.2,35.75):
            paint = warm("728592") if j%11==3 and k<6 else glass("415065")
            back.panel(k,14.2+j*4.03,1.57,1.72,paint,.16)
    for x in (-14,-6,4,12):
        m.light(x,4.64,UPPER+1.05,4.48,"c8ddfa")
    m.box(0,4.54,UPPER+.40,37.9,.12,.17,glow("dfdfcd"))


def entry(m):
    m.prism(PLATE,0,5.19,glass("263640"),cap=False)
    if m.detail:
        for w in m.walls(PLATE)[:2]+m.walls(PLATE)[3:]:
            w.row(9,.04,4.79,.14,EDGE,out=.14)
    # The lower arrival reaches toward the garage. Leave the steps
    # beneath the cream lintel, with their rails facing the approach.
    stone = "d9ccb4"
    approach = m.wall((8.8,26.8),(-8.8,21.2))
    length = approach.length
    wing = [(-16.6,13.12),(15,13.12),(14.5,17.3),(20.3,21.6),(12.5,27.1),
            (8.8,26.8),(-8.8,21.2),(-16.6,14.4)]
    opening = [approach.xy(length-1.42),approach.xy(length-1.42,-4.6),
               approach.xy(1.42,-4.6),approach.xy(1.42)]
    m.prism(wing[:6]+opening[::-1]+wing[6:],0,7.68,stone,cap=False)
    m.prism(wing,7.68,11.56,stone,cap="c7beb3",bottom=True)
    approach.panel(length/2,1.33,length-3.1,5.89,glass("2b434b"),-4.48)
    approach.panel(length/2,1.33,length-7.2,3.4,warm("786c58"),-4.31)
    approach.box(length/2,6.26,length-3.1,1.36,.61,PURPLE,-3.83)
    for i in range(8):
        approach.box(length/2,0,length-2.86,.52,1.36-.17*i,stone,-4.08+.51*i)
    for s in (3.67,length-3.67):
        m.light(*approach.xy(s,-2.6),5.8,5.45,"f1cfaa")
        if m.detail:
            m.beam(approach.pt(s,2.31,-4.1),approach.pt(s,1.03,-.35),.065,BRONZE,5)
            for j in (0,7):
                m.beam(approach.pt(s,1.34-.17*j,-4.1+.53*j),
                       approach.pt(s,2.32-.18*j,-4.1+.53*j),.065,BRONZE,5)
    if m.detail:
        approach.row(7,1.36,4.8,.14,BRONZE,margin=1.96,out=-4.21)
        m.box(6,19,11.56,7,3,.36,"b0a99f",bottom=False)


def build(m):
    entry(m)
    glazed_faces(m)
    sunroof(m)
    header(m)
