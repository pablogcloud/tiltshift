"""Oficinas en el Parque I · Monterrey, Nuevo León."""
from art import along, glass, metal, silvered, warm, lit, glow


PLACE = dict(
    name='Oficinas en el Parque I',
    at=[-100.3776679, 25.6699227],
    angle=54,
    group='building',
    view=[2.38, 6.11, 50.68, 18.55, 59, -78],
    detail=87,
    replace=[[[-25.3, 6], [-18.1, 3.7], [-7.9, -14.5], [8.8, -14.25], [19.55, 3.4], [25.9, 6.8],
      [25.1, 12.7], [20.1, 13.85], [-24.3, 13.85]]],
    lot={'ground': [[-18.85, 2.78], [-8.54, -15.61], [9.42, -15.34], [20.33, 2.57],
                [27.09, 6.19], [26.09, 13.6], [20.22, 14.95], [-25.27, 14.95],
                [-26.51, 5.23]],
     'surface': 'plaza'},
    anchor=[0, 9.8, 98],
)


# The long purple header is northwest of the low edge of the glazed rake.
# Its thin parapet is taller than the upper return in the 2017 survey.
RIDGE = 98
SILL = 70.1
UPPER = 84.75
FLOORS = 17
FRONT = -13.8
PLATE = [(-7.64,FRONT),(8.51,FRONT),(20.62,5.47),(-19.64,5.47)]
PURPLE = "7c4c86"
EDGE = metal("8e6e9c")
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
            if (j*7+side*4+7)%13 in (0,2,3,5,7,9,12):
                k = (j*5+3*side+1)%(n-3)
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
        x = sign*22.44
        m.box(x,9.49,0,5.16,6.99,RIDGE,PURPLE,top="8e7693",bottom=False)
        m.box(sign*24.97,9.92,0,.27,1.32,RIDGE-.03,REVEAL,bottom=False)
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
        tint = warm("9a8357") if i in (1,8,9,14) else REVEAL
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
        for i in range(1,24):
            back.panel(20.3,i*3.97,40.56,.093,"744683",.056)
        for i in range(10):
            back.panel(2.32+4*i,.06,.073,RIDGE-.2,"704375",.065)
    for j in range(16):
        for k in (-1,0,1):
            paint = warm("748590") if (3*j+k)%11==3 else glass("3f4d60")
            back.panel(20.3+k*2.36,6.3+j*3.93,1.51,1.51,paint,.16)
    for j in range(3):
        back.row(15,71.1+j*3.65,1.51,1.56,glass("3f4d60"),margin=4.4,out=.16)
    for x in (-14,-6,4,12):
        m.light(x,4.64,UPPER+1.05,4.48,"c8ddfa")
    m.box(0,4.54,UPPER+.40,37.9,.12,.17,glow("dfdfcd"))


def entry(m):
    m.prism(PLATE,0,5.19,glass("263640"),cap=False)
    if m.detail:
        for w in m.walls(PLATE)[:2]+m.walls(PLATE)[3:]:
            w.row(9,.04,4.79,.14,EDGE,out=.14)
    # Reception looks toward the landscaped approach between the two
    # towers. Keep the garden-facing nose as continuous glazing.
    w = m.wall(PLATE[1],PLATE[2])
    s = w.length*.68
    w.panel(s,.08,8.53,4.71,warm("867760"),.23)
    w.box(s,4.52,9.48,1.07,.61,metal("564442"),.58)
    w.panel(s,4.38,8.74,.14,lit("f6ddb4"),1.04)
    for k in (-3.6,3.6):
        m.light(*w.xy(s+k,.66),3.9,5,"ffce92")
    if m.detail:
        for x in range(-2,3):
            w.box(s+x*1.65,.09,.12,.21,4.36,BRONZE,.38)


def build(m):
    entry(m)
    glazed_faces(m)
    sunroof(m)
    header(m)
