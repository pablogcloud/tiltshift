"""Teatro de la Ciudad · Monterrey, Nuevo León. Terrain study for city integration."""
from art import glass, metal, rectangle, warm, washed


PLACE = dict(
    name='Teatro de la Ciudad',
    at=[-100.30899246, 25.66900948],
    angle=-10,
    group='building',
    view=[-5.16, 0.92, 3.73, 18.99, 60, 119],
    detail=83,
    replace=[[[-34.65, -31.46], [25.66, -34.68], [25.66, 36.48], [-3.42, 36.48], [-3.42, 12.96],
      [-34.65, 12.96]]],
)


# Aggregate concrete, bronze framing and the suspended red double-layer space frame.
STONE = 'a0988b'
SAND = 'b3a893'
CONCRETE = '85817b'
COARSE = '76736f'
PLINTH = '67645f'
JOINT = '5c5a55'
REVEAL = '494943'
SHADOW = '353736'
FLOOR = 'c0b7a4'
RIM = 'ada89e'
CAP = 'cac5b6'
MEMBRANE = 'd5d2c6'
RUBBER = '999891'
GLAZE = glass('263439')
LAMP = warm('95754f')
STEEL = metal('424644')
FOIL = metal('999993')
RED = metal('c4372b')
ORANGE = metal('df5130')
WINE = metal('8f261d')
TILE = 'a0563f'
BULL = '9e9688'
ASH = 'b8ae9e'
WEST = -34.46
BACK = 36.25
PORTAL = 12.75
EXPERIMENTAL = -3.25
STAGE = -.79
PLAZA = 2.59
LOW = -5.46


def slab(m, a, b, c, d, z, top, face, roof=None):
    m.box((a+c)/2,(b+d)/2,z,c-a,d-b,top-z,face,top=roof)


def recessed(w, s, z, span, h, count, glow):
    m = w.model
    w.panel(s,z,span,h,REVEAL)
    if m.detail:
        for i in range(count):
            p = s+span*((i+.5)/count-.5)
            w.panel(p,z+.11,span/count-.095,h-.24,LAMP if glow and i%4==0 else GLAZE,.092)
            if i%2:
                w.panel(p,z+.84,span/count-.087,.088,STEEL,.123)
        w.box(s,z+h,span+.47,.8,.22,PLINTH,.22)
    else:
        w.panel(s,z+.11,span-.2,h-.24,GLAZE,.069)


def edge(w, z, n, tint, length):
    for i in range(1,n):
        w.panel(i*w.length/n,z,.046,length,tint,.027)


def court(m):
    # The western approach steps down into the open theatre under the suspended frame.
    # Its stage faces the elevated audience on three sides.
    low, high = 15.5,33.5
    right, left = EXPERIMENTAL,-13.69
    slab(m,left,low,right,high,-3.52,STAGE,REVEAL,TILE)
    slab(m,left-1,low-.8,left,high+.8,-3.54,STAGE-.16,PLINTH,'845442')
    for i,z in enumerate((-.51,-.205,.112,.42,.73,1.04,1.35,1.66,1.97,2.28,PLAZA)):
        x = left-1.97-.953*i
        y0 = low-.191*i
        y1 = high+.191*i
        m.box(x+.492,(low+high)/2,-3.68,.994,y1-y0,z+3.68,PLINTH,
              top=ASH if i%2 else BULL)
        if m.detail:
            lip = .244 if i==2 else .157
            m.box(x+.933,(low+high)/2,z-lip,.122,y1-y0,lip+.012,CONCRETE,top=FLOOR)
            for sign in (-1,1):
                # Side seating turns back towards the recessed stage.
                mid = low if sign==-1 else high
                m.box(x+.492,mid+sign*(.093*i+.32),z,.96,.38,.34,CONCRETE,top=SAND)
    for sign in (-1,1):
        y = low if sign<0 else high
        for j,z in enumerate((-.44,-.118,.26,.65,1.04,1.43)):
            m.box(-9.165,y+(.2+.403*j)*sign,-3.52,11.83,.42,z+3.52,
                  COARSE,top=ASH if j%2 else BULL)
    rear = m.wall((right,high),(right,low))
    rear.panel(9,STAGE,18,3.41,SHADOW,.056)
    for j in range(7):
        rear.panel(1.88+2.38*j,STAGE,2.32,3.25,SAND,.097)
    if m.detail:
        # Fixed outer screen and tile joints. No temporary production scenery.
        rear.box(9,8.73,16.25,.54,.55,REVEAL,.18)
        rear.box(9,9.18,16.61,.72,.18,STONE,.23)
        for s in (1.32,16.68):
            rear.panel(s,5.94,.076,2.85,STEEL,.092)
        for j in range(1,10):
            m.box(left+j,24.5,STAGE,.036,18,.029,'7e4739')
        for j in range(1,18):
            m.box(-8.45,low+j,STAGE,10.4,.036,.029,'7e4739')
        for side in (-1,1):
            yy = 24.5+side*9.95
            m.beam((-25.06,yy,3.66),(-14.9,yy,.49),.077,WINE,5)
            for u in range(6):
                m.column(-25.06+u*2.032,yy,2.39-u*.634,.07,1.28,RED,5)
            m.box(-9.17,24.5+side*11.25,2.39,11.7,.13,.14,WINE)
            for j in range(7):
                m.box(-14.8+1.875*j,24.5+side*11.25,1.39,.11,.11,1.06,WINE)
        for x in (-12.8,-5.26):
            m.light(x,32.87,2.28,4.75,'ffc176')
            m.light(x,16.13,2.28,4.75,'ffc176')


