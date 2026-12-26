"""Planetario Alfa · San Pedro Garza García, Nuevo León."""
from math import cos, radians, sin, sqrt, tau
from art import ashlar, glass, metal


PLACE = dict(
    name='Planetario Alfa',
    at=[-100.35784992, 25.63707571],
    angle=-16.55,
    group='building',
    view=[2.3, 2.99, 11.73, 19.61, 66, -55],
    detail=146,
    replace=[[[15.05, -16.0], [14.24, -15.73], [16.18, -13.19], [17.82, -10.19], [19.02, -6.94],
      [19.75, -3.51], [20.0, 0], [19.75, 3.51], [19.02, 6.94], [17.82, 10.19],
      [16.18, 13.19], [14.14, 15.87], [11.76, 18.16], [9.08, 20.0], [6.18, 21.35],
      [3.13, 22.17], [0, 22.45], [-3.13, 22.17], [-6.18, 21.35], [-9.08, 20.0],
      [-11.76, 18.16], [-14.14, 15.87], [-16.18, 13.19], [-17.82, 10.19], [-19.02, 6.94],
      [-19.75, 3.51], [-20.0, 0], [-19.75, -3.51], [-19.02, -6.94], [-17.82, -10.19],
      [-16.18, -13.19], [-14.24, -15.73], [-15.05, -16.0], [-16.75, -20.41],
      [-13.63, -21.56], [-6.6, -22.63], [6.6, -22.63], [8.8, -22.34], [13.63, -21.56],
      [16.75, -20.41]]],
    lot={'ground': [[-15.9, -15.29], [-18.11, -21.03], [-13.89, -22.58], [-6.68, -23.68],
                [6.67, -23.68], [8.95, -23.38], [13.9, -22.58], [18.11, -21.03],
                [15.9, -15.29], [17.06, -13.76], [18.78, -10.63], [20.03, -7.23],
                [20.79, -3.66], [21.05, 0], [20.79, 3.66], [20.03, 7.23], [18.78, 10.63],
                [17.06, 13.76], [14.93, 16.57], [12.43, 18.98], [9.6, 20.92], [6.54, 22.34],
                [3.31, 23.21], [0, 23.5], [-3.31, 23.21], [-6.54, 22.34], [-9.6, 20.92],
                [-12.43, 18.98], [-14.93, 16.57], [-17.06, 13.76], [-18.78, 10.63],
                [-20.03, 7.23], [-20.79, 3.66], [-21.05, 0], [-20.79, -3.66],
                [-20.03, -7.23], [-18.78, -10.63], [-17.06, -13.76]],
     'surface': 'plaza'},
)


# At the low entrance level a tilted circular section projects as an
# ellipse. The disk at the top is perpendicular to the drum axis.
PITCH = radians(27)
S, C = sin(PITCH), cos(PITCH)
R = 20.
H = 34.-R*S
SHIFT = H*S/C
SKIN = metal("d7d3c8")
FLUTE = metal("c2bfb7")
SHADOW = metal("817f78")
FLASH = metal("e7e2d6")
CAP = "c4beb0"
EDGE = "858179"
JOINT = "706e68"
STONE = ashlar("555b5d")
LINTEL = "7d8180"
GATE = metal("505756")
FOYER = glass("292f30")


def section(t,z,r):
    return r*cos(t),r*sin(t)/C+z*S/C,z


def lid(t,r,d=0):
    return r*cos(t),SHIFT+r*C*sin(t)-d*S,H-r*S*sin(t)-d*C


def cylinder(m):
    # The approaching visitor sees the tall end behind a low stone
    # retaining wall. Below the lintel the circular wall is interrupted.
    n = 144 if m.detail else 56
    step = tau/n
    for i in range(n):
        a,b = i*step,(i+1)*step
        low = 3.72 if sin(a+.5*step)<-.916 else 0.
        # Broad panels terminate in a narrow, recessed standing joint.
        # Retain the changing normals on the low-poly shell, too.
        edge = [(a,R-.20),(a+step*.12,R),(b-step*.12,R),(b,R-.20)]
        if not m.detail:
            edge = [(a,R-.23),(a+step*.17,R),(b,R-.23)]
        paint = (FLUTE,SKIN,SHADOW) if m.detail else (SHADOW,SKIN)
        for (u,p),(v,q),mat in zip(edge,edge[1:],paint):
            m.quad(section(u,low,p),section(v,low,q),
                   lid(v,q,.48),lid(u,p,.48),mat)
            # Fold the sheet in under the drip edge.
            m.quad(lid(u,p,.48),lid(v,q,.48),
                   lid(v,19.66,.48),lid(u,19.66,.48),EDGE)
        if m.detail:
            for h in (6.88,12.39,17.9,23.41,28.92):
                if h+.28<lid(b,R,.48)[2] and h+.28<lid(a,R,.48)[2]:
                    m.wire(section(a+step*.12,h,R+.028),
                           section(b-step*.12,h,R+.028),.018,EDGE)


