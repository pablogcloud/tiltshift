"""Salón de la Fama del Beisbol Mexicano · Monterrey, Nuevo León."""
from math import cos, pi, sin
from art import brick, glass, metal, warm


PLACE = dict(
    name='Salón de la Fama del Beisbol Mexicano',
    at=[-100.29618533, 25.67270381],
    angle=-162,
    group='building',
    view=[-9.6, -7.7, 0.7, 18.04, 56, -147],
    detail=150,
    replace=[[[-93.0, -26.25], [-84.0, -24.07], [-70.0, -21.11], [-58.0, -19.01], [-46.0, -17.3],
      [-34.0, -15.98], [-22.0, -15.06], [-10.0, -14.54], [2.0, -14.41], [14.0, -14.67],
      [26.0, -15.33], [38.0, -16.38], [50.0, -17.82], [62.0, -19.67], [74.0, -21.9],
      [86.0, -24.53], [91.0, -25.74], [95.64, -24.96], [99.82, -22.68], [103.14, -19.14],
      [105.27, -14.67], [106.0, -9.72], [105.27, -4.77], [103.14, -0.3], [99.82, 3.24],
      [95.64, 5.52], [91.0, 6.3], [74, 10], [53.6, 13], [54.2, 16], [38, 18], [24, 19.2],
      [10, 19.8], [0, 19.9], [-12, 19.7], [-24, 19.15], [-36, 18.2], [-48, 16.85],
      [-60, 15.1], [-77.1, 12], [-75.2, 3.2], [-93, 4.5], [-98.41, 3.75], [-103.29, 1.56],
      [-107.16, -1.84], [-109.64, -6.12], [-110.5, -10.87], [-109.64, -15.63],
      [-107.16, -19.91], [-103.29, -23.31], [-98.41, -25.5]]],
    lot={'ground': [[-92.97, -26.84], [-83.87, -24.64], [-69.89, -21.68], [-57.91, -19.58],
                [-45.93, -17.88], [-33.95, -16.56], [-21.97, -15.64], [-9.98, -15.12],
                [2.0, -14.99], [13.98, -15.25], [25.96, -15.91], [37.94, -16.96],
                [49.92, -18.39], [61.9, -20.24], [73.88, -22.47], [85.87, -25.1],
                [90.98, -26.33], [95.83, -25.52], [100.18, -23.14], [103.62, -19.47],
                [105.83, -14.84], [106.59, -9.72], [105.83, -4.6], [103.62, 0.03],
                [100.18, 3.7], [95.83, 6.08], [91.11, 6.87], [74.1, 10.57], [54.29, 13.48],
                [54.89, 16.5], [38.06, 18.58], [24.04, 19.78], [10.02, 20.38], [0, 20.48],
                [-12.02, 20.28], [-24.04, 19.73], [-36.06, 18.78], [-48.07, 17.43],
                [-60.09, 15.67], [-77.79, 12.46], [-75.93, 3.83], [-93.02, 5.08],
                [-98.57, 4.31], [-103.61, 2.05], [-107.61, -1.47], [-110.19, -5.92],
                [-111.09, -10.87], [-110.19, -15.83], [-107.61, -20.28], [-103.61, -23.8],
                [-98.57, -26.06]],
     'surface': 'plaza'},
)


# Stations increase towards the west. The canal is on the negative Y side.
# Project offsets normal to a shallow parabolic spine along the parking deck.
WALL = brick("bc6749")
RIM = brick("d28259")
SOFFIT = brick("a35439")
COPING = "da9167"
VAULT = "c97549"
SHADE = "693828"
FRAMES = metal("342d2a")
GLASS = glass("373d44")
LIT_ROOM = warm("504848")
TILE = "c8977c"
MOSS = "697733"
STONE = "9d9181"
SILL = 2.96
NORTH = -13.68
SOUTH = 19.36
TERRACE = 9.13


def point(x, y, z):
    return (x+.00266*x*y, y-.00133*x*x, z)


def base(x, y):
    return point(x,y,0)[:2]