def steel(m):
    x0,x1,y0,y1 = -33.61,-3.13,12.13,35.76
    nx,ny = (11,8) if m.detail else (6,4)
    rx,ry = (x1-x0)/nx,(y1-y0)/ny
    radius = .089 if m.detail else .172
    def node(i,j,s):
        return (x0+rx*(i+.5*s),y0+ry*(j+.5*s),16.47-s*2.04)
    for s in range(2):
        for i in range(nx+1-s):
            m.beam(node(i,0,s),node(i,ny-s,s),radius,ORANGE if s else RED,5)
        for j in range(ny+1-s):
            m.beam(node(0,j,s),node(nx-s,j,s),radius,ORANGE if s else RED,5)
    # The lower nodes are offset by half a bay. Each hangs from four upper chords.
    for i in range(nx):
        for j in range(ny):
            a = node(i,j,1)
            for u,v in ((0,0),(1,0),(0,1),(1,1)):
                m.beam(a,node(i+u,j+v,0),radius*.8,RED,4)
            if m.detail and i in (2,6,9) and j in (1,4,6):
                x,y,z = a
                m.column(x,y,z-.65,.18,.69,COARSE,6)
                m.column(x,y,z-.79,.32,.21,washed('e7bc72'),6,.21)
                m.light(x,y,z-.94,4.34,'ffb357',bulb=False)
    for i in range(nx+1):
        for j in (0,ny):
            x,y,z = node(i,j,0)
            m.box(x,y,z-.25,.33,.86,.36,WINE)
    if m.detail:
        for i in range(nx):
            for j in (0,ny-1):
                x,y,z=node(i,j,1)
                m.box(x,(y0+.71 if j==0 else y1-.71),z-.097,.154,1.56,.194,RED)
        for j in range(ny):
            for i in (0,nx-1):
                x,y,z=node(i,j,1)
                m.box((x0+.71 if i==0 else x1-.71),y,z-.097,1.57,.154,.194,RED)
    else:
        m.light(-13.3,24.5,13.9,8.26,'ffba62',bulb=False)


