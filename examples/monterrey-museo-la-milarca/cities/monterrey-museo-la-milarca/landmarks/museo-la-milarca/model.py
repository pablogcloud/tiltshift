"""Museo La Milarca · San Pedro Garza García, Nuevo León."""
from math import cos, pi, sin, sqrt, tau
from art import circle, edges, glass, metal, pavers, rectangle, shingle, warm


PLACE = dict(
    name='Museo La Milarca',
    at=[-100.32727878, 25.64426358],
    angle=0,
    group='building',
    view=[0.6, -1.67, 5.64, 19.53, 63, -37],
    detail=142,
    replace=[[[0.1, -14.18], [6.05, -14.18], [6.05, -15.16], [15.88, -15.16], [18.21, -17.44],
      [22.45, -17.44], [25.08, -14.82], [25.08, -10.32], [23.01, -8.25], [23.01, -4.72],
      [23.99, -4.72], [23.99, -6.34], [27.68, -6.34], [27.68, -4.72], [28.97, -4.72],
      [34.72, -0.64], [34.72, 6.98], [28.97, 10.95], [0.62, 10.95], [0.62, -7.28],
      [0.1, -7.28]],
     [[-21.27, -17.35], [-1.79, -17.35], [-1.79, -14.19], [0.03, -14.19], [0.03, -7.28],
      [-21.27, -7.28]],
     [[-22.61, -7.22], [-18.04, -7.22], [-18.04, -3.77], [-17.44, -3.77], [-17.44, 10.98],
      [-24.14, 10.98], [-24.14, 8.24], [-40.53, 8.24], [-40.53, -1.33], [-35.66, -1.33],
      [-35.66, -4.82], [-22.61, -4.82]],
     [[-3.13, 16.55], [-4.76, 18.18], [-7.06, 18.18], [-8.69, 16.55], [-8.69, 14.25],
      [-7.06, 12.62], [-4.76, 12.62], [-3.13, 14.25]]],
    lot={'ground': [[-41.6, -2.4], [-36.85, -2.4], [-36.85, -5.95], [-23.72, -5.95],
                [-23.72, -9.02], [-22.35, -9.02], [-22.35, -18.46], [-0.72, -18.46],
                [-0.72, -16.16], [15.1, -16.16], [17.7, -18.64], [22.99, -18.64],
                [27.05, -15.08], [27.05, -9.65], [23.84, -7.89], [23.84, -7.49],
                [28.75, -7.49], [28.75, -6.03], [29.55, -6.03], [35.84, -1.4], [35.84, 7.64],
                [29.44, 12.26], [-1.3, 12.26], [-2.12, 19.48], [-10.04, 19.48],
                [-10.04, 12.15], [-25.27, 12.15], [-25.27, 9.42], [-41.6, 9.42]],
     'surface': 'lawn'},
)


# The galleries surround a paved court. The small octagon stands by itself on
# its northern edge. Coordinates are metres in the same frame as the masks.
LIME = "f3e9d8"
OCHRE = "d7c6af"
WHITE = "feefd8"
REVEAL = "9f9283"
FRAME = "533c32"
PANE = glass("435250")
EDGE = "af8b6b"
STONE = "d2bda2"
DARK = glass("303b3d")
AMBER = warm("78593e")
RAIN = metal("a96543")
ROSE = shingle("b5633d")
OLD = shingle("97523b")
TILE = shingle("c36d42")
GRAVEL = "ada9a2"


def slates(m, plan, apex, level, pigment):
    # Consecutive eaves can share a ridge end. The eastern apse and both
    # octagons need individual hip faces all the way around their ends.
    m.prism(plan, level-.17, level, FRAME, cap=False, bottom=True)
    for j,(a,b) in enumerate(edges(plan)):
        p,q = apex[j],apex[(j+1)%len(plan)]
        if p==q:
            m.tri((*a,level),(*b,level),p,pigment)
        else:
            m.quad((*a,level),(*b,level),q,p,pigment)
            if p<q:
                m.beam(p,q,.068,EDGE,5)
            if m.detail and max(abs(q[0]-p[0]),abs(q[1]-p[1]))>6:
                steps = int(max(abs(b[0]-a[0]),abs(b[1]-a[1]))/.32)
                for i in range(1,steps):
                    t = i/steps
                    m.wire((a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1]),level+.019),
                           (p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1]),p[2]+.019),
                           .023,"ce8861" if i%5 else "8f4833")
        if m.detail:
            m.wire((*a,level+.024),p,.051,"c58053")
            m.wire((*a,level-.07),(*b,level-.07),.057,RAIN)