def slab(m, a, b, u, v, z, top, paint, cap=None):
    m.prism([base(a,u),base(b,u),base(b,v),base(a,v)],z,top,paint,cap)


def arc(t):
    return 4*t*(1-t)


def slit(m, x, y, z, w, h, paint, end=False):
    a = 0 if end else w/2
    b = w/2 if end else 0
    m.quad(point(x-a,y-b,z), point(x+a,y+b,z), point(x+a,y+b,z+h),
           point(x-a,y-b,z+h), paint)


def deck(m):
    ring = PLACE["replace"][0]
    # An upper terrace on the canal side and a second entrance at park level.
    # The parking slab stops before the recessed arch of the lower vestibule.
    return_wall = [base(-68.44,19.51),base(-68.44,5.29),base(-75,5.29),(-78.7,3.31)]
    roof = ring[:39]+return_wall+ring[41:]
    m.prism(roof,2.61,SILL,WALL,TILE,bottom=True)
    threshold = list(reversed(return_wall))+ring[39:41]
    # Keep the open side of the parking deck on the side facing the road.
    m.prism(threshold,0,.235,STONE,"ceae95")
    slab(m,-75,-68.49,4.51,5.44,0,3.35,WALL,COPING)
    for j,(a,b) in enumerate(zip(roof,roof[1:]+roof[:1])):
        if not 27 <= j < 34:
            m.quad((*a,0),(*b,0),(*b,2.61),(*a,2.61),WALL)
    for x in (-6.5,5.5,17.5,29.5,41.5,53.5,65.5):
        slab(m,x-.47,x+.47,6.14,7.23,0,2.64,STONE)
        if m.detail:
            m.light(*point(x,4.83,1.94),3.8,"ffcd8d")
    slab(m,-20.7,74.18,-7.53,-5.5,0,2.62,"463936")
    for x,y in ((-10.81,18.37),(53.91,12.42),(72.31,9.63)):
        m.box(x,y,0,.98,.92,2.64,STONE)
    # Perforated parapet around the elevated apron. Leave the museum entry open.
    for j,(a,b) in enumerate(zip(roof,roof[1:]+roof[:1])):
        if 26 < j < 42:
            continue
        w = m.wall(a,b)
        length = w.length
        w.box(length/2, SILL, length+.042, .36, 1.02, WALL, -.17, COPING)
        if m.detail and 43 <= j:
            for k in range(3):
                for r in range(4):
                    if (j*3+k+r*3)%7 in (1,2,4):
                        w.panel(.8+k*1.35,1.23+r*.56,.44,.155,SHADE,.043)
    # Sunken car park behind the brick plinth. Two different terrace finishes.
    west = [(75,-21.24),(90.76,-25.03)]
    west += [(91+14.32*cos(t),-9.72+15.25*sin(t))
             for t in [(-.5+j/10)*pi for j in range(1,11)]]
    west += [(75,8.8)]
    m.cap(west,3.0,"bcb3a0")
    if m.detail:
        for j in range(7):
            x = 77.15 + j*3.43
            for k in range(6):
                y = -20.1 + k*3.88
                if (j+k)%2 == 1 and ((x-89)/14)**2+((y+10)/13.4)**2 < .9:
                    m.box(x,y,3,3.24,3.81,.041,STONE,-.182)
    for j in range(41,50):
        a,b = ring[j],ring[j+1]
        w = m.wall(a,b)
        w.box(w.length/2, SILL, w.length+.095, 1.22, .83, MOSS, -1.024)
    # Planting on either side of the ramp, kept clear of the two glazed portals.
    for x,y,rx,ry in [(-93.1,6.55,8,2.23),(-93.1,-4.05,4.32,3.06),
                       (-57.8,.53,5.7,3.09),(-47.8,-7.02,4.93,3.56)]:
        count = 11 if m.detail else 6
        path = [base(x+rx*cos(2*pi*i/count),y+ry*sin(2*pi*i/count)) for i in range(count)]
        m.prism(path,SILL,SILL+.27,STONE,"849349")
        if m.detail:
            for t in (-.45,.05,.51):
                a,b = base(x+rx*t,y)
                m.ellipsoid(a,b,3.21,.93,.96,.81+t*.3,MOSS,7,4)
    # The ramp climbs between the entrance bay and the restaurant.
    for j in range(5):
        a,b = -103+j*6.4, -103+(j+1)*6.4
        z,h = SILL+j*.76, SILL+(j+1)*.76
        for u,v,l,col in [(.64,1.25,.84,WALL),(1.25,4.74,.041,"d5a384"),
                          (4.74,5.35,.84,WALL)]:
            m.quad(point(a,u,z+l),point(b,u,h+l),point(b,v,h+l),point(a,v,z+l),col)
            for y in (u,v):
                m.quad(point(a,y,SILL-.06),point(b,y,SILL-.06),point(b,y,h+l),
                       point(a,y,z+l),SOFFIT)
            if j == 0 and l>.5:
                slit(m,a,(u+v)/2,z,v-u,l,WALL,True)
        for y in (1.34,4.65):
            for t in ((.08,.35,.62,.89) if m.detail else (.21,.72)):
                x = a+6.4*t
                m.light(*point(x,y,z+.76*t+.15),1.35,"ffbf6e",True)
    slab(m,-71,-64,.61,5.4,SILL,6.785,WALL,TILE)
    slab(m,-64.34,-63.97,.61,5.33,6.77,7.48,WALL,COPING)
    slit(m,-66.64,5.17,6.785,3.43,3.48,GLASS)
    slit(m,-66.64,5.11,6.785,.092,3.48,FRAMES)