def gallery(m):
    # The monumental outer portal carries across the shadow gap in front of the foyer.
    slab(m,WEST,-31.72,WEST+1.82,BACK,13.54,17.55,CONCRETE,CAP)
    slab(m,WEST,-31.72,-29.54,-29.56,LOW,13.54,CONCRETE)
    slab(m,WEST,BACK-1.45,-2.93,BACK,LOW,17.55,CONCRETE,CAP)
    slab(m,WEST,-29.56,-30.35,2.94,LOW,9.25,STONE,STONE)
    slab(m,-30.35,-29.6,-23.87,2.94,LOW,4.17,PLINTH,CONCRETE)
    slab(m,-24.01,-31.69,-3.07,PORTAL,LOW,17.55,REVEAL,MEMBRANE)
    slab(m,-32.75,-31.72,-23.87,PORTAL,13.54,17.55,CONCRETE,MEMBRANE)
    slab(m,-28.35,-4.73,-23.85,PORTAL,LOW,12.23,SHADOW)
    slab(m,-28.32,11.61,-3.06,PORTAL,10.42,13.66,PLINTH)
    slab(m,-30.39,5.17,-27.98,7.41,PLAZA,13.62,COARSE)
    # Ground level steps remain on the high plaza, leaving the adjacent parking level below.
    slab(m,-35.33,2.94,-24.95,34.88,LOW,PLAZA,PLINTH,FLOOR)
    slab(m,-25.19,2.94,-15.32,13.13,LOW,PLAZA,PLINTH,FLOOR)
    slab(m,-35.81,2.95,-35.26,13.77,-1.23,2.364,STONE,FLOOR)
    slab(m,-35.81,13.77,-35.26,34.8,-1.23,2.416,STONE,FLOOR)
    slab(m,-36.27,13.77,-35.79,34.8,-1.23,2.246,STONE,FLOOR)
    slab(m,-36.69,21.2,-36.23,34.8,-1.23,2.087,STONE,FLOOR)
    # Main glass screen, stone notice wall and free-standing ticket desk.
    glasswall = m.wall((-15.32,PORTAL),(-27.87,PORTAL))
    recessed(glasswall,6.275,PLAZA,12.49,7.76,11,True)
    wall = m.wall((-28.35,12.67),(-28.35,3.02))
    recessed(wall,4.82,PLAZA,9.48,7.77,9,True)
    slab(m,-30.04,8.72,-28.34,11.76,PLAZA,10.71,CONCRETE)
    slab(m,-31.74,9.34,-29.93,11.75,PLAZA,5.54,RIM,STONE)
    ticket = m.wall((-31.74,11.75),(-31.74,9.34))
    ticket.panel(1.205,3.61,2.14,1.65,LAMP)
    ticket.box(1.205,3.52,2.31,.45,.13,PLINTH,.15)
    # The west entrance marker is deliberately blank. No signage or promotional material.
    approach = m.wall((WEST,2.94),(WEST,-29.56))
    soffit = m.wall((WEST,BACK),(WEST,-31.72))
    if m.detail:
        edge(approach,2.68,14,COARSE,6.54)
        edge(soffit,13.54,20,COARSE,4.0)
        for t in (5.73,12.72,23.75):
            m.box(WEST-.095,1.83-t,2.16,.24,.26,7.19,CONCRETE)
        for t in (3.17,3.61,4.05,4.49):
            m.box(-29.83,t,PLAZA,.28,.28,1.17,STEEL)
        # Ramp rail to the open performance venue, with two breaks at the top aisle.
        for low,high in ((12.89,16.38),(18.4,24.1),(26.4,32.25),(33.97,34.87)):
            for z in (3.09,3.62):
                m.box(-25.36,(low+high)/2,z,.09,high-low,.082,STEEL)
            for i in range(4):
                m.box(-25.36,low+(high-low)*i/3,PLAZA,.078,.085,1.1,STEEL)
        m.box(-25.75,34.22,PLAZA,.43,.43,10.96,PLINTH)
        for y in (-27.88,-18.2,-8.52,.86):
            m.light(WEST-.51,y,2.9,6.02,'ffdfad')
    for x in (-27.61,-21.5):
        m.light(x,10.87,6.16,6.35,'ffc180')
    m.light(-30.96,6.42,4.2,4.8,'ffb562')
    court(m)
    steel(m)


def roof_edge(m, x0, y0, x1, y1, z):
    for w in m.walls(rectangle((x0+x1)/2,(y0+y1)/2,x1-x0,y1-y0)):
        w.box(w.length/2,z,w.length+.18,.26,.41,RUBBER,top=CAP)


def loft(m):
    # Height from one local anchor. The fly tower reads about 32 m from the lower street.
    slab(m,-1.65,-32.94,22.22,.16,17.23,28.94,SAND,MEMBRANE)
    roof_edge(m,-1.59,-32.88,22.16,.09,28.94)
    if not m.detail:
        return
    for w in m.walls(rectangle(10.285,-16.39,23.87,33.1)):
        edge(w,17.5,10 if w.length>30 else 7,STONE,11.38)
        w.box(w.length/2,28.36,w.length,.27,.22,CONCRETE)
        w.panel(w.length/2,18.33,w.length,.19,STONE,.056)
    for j in range(8):
        # Narrow bands of the roof weathering course.
        m.box(10.28,-30.9+4.09*j,28.94,23.15,.042,.033,RIM)
    for x in (1.64,18.56):
        for y in (-29.13,-4.21):
            m.box(x,y,28.94,1.76,2.12,.23,PLINTH,top=RUBBER)
            for j in range(4):
                m.box(x,y-.73+j*.49,29.17,1.61,.26,.14,FOIL)


def lower_doors(m, w, s, sill, span, height, members):
    w.panel(s,sill,span,height,SHADOW,.042)
    for i in range(members):
        u = s+span*((i+.5)/members-.5)
        w.panel(u,sill+.083,span/members-.34,height-.34,COARSE,.078)
        if m.detail:
            for t in range(8):
                w.panel(u,sill+.247+t*(height-.53)/8,span/members-.43,.054,REVEAL,.115)
            w.box(u,sill+height-.13,span/members,.85,.31,RIM,.21)
            for sign in (-1,1):
                w.box(u+sign*(span/members/2-.16),sill,.16,.2,height-.17,JOINT,.063)