def hip(m,x,y,w,d,level,rise,inset,pigment=OLD):
    plan = rectangle(x,y,w,d)
    h = level+rise
    if w>d:
        p,q = (x-w/2+inset,y,h),(x+w/2-inset,y,h)
        ridge = [p,q,q,p]
    else:
        p,q = (x,y-d/2+inset,h),(x,y+d/2-inset,h)
        ridge = [p,p,q,q]
    slates(m,plan,ridge,level,pigment)


def pipe(w,s,h,over=.43):
    m = w.model
    if m.detail:
        m.wire(w.pt(s,.24,.085),w.pt(s,h-.61,.085),.052,RAIN)
        m.wire(w.pt(s,h-.61,.085),w.pt(s,h-.1,over),.052,RAIN)
        w.box(s,.05,.18,.13,.19,FRAME,.087)


def glow_at(w,s,reach):
    w.model.light(*w.pt(s,.31,.55),reach*1.38,"ffbb63",True)


def recess(w,s,z,width,height,material=PANE):
    # A broad stucco reveal around deeper, dark timber frames.
    m = w.model
    w.panel(s,z,width,height,REVEAL,.042)
    w.panel(s,z+.065,width-.12,height-.125,material,.074)
    if m.detail:
        for side in (-1,1):
            w.panel(s+side*(width/2-.087),z+.043,.065,height-.086,FRAME,.102)
        w.panel(s,z+.05,width,.06,FRAME,.093)
        w.panel(s,z+height-.076,width,.075,FRAME,.093)
        if width>1.48:
            w.panel(s,z+.056,.062,height-.11,FRAME,.12)
        if height>3.3:
            w.panel(s,z+2.46,width,.081,FRAME,.125)
        if z>.16 and width>1.8:
            w.box(s,z-.067,width+.14,.18,.091,OCHRE,.085)


def pair(w,s,h,spacing=.94,width=.67,depth=1.18,n=2):
    if w.model.detail:
        for i in range(n):
            recess(w,s+spacing*(i-(n-1)*.5),h,width,depth,DARK)
    else:
        w.panel(s,h,width+spacing*(n-1),depth,DARK,.053)


def lancet(w,s,z,width,height,gothic=False,lights=3):
    # Rounded timber windows on the main hall. Tall masonry inserts elsewhere
    # use a pointed arch, a simple foil motif and shorter secondary lights.
    m = w.model
    r = width/2
    rise = r*(1.47 if gothic else 1)
    spring = z+height-rise
    n = 18 if m.detail else 6
    def profile(t):
        if gothic:
            return (s+r*t, spring+rise*sqrt(max(0,1-(t*t+abs(t))/2)))
        return (s+r*t,spring+rise*sqrt(max(0,1-t*t)))
    def pt(t,offset):
        return w.pt(*profile(t),offset)
    outline = [w.pt(s-r,z,.121)] + [pt(-cos(pi*i/n),.121) for i in range(n+1)]
    outline += [w.pt(s+r,z,.121)]
    fill = AMBER if gothic and width<2.5 else DARK
    w.panel(s,z,width,spring-z,fill,.077)
    for i in range(n):
        a,b = -cos(pi*i/n),-cos(pi*(i+1)/n)
        m.tri(w.pt(s,spring,.077),pt(b,.077),pt(a,.077),fill)
    color = STONE if gothic else FRAME
    for a,b in zip(outline,outline[1:]):
        if m.detail:
            m.beam(a,b,.108 if gothic else .077,color,5)
        else:
            m.wire(a,b,.109,color)
    w.panel(s,z,width,.114,color,.116)
    for i in range(1,lights):
        x = 2*i/lights-1
        top = spring if gothic else profile(x)[1]
        w.panel(s+x*r,z,.11 if gothic else .075,top-z,color,.123)
    if not m.detail:
        return
    if not gothic:
        for i in range(1,4):
            w.panel(s,z+(spring-z)*i/3,width,.073,FRAME,.134)
        return
    for i in range(lights):
        x = s-r+width*(i+.5)/lights
        ring = [w.pt(x+r/lights*cos(i*pi/9),spring+.53*r*sin(i*pi/9),.162)
                for i in range(10)]
        for a,b in zip(ring,ring[1:]):
            m.wire(a,b,.058,STONE)
    for off,radius,dz in [(0,.315,.91),(-.475,.19,.64),(.475,.19,.64)]:
        ring = [w.pt(s+r*(off+radius*cos(i*tau/12)),
                     spring+r*(dz+radius*sin(i*tau/12)),.152) for i in range(12)]
        for a,b in edges(ring):
            m.wire(a,b,.056,STONE)