def portal(m, x, back, u, v, crest, clear, rise, bottom=SILL):
    # Deep reveals under shallow segmental arches, with a second-storey transom.
    j = 1.27
    lo,hi = u+j,v-j
    n = 12 if m.detail else 6
    for a,b in ((u,lo),(hi,v)):
        slab(m,x,back,a,b,bottom,crest,WALL,COPING)
        k = (a+b)/2
        m.light(*point(x-.72,k,bottom+.9),6.58,"ff9b48")
        m.light(*point(x-.7,k,bottom+4.41),6.52,"ffae60")
    def edge(t):
        return clear+rise*arc(t)
    def wall(a,b,z0,z1,h0,h1,r,paint):
        m.quad(point(r,a,z0),point(r,b,z1),point(r,b,h1),point(r,a,h0),paint)
    for i in range(n):
        t,q = i/n,(i+1)/n
        a,b = lo+(hi-lo)*t,lo+(hi-lo)*q
        l,h = edge(t),edge(q)
        wall(a,b,l,h,crest,crest,x,WALL)
        m.quad(point(x,a,l),point(back,a,l),point(back,b,h),point(x,b,h),SOFFIT)
        m.quad(point(x,a,crest),point(back,a,crest),point(back,b,crest),
               point(x,b,crest),COPING)
        wall(a,b,bottom,bottom,l,h,back,GLASS)
        if m.detail:
            wall(a,b,l,h,l+.136,h+.136,x-.047,RIM)
            wall(a,b,l-.112,h-.112,l,h,back-.07,FRAMES)
            wall(a,a+.072,bottom,bottom,l,l,back-.096,FRAMES)
    for z in (3.22,6.68,10.02):
        if bottom+.6 < z < clear:
            slit(m,back-.125,(u+v)/2,z,hi-lo,.116,FRAMES,True)
    for i in (1,3,5):
        y = lo+(hi-lo)*i/6
        slit(m,back-.164,y,bottom,.117,edge(i/6)-bottom,FRAMES,True)
        m.light(*point(back-.64,y,bottom+2.06),5.7,"ffaf54")
        m.light(*point(back-1.47,y,9.5),7.52,"ffb25f")
    for k in (3,8):
        y = lo+(k+.49)*(hi-lo)/12
        slit(m,back-.053,y,6.79,(hi-lo)/12-.09,2.89,LIT_ROOM,True)
    if m.detail:
        for y in ((u+v)/2-1.09,(u+v)/2+1.09):
            slit(m,back-.214,y,bottom,.08,2.66,FRAMES,True)
        slit(m,back-.214,(u+v)/2,bottom+2.66,2.21,.10,FRAMES,True)
    for k in range(3):
        m.light(*point(x-.25,lo+(k+.5)*(hi-lo)/3,crest-.15),6.33,"ffab54")