def hall(m):
    # Southern shoulder and the two different street levels along Coss.
    slab(m,-23.9,-32.16,25.46,12.75,LOW,17.55,CONCRETE,MEMBRANE)
    slab(m,-3.25,12.75,25.46,35.61,LOW,12.63,CONCRETE,MEMBRANE)
    slab(m,-3.24,34.03,25.46,BACK,LOW,17.55,CONCRETE,CAP)
    slab(m,-3.25,12.7,-1.42,35.8,12.48,17.55,CONCRETE,CAP)
    slab(m,21.84,12.66,25.46,36.19,12.58,16.41,COARSE,CAP)
    slab(m,-1.86,-33.61,25.46,-31.97,LOW,17.55,CONCRETE,MEMBRANE)
    slab(m,-30.19,-31.9,-19.08,-29.54,LOW,17.55,CONCRETE,MEMBRANE)
    # Three surfaces on the major roof. The smaller northern room sits below the rim.
    roof_edge(m,-34.19,-31.47,25.29,12.53,17.55)
    roof_edge(m,-3.14,12.96,25.31,35.09,12.63)
    loft(m)
    # Large loading opening follows the low southwest return, away from the high pedestrian gallery.
    south = m.wall((-23.9,-32.16),(-1.86,-32.16))
    lower_doors(m,south,13.08,-3.14,9.92,4.72,2)
    slab(m,-16.26,-33.01,-5.54,-32.13,LOW,-3.14,PLINTH,STONE)
    slab(m,-15.16,-33.46,-5.52,-32.98,LOW,-3.31,PLINTH,STONE)
    slab(m,-13.83,-33.87,-5.52,-33.44,LOW,-3.465,PLINTH,STONE)
    east = m.wall((25.46,-33.61),(25.46,36.25))
    # Service thresholds on the uphill shift of the pavement.
    lower_doors(m,east,11.2,-1.29,5.12,3.94,1)
    slab(m,25.46,-25.65,26.77,-19.14,LOW,-1.29,PLINTH,RIM)
    slab(m,26.77,-25.65,27.18,-19.14,LOW,-1.448,PLINTH,RIM)
    slab(m,27.18,-22.58,27.6,-19.14,LOW,-1.581,PLINTH,RIM)
    recessed(east,58.55,-1.93,13.05,3.26,9,True)
    slab(m,25.46,17.87,26.86,31.82,LOW,-1.93,PLINTH,RIM)
    slab(m,26.86,19.97,27.37,31.82,LOW,-2.11,PLINTH,RIM)
    slab(m,27.37,21.38,27.82,31.82,LOW,-2.29,CONCRETE,RIM)
    for x,y,r in ((26.19,22.95,5.32),(26.18,28.84,5.48),(25.97,-22.46,4.27),
                  (-10.87,-32.58,5.1)):
        m.light(x,y,1.75,r,'ffd1a0')
    # Restrained masonry joints and return walls keep the collection of halls monolithic.
    for w,z,h in [(east,3.,13.03),(south,2.4,15.09),
                  (m.wall((-1.86,-33.61),(25.46,-33.61)),3.,14.5),
                  (m.wall((25.46,BACK),(-3.24,BACK)),1.7,15.7)]:
        w.box(w.length/2,z,w.length,.27,.3,COARSE)
        if m.detail:
            edge(w,z+.28,int(w.length/3.65)+1,PLINTH,h-.37)
    north = m.wall((-2.93,BACK),(WEST,BACK))
    if m.detail:
        for i in range(5):
            m.box(-30.87,-28.2+4.73*i,17.55,3.01,.45,.17,RIM)
        # Modest machinery sits below the elevated parapets on the north wing.
        for x in (2.12,18.4):
            m.box(x,23.71,12.63,3.5,14.8,.44,PLINTH)
            for j in range(3):
                y = 18.93+4.73*j
                m.box(x,y,13.07,3.14,3.91,1.22,FOIL,top=RIM)
                for z in (13.25,13.53,13.81):
                    m.box(x,y,z,3.22,3.95,.09,STEEL)
                m.column(x,y,14.29,1.33,.21,STEEL,10)
                m.column(x,y,14.5,1.09,.12,FOIL,10)
        edge(north,2.93,9,PLINTH,14.54)
        # The canopies and perimeter service grooves are schematic.
        for i in range(5):
            u = 29.2+3.12*i
            east.panel(u,3.56,2.11,1.29,JOINT,.088)
            for j in range(3):
                east.panel(u,3.79+.39*j,2.17,.09,PLINTH,.133)
        for i in range(11):
            m.box(-17.20,-28.81+i*3.9,17.55,28.34,.058,.042,RIM)
    north.box(15.765,2.84,31.53,.22,.24,COARSE)


def build(m):
    hall(m)
    gallery(m)