def flue(m,x,y,z,h,scale):
    # Tapered masonry shoulders and square cap. Level is the roof penetration.
    for a,b,w1,w2 in [(-1.57,.18,2.62,2.62),(.18,.46,2.49,1.73),
                       (.46,.81,1.73,1.21),(.81,h,1.21,1.21)]:
        m.prism(rectangle(x,y,w1*scale,.953*scale),z+a,z+b,LIME,
                roof=rectangle(x,y,w2*scale,.953*scale))
    m.box(x,y,z+h,1.53*scale,1.32*scale,.118,WHITE)
    m.prism(rectangle(x,y,1.53*scale,1.32*scale),z+h+.118,z+h+.31,OCHRE,
            roof=rectangle(x,y,1.03*scale,.87*scale))


def long_hall(m):
    # Long pitched roof ending in a broad polygonal apse with a high flue.
    plan = [(.62,-4.72),(28.97,-4.72),(34.72,-.64),(34.72,6.98),
            (28.97,10.95),(.62,10.95)]
    eaves = [(.03,-5.34),(29.23,-5.34),(35.35,-.93),(35.35,7.27),
             (29.23,11.57),(.03,11.57)]
    m.prism(plan,0,10.71,LIME,OCHRE)
    p,q = (1.28,3.115,14.50),(27.44,3.115,14.50)
    slates(m,eaves,[p,q,q,q,q,p],10.81,TILE)
    flue(m,1.16,3.115,14.06,1.39,.71)
    flue(m,33.28,3.115,11.7,2.17,1.14)
    w = m.wall(plan[4],plan[5])
    # Northern clerestory. Broad round arch over the reflecting garden.
    lancet(w,20.37,.12,4.34,8.58)
    for s in (15.32,25.2):
        pair(w,s,8.09)
    recess(w,15.32,4.22,2.04,2.61)
    recess(w,25.2,.86,3.81,1.48)
    for s in (17.79,22.96,27.96):
        w.box(s,0,.275,.39,9.79,LIME,.16)
        pipe(w,s+.22,10.79,.65)
        glow_at(w,s,3.42)
    for s in (2.63,7.46,11.51):
        pair(w,s,8.09)
        if s!=11.51:
            recess(w,s,4.38,2.04,2.21)
        pipe(w,s-2.19,10.79,.65)
        glow_at(w,s-2.16,2.97)
    for j in (1,3):
        w = m.wall(plan[j],plan[j+1])
        recess(w,w.length/2,6.56,2.63,2.44)
        glow_at(w,w.length/2,3.36)
        pipe(w,.16,10.76,.6)
        pipe(w,w.length-.16,10.76,.6)
    w = m.wall(plan[5],plan[0])
    lancet(w,6.39,.24,3.64,7.27,True)
    pair(w,12.62,8.07)
    glow_at(w,4.07,4.52)
    glow_at(w,8.76,4.52)
    w = m.wall(plan[0],plan[1])
    pair(w,3.41,8.24)
    lancet(w,10.06,3.1,4.32,6.05)
    recess(w,26.23,6.05,1.37,1.79)
    for s in (.19,16.54,28.03):
        pipe(w,s,10.77,.65)