def span(m, a, b, lo, hi, z, rise, lift=0, rooflight=0, turn=False):
    # Contiguous double-curved brick shells in the small bays. The long hall
    # repeats a deeper asymmetrical arch with a glazed slot along its high edge.
    ns = (6 if m.detail else 2) if lift else 1
    nv = (12 if m.detail else 6) if not rooflight else (8 if m.detail else 4)
    def at(t,q,h):
        x,y = a+(b-a)*t,lo+(hi-lo)*q
        return point(y,x,h) if turn else point(x,y,h)
    def ceiling(t,q):
        return z + arc(q)*(rise-rooflight*t) + lift*arc(t)
    for i in range(ns):
        s,t = i/ns,(i+1)/ns
        for j in range(nv):
            u,v = j/nv,(j+1)/nv
            m.quad(at(s,u,ceiling(s,u)),at(t,u,ceiling(t,u)),
                   at(t,v,ceiling(t,v)),at(s,v,ceiling(s,v)),VAULT)
        for q in (0,1):
            h,k = ceiling(s,q),ceiling(t,q)
            m.quad(at(s,q,SILL),at(t,q,SILL),at(t,q,k),at(s,q,h),WALL)
            if m.detail and lift:
                m.wire(at(s,q,h),at(t,q,k),.085,COPING)
    for j in range(nv):
        u,v = j/nv,(j+1)/nv
        h,k = ceiling(0,u),ceiling(0,v)
        if rooflight:
            f,g = ceiling(1,u)-.108,ceiling(1,v)-.108
            m.quad(at(0,u,f),at(0,v,g),at(0,v,k),at(0,u,h),glass("657586"))
            if m.detail:
                m.wire(at(0,u,h),at(0,v,k),.079,FRAMES)
                if 0 < j < nv and j%2==0:
                    m.wire(at(0,u,f),at(0,u,h),.048,FRAMES)
        else:
            m.quad(at(0,u,SILL),at(0,v,SILL),at(0,v,k),at(0,u,h),WALL)
    if not rooflight:
        for j in range(nv):
            u,v = j/nv,(j+1)/nv
            m.quad(at(1,u,SILL),at(1,v,SILL),at(1,v,ceiling(1,v)),
                   at(1,u,ceiling(1,u)),WALL)