def crown(m):
    # An inset reveal under the pale projecting drip edge. The near
    # rim has an additional inner return above the plain cap.
    n = 80 if m.detail else 40
    contour = [(19.78,.70,JOINT),(19.78,.29,EDGE),(20.02,.29,FLASH),
               (20.02,.02,FLASH),(19.57,.02,EDGE),(19.57,.24,CAP)]
    if not m.detail:
        contour = [(19.76,.7,JOINT),(19.76,.29,EDGE),(20,.29,FLASH),
                   (20,0,FLASH),(19.48,0,CAP)]
    center = lid(0,0,contour[-1][1])
    for i in range(n):
        a,b = tau*i/n,tau*(i+1)/n
        for (r,u,paint),(s,v,_) in zip(contour,contour[1:]):
            m.quad(lid(a,r,u),lid(b,r,u),lid(b,s,v),lid(a,s,v),paint)
        r,d,_ = contour[-1]
        m.tri(center,lid(a,r,d),lid(b,r,d),CAP)
    if m.detail:
        # Long subtle joint lines, no applied roof texture.
        for i in range(-7,8):
            x = i*2.5
            y = sqrt(19.42**2-x*x)
            p = [(x,SHIFT+t*C-.198*S,H-t*S-.198*C) for t in (-y,y)]
            m.wire(*p,.022,"a29e96")


def entrance(m):
    # The rough stone wall turns back into the slope at the outer ends.
    # Keep the portal clear below the concrete lintel.
    profile = [(6.6,-22.63),(8.8,-22.34),(13.63,-21.56),(16.75,-20.41),
               (15.05,-16),(12.,-12.05),(6.6,-12.05)]
    for side in (-1,1):
        wing = [(side*x,y)for x,y in profile]
        if side<0:
            wing.reverse()
        m.prism(wing,0,4.72,STONE,cap=LINTEL)
        m.prism(wing,4.72,4.86,LINTEL,cap="a2a39f")
        if m.detail:
            m.box(side*6.53,-21.3,.02,.16,2.46,3.48,"333c3b")
        m.light(side*6.18,-22.91,2.98,4.51,"ae9c79")
    m.box(0,-17.8,3.5,13.2,9.66,1.22,STONE,top=False)
    m.box(0,-17.8,4.72,13.2,9.66,.14,LINTEL,top="a2a39f")
    m.box(0,-21.78,3.43,13.05,1.81,.085,"a4a199")
    m.box(0,-19.15,0,13.26,1.2,3.5,FOYER,bottom=False)
    m.box(0,-21.26,0,13.4,3.21,.122,"908c84",bottom=False)
    m.box(0,-20.75,.12,13.12,.16,3.36,"252f32")
    for i in range(-4,5):
        m.box(1.59*i,-20.94,.122,.116,.21,3.36,GATE,bottom=False)
        if i<4 and m.detail:
            for j in (1,2,3,4):
                m.box(1.59*i+j*.318,-20.87,.13,.044,.095,3.28,metal("767c76"))
    if m.detail:
        for z in (.34,2.76,3.27):
            m.box(0,-21.07,z,12.93,.073,.069,GATE,bottom=False)
        for x in (-.13,.13):
            m.box(x,-21.12,1.01,.08,.13,.73,metal("979580"))
    m.light(0,-21.93,3.1,4.93,"a9916b")


def build(m):
    cylinder(m)
    crown(m)
    entrance(m)
    # Subtle security lighting only. The public museum is closed.
    for i in range(8):
        t = tau*(i+.5)/8
        z = 5.34 if sin(t)<-.7 else 1.21
        m.light(*section(t,z,20.81),8.93,"8d917e")