def entrance(m):
    # Two successive tiled shoulders turn toward the tall southeast entrance.
    m.box(3.14,-10.73,0,6.15,6.90,5.99,LIME,bottom=False)
    m.box(8.61,-8.5,0,16,7.8,6.63,LIME,bottom=False)
    m.box(10.76,-13.55,0,9.41,3.22,3.92,LIME,bottom=False)
    hip(m,10.47,-9.90,14.24,8.53,6.78,1.86,3.4,ROSE)
    hip(m,3.18,-9.26,6.81,10.71,6.74,1.65,2.83,ROSE)
    m.box(3.14,-10.71,5.88,6.15,6.89,.76,LIME)
    # Lower roof slopes toward the narrow windows facing the park.
    m.quad((5.74,-15.65,3.92),(16.17,-15.65,3.92),
           (16.17,-12.26,6.48),(5.74,-12.26,6.48),ROSE)
    m.tri((5.74,-15.65,3.92),(5.74,-12.26,6.48),(5.74,-12.26,3.92),OCHRE)
    w = m.wall((6.05,-15.16),(15.47,-15.16))
    for j in range(4):
        recess(w,1.08+1.67*j,.82,.77,2.33,AMBER if j==2 else PANE)
    w = m.wall((.065,-14.18),(6.06,-14.18))
    for s in (1.15,3.38,4.66):
        recess(w,s,.74,.75,2.12)
    glow_at(w,2.11,3.14)
    w = m.wall((.62,3.11),(.62,-7.2))
    pipe(w,1.07,10.78,.56)
    m.box(18.96,-6.52,0,8.1,4.47,7.84,LIME,bottom=False)
    w = m.wall((23.01,-8.75),(23.01,-4.42))
    lancet(w,2.24,.17,3.42,6.41,True,4)
    glow_at(w,2.24,3.73)
    m.light(*w.pt(2.24,4.57,.34),3.23,"ffca89")
    hip(m,18.98,-6.39,8.86,5.55,7.92,1.56,.65,TILE)
    # Stair return and its single pair of high openings.
    m.box(25.83,-5.48,0,3.67,1.68,8.27,LIME,bottom=False)
    m.quad((23.64,-6.77,8.35),(28.02,-6.77,8.35),
           (28.02,-4.41,9.23),(23.64,-4.41,9.23),ROSE)
    for x in (24.01,27.64):
        m.tri((x,-6.32,8.27),(x,-4.72,8.27),(x,-4.72,9.13),LIME)
    w = m.wall((24,-6.32),(27.66,-6.32))
    glow_at(w,.57,2.49)
    for z in (1.1,5.4):
        recess(w,1.82,z,1.24,1.41)
    pipe(w,3.43,8.35)
    # The eastern tall lantern is integral to the lower range.
    plan = [(15.46,-10.32),(15.46,-14.82),(18.21,-17.44),(22.45,-17.44),
            (25.08,-14.82),(25.08,-10.32),(22.45,-7.68),(18.21,-7.68)]
    m.prism(plan,0,8.16,LIME,OCHRE)
    roof = [(20.28+(x-20.28)*1.12,-12.56+(y+12.56)*1.12) for x,y in plan]
    slates(m,roof,[(20.28,-12.56,12.18)]*8,8.25,TILE)
    for i,w in enumerate(m.walls(plan)):
        c = w.length/2
        if i in (0,6,7):
            continue
        pair(w,c,6.6,.73,.57,.89,3 if i in (2,3) else 2)
        if i==3:
            recess(w,c,.041,2.43,2.68,FRAME)
            w.box(c,.068,3.04,1.39,.071,REVEAL,.58)
            plan = [w.xy(s,t) for s,t in ((c-1.57,1.42),(c+1.57,1.42),
                                          (c+1.57,-.04),(c-1.57,-.04))]
            p,q = w.pt(c-1.11,3.57,.11),w.pt(c+1.11,3.57,.11)
            slates(m,plan,[p,q,q,p],2.91,TILE)
            for d in (-1,1):
                w.box(c+d*1.36,0,.22,.18,2.87,WHITE,.07)
            w.panel(c,.12,1.94,2.48,DARK,.125)
            if m.detail:
                w.panel(c,.13,.08,2.42,FRAME,.149)
                for t in (.77,1.46,2.15):
                    w.panel(c,t,1.94,.057,FRAME,.161)
            m.light(*w.pt(c,1.44,.82),4.41,"ffcf84")
            for end in (-1,1):
                glow_at(w,c+end*1.29,2.22)
        if i==2:
            recess(w,c-1.19,.46,1.05,1.62)
        pipe(w,.13,8.2,.55)