def portals(m):
    # Two distinct front walls separated by a garden, a ramp and a level change.
    portal(m,-73.03,-68.52,5.35,SOUTH,14.67,11.08,2.38,.235)
    portal(m,-86.41,-85.18,NORTH,.64,15.68,11.49,2.96)
    span(m,-85.147,-70.84,NORTH,.64,12.16,2.52,1.22)
    for a,b,h in [(-68.48,-57.38,1.13),(-57.38,-46.25,1.31),(-46.25,-34.01,1.45)]:
        span(m,a,b,5.35,SOUTH,11.54,2.21,h)
        if m.detail:
            slab(m,b-.22,b+.14,5.29,SOUTH+.064,SILL,14.43,WALL,COPING)
    # Low wall lights on the outer edge of the terrace.
    for i in range(8):
        m.light(*point(-86.1-i*1.46,-12.14,3.47),2.42,"ffa456",True)
    # Irregular openings on the north face of the dining room and service wall.
    openings = [(-79.24,7.23,3.32,3.22,5),(-65.68,1.04,3.16,4.53,1),
                (-58.91,4.67,3.34,2.53,3),(-47.16,5.64,3.21,2.81,4),
                (-38.85,1.83,3.03,3.32,2),(-26.16,6.94,3.52,2.85,5),
                (-25.92,1.19,11.22,3.46,1),(12.1,9.55,3.64,3.37,7),
                (30.4,3.33,3.46,2.98,3),(55.27,9.98,3.15,4.04,7)]
    for x,w,z,h,n in openings:
        gap = .37 if n>1 else .19
        slit(m,x,NORTH-.33,z-.12,w+gap,h+.24,FRAMES)
        if m.detail or any((t+int(x))%7 == 0 for t in range(n)):
            for t in range(n):
                u = x + (t+.5-n/2)*w/n
                paint = LIT_ROOM if (t+int(x))%7 == 0 else GLASS
                slit(m,u,NORTH-.41,z,w/n-.11,h,paint)
        else:
            slit(m,x,NORTH-.41,z,w,h,GLASS)
        if n>2:
            m.light(*point(x,NORTH-.67,z+.59),5.42,"ffab60")
    # Broad tapered flue at the eastern service court. Square section and dark lip.
    x,y = -61.31,-12.17
    def ring(w):
        return [base(x+dx*w,y+dy*w) for dx,dy in ((-1,-1),(1,-1),(1,1),(-1,1))]
    m.prism(ring(1.02),SILL,23.77,WALL,SOFFIT,ring(.685))
    m.prism(ring(.738),23.77,24.05,FRAMES,"332e32")
    for dz in (8.1,13.2):
        m.light(*point(x-1.44,y,dz),5.77,"ff9249")
    # Canal-side service garden behind the tall curved screen.
    for x in (-70.85,-58.57,-46.29):
        slab(m,x,x+12.29,NORTH,NORTH+.76,SILL,8.03,WALL,COPING)
    slab(m,-51.1,-34.03,NORTH+.74,-3.52,SILL,8.0,WALL,TILE)
    slab(m,-71.1,-54.68,-11.92,-9.41,SILL,7.59,SOFFIT,COPING)
    if m.detail:
        for i in range(9):
            x = -69.7+i*1.72
            m.ellipsoid(*point(x,-10.7,7.56),1.19,.98,.93,MOSS,7,3)
        for i in range(5):
            x = -58.2+i*5.5
            slit(m,x,5.24,3.64,3.06,2.24,GLASS)
        for i in range(3):
            m.beam(*[(-91.4+i*2.39,1.46,z) for z in (3.05,13.1)],.091,FRAMES,6)
    # Illuminated threshold on the south side below the portal.
    for y in (11.88,16.63):
        m.light(*point(-72.24,y,.35),4.71,"ffac5b",True)


def galleries(m):
    # The high transverse vault carries the silhouette across both ranges.
    for a,b in [(NORTH,-.6),(-.6,SOUTH)]:
        span(m,a,b,-34,-19.36,17.58,3.24,turn=True)
    for x in (-33.61,-19.75):
        slab(m,x-.37,x+.37,NORTH,SOUTH,SILL,17.76,WALL,COPING)
    for y in (NORTH+.32,SOUTH-.32):
        slab(m,-34,-19.36,y-.32,y+.32,14,21.14,WALL,COPING)
    for j in range(10):
        x = -32.43+j*1.265
        slit(m,x,NORTH-.08,15.04-(j%3)*.26,.48,.21,SHADE)
    if m.detail:
        for k in range(5):
            for j in range(13):
                if (k*3+j*k+j)%7 in (0,4):
                    slit(m,-34.06,-12.5+j*2.32,12.3+.92*k,.44,.26,SHADE,True)
    for y in (-10.18,.56,12.16):
        m.light(*point(-35.87,y,12.7),10.21,"ff9d4e")
    for x in (-31,-22):
        m.light(*point(x,NORTH-1.51,7.19),10.33,"ffb764")
    # Large vault immediately behind the crossing. Shallow fan of skylights west.
    span(m,-19.36,-4.64,-.72,SOUTH,13.45,3.07,1.07)
    step = 55.57/14
    for j in range(14):
        a = -4.64+step*j
        span(m,a,a+step,-.72,SOUTH,13.51,3.57,rooflight=1.49)
    slab(m,50.84,51.63,-.72,SOUTH,SILL,17.19,WALL,COPING)
    for a,b in ((-19.36,-4.64),(-4.64,9.1),(9.1,23.2),(23.2,37.1),(37.1,51.57)):
        slab(m,a,b,SOUTH-.09,SOUTH+.08,SILL,13.72,WALL,COPING)
    if m.detail:
        for j in range(4):
            x = -13.63+j*17.95
            for i in range(3):
                slit(m,x+i*1.27,SOUTH+.26,3.43,1.13,3.16,GLASS)
            m.light(*point(x,SOUTH+.93,3.63),7.56,"ffa950")
        for j in range(8):
            slit(m,51.75,.93+2.32*j,3.16,2.13,4.84,GLASS,True)


def library(m):
    # Lower terrace, circular lightwell and recessed mechanical equipment.
    for a,b in [(-19.36,-4.62),(-4.62,6.18),(6.18,16.96)]:
        slab(m,a,b,NORTH,-.69,SILL,TERRACE,WALL,TILE)
        slab(m,a,b,NORTH,NORTH+.29,TERRACE,9.82,WALL,COPING)
    x,y = base(1.75,-6.87)
    m.column(x,y,TERRACE,2.52,.268,COPING,18)
    m.column(x,y,9.398,2.25,.03,GLASS,18)
    slab(m,16.96,36.87,NORTH,-.72,SILL,9.05,WALL,STONE)
    slab(m,16.96,36.87,NORTH,NORTH+.57,9.05,12.27,WALL,COPING)
    for x in (16.97,36.42):
        slab(m,x,x+.58,NORTH+.4,-.73,9.05,12.61,WALL,COPING)
    for j in range(8 if m.detail else 4):
        x = 18.76+j*(2.27 if m.detail else 4.56)
        for y in (-10.37,-6.21):
            dx = .885 if m.detail else 1.9
            slab(m,x-dx,x+dx,y-1.62,y+1.62,9.05,10.87,STONE,"c1b9a7")
            if m.detail:
                for offset in (-.72,.72):
                    m.column(*base(x,y+offset),10.87,.615,.088,FRAMES,7)
    # Small bridge and double-vaulted children's reading room, facing the plaza.
    slab(m,36.87,50.5,NORTH,-.7,SILL,7.16,SOFFIT,STONE)
    for a,b,h in [(50.45,60.86,2.38),(60.86,72.41,2.56)]:
        span(m,a,b,NORTH,1.99,11.27,1.59,h)
    slab(m,72.36,73.11,NORTH,1.99,SILL,15.55,WALL,COPING)
    for i in range(12):
        for j in range(7):
            if (i*7+j*5+2*i*j)%17 < 7 and (m.detail or (i+j)%5==0):
                slit(m,73.19, -12.51+1.16*i,7.96+.82*j,.62,.35,
                     LIT_ROOM if (i+j)%5==0 else GLASS, True)
    if m.detail:
        for x in (53.81,64.48):
            slit(m,x,2.24,3.22,4.67,2.72,GLASS)
    for y in (-11.07,-6.37,.12):
        m.light(*point(73.99,y,3.38),6.81,"ffac54",True)
    # Photovoltaic banks on the south terrace, following the chord of the base.
    for j in range(6):
        y = 2.93+1.83*j
        x = 70.74 if j<4 else 75.61
        m.quad(point(52.84,y,3.51),point(x,y,3.51),point(x,y+1.69,4.08),
               point(52.84,y+1.69,4.08),metal("303e51"))
        if m.detail:
            for i in range(11):
                t = 52.84+(x-52.84)*i/10
                m.wire(point(t,y,3.52),point(t,y+1.69,4.09),.037,STONE)
        for t in (53.17,x-.5):
            slab(m,t,t+.24,y+.68,y+1.02,2.93,3.79,FRAMES)


def build(m):
    deck(m)
    portals(m)
    galleries(m)
    library(m)