def west_and_south(m):
    # The lower nave has a stone window and paired clerestories facing south.
    m.box(-11.53,-12.315,0,19.48,10.07,7.59,LIME,bottom=False)
    m.box(-.84,-10.755,0,1.94,6.85,5.53,LIME,bottom=False)
    m.box(-.84,-10.77,5.53,2.21,6.98,.17,REVEAL,top=GRAVEL)
    hip(m,-11.53,-12.315,20.66,11.25,7.69,2.87,4.48)
    w = m.wall((-21.27,-17.35),(-1.79,-17.35))
    lancet(w,10.79,.21,4.15,5.65,True,3)
    for x in (2.93,6.81,14.97,17.51):
        pair(w,x,5.72,.76,.59,1.05)
    for x in (.14,8.3,13.23,19.35):
        pipe(w,x,7.67,.61)
    glow_at(w,8.54,3.07)
    glow_at(w,13.27,3.07)
    w = m.wall((-21.27,-7.28),(-21.27,-17.35))
    pair(w,5.14,5.86)
    for s in (3.07,5.1,7.18):
        recess(w,s,.76,1.42,2.17)
    w = m.wall((-1.79,-7.28),(-21.27,-7.28))
    recess(w,8.61,.07,2.25,3.12,AMBER)
    for x in (3.96,8.61,13.26):
        pair(w,x,5.99,.75,.51,.86)
        glow_at(w,x,3.36)
        if x!=8.61:
            recess(w,x,.52,2.39,2.18)
    # A covered walk enters the court between the hipped ranges.
    m.box(-9.73,-6.35,3.37,17.2,2.47,.16,OCHRE)
    for j in range(5):
        m.box(-1.39-j*4.18,-5.37,0,.19,.21,3.37,REVEAL)
    if m.detail:
        for j in range(18):
            m.box(-1.75-j*.94,-6.31,3.07,.076,2.35,.21,FRAME)
        m.box(-9.74,-5.33,3.25,17.26,.15,.19,FRAME)
    for u in (4.91,16.79):
        m.light(-u,-6.21,2.89,4.68,"ffca80")
    # The north-south hall has a shorter roof and shares one side with the
    # low, flat service range. Their contours meet along the long wall.
    m.box(-20.79,3.605,0,6.7,14.75,5.97,LIME,bottom=False)
    m.box(-20.325,-5.5,0,4.57,3.57,3.39,LIME,bottom=False)
    m.box(-20.325,-5.5,3.39,4.72,3.67,.19,OCHRE)
    hip(m,-20.79,3.605,7.77,15.88,6.07,2.09,3.54)
    w = m.wall((-17.44,-3.77),(-17.44,10.98))
    for s in (2.03,7.33,12.58):
        if s==7.33:
            lancet(w,s,.19,2.72,4.58,True,2)
        else:
            pair(w,s,4.23,.72,.52,.86)
            recess(w,s,.29,1.97,2.42)
        glow_at(w,s+.93,3.25)
    for s in (.17,14.57):
        pipe(w,s,6.09,.51)
    w = m.wall((-17.44,10.98),(-24.14,10.98))
    recess(w,3.34,.055,2.93,4.65)
    w.panel(3.34,2.66,2.67,1.89,AMBER,.089)
    glow_at(w,1.26,3.12)
    glow_at(w,5.43,3.12)
    service = [(-40.53,-1.33),(-35.66,-1.33),(-35.66,-4.82),(-22.6,-4.82),
               (-22.6,-3.84),(-24.13,-3.84),(-24.13,8.24),(-40.53,8.24)]
    m.prism(service,0,3.29,LIME,GRAVEL)
    for w in m.walls(service):
        w.box(w.length/2,3.29,w.length,.19,.35,LIME)
    w = m.wall((-24.13,8.24),(-40.53,8.24))
    recess(w,2.29,0,2.25,2.46,FRAME)
    for s in (6.95,12.21):
        pair(w,s,1.92,.83,.62,.67)
        glow_at(w,s,3.24)
    if m.detail:
        w = m.wall((-40.53,8.24),(-40.53,-1.33))
        for s in (2.18,6.72):
            pair(w,s,1.92,.83,.62,.67)
        w = m.wall((-35.66,-4.82),(-22.6,-4.82))
        for s in (2.17,4.11,6.22,11.28):
            recess(w,s,1.56,1.18,.96)


def pavilion(m):
    # Only the architecture of the detached eight-sided room is included.
    x,y = -5.91,15.4
    plan = circle(x,y,3.01,8,pi/8)
    m.prism(plan,0,6.48,LIME,OCHRE)
    roof = circle(x,y,3.73,8,pi/8)
    slates(m,roof,[(x,y,8.82)]*8,6.61,OLD)
    for i,w in enumerate(m.walls(plan)):
        a = w.length/2
        pair(w,a,4.96,.603,.48,.78)
        if i in (0,2,4,6):
            lancet(w,a,.68,1.51,2.77,True,2)
        elif i==5:
            recess(w,a,0,1.34,2.68,AMBER)
        if i in (0,2,4,5,6):
            glow_at(w,a,2.52)
        if m.detail:
            for j in range(4):
                u = w.length*(j+.5)/4
                m.beam(w.pt(u,6.34,-.06),w.pt(u,6.47,.64),.049,FRAME,4)
            if i in (0,4):
                pipe(w,.09,6.61,.65)


def courtyard(m):
    m.box(-8.41,2.07,0,18.07,18.73,.108,pavers("d8c7b4"),bottom=False)
    if m.detail:
        for j in range(4):
            m.box(-15.75+j*4.79,2.07,.108,.25,18.66,.014,"ac8570")
            m.box(-8.41,-5.62+j*5.13,.122,17.98,.27,.015,"b28770")


def build(m):
    long_hall(m)
    entrance(m)
    west_and_south(m)
    pavilion(m)
    courtyard(m)
