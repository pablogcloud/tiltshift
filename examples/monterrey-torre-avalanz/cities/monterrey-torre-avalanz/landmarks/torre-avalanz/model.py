"""Torre Avalanz · San Pedro Garza García, Nuevo León."""
from art import rectangle, silvered, glass, metal, lit, warm


PLACE = dict(
    name='Torre Avalanz',
    at=[-100.3339309, 25.648706],
    angle=-3.8,
    group='building',
    view=[-3.31, 6.77, 86.02, 17.88, 60, -26.2],
    detail=87,
    replace=[[[-24, -8], [-19, -8], [-19, -10], [19, -10], [19, -8], [24, -8], [24, 8], [19, 8],
      [19, 10], [-19, 10], [-19, 8], [-24, 8]]],
    lot={'ground': [-27, -13, 27, 13], 'surface': 'plaza'},
)


STONE = "e7dfd1"
CHORD = metal("c1d0d6")
FASCIA = metal("354150")
RECESS = silvered("182536")
BLUE = lit("4e8fff")


def support(m,sign):
    # A high slot divides each service wall. Both cheeks taper toward
    # the last bank of suspended offices.
    x = sign*19.4
    m.box(x,0,0,7.4,3.5,164,RECESS,bottom=False)
    def slab(side,depth):
        return rectangle(x,side*(depth+1.53)/2,8.35,depth-1.53)

    for side in (-1,1):
        rise = ((0,8.94),(96,8.94),(114,7.85),(126.5,5.38),(167,5.38))
        for (a,d),(b,t) in zip(rise,rise[1:]):
            m.sides(slab(side,d),a,slab(side,t),b,STONE)
        m.cap(slab(side,5.38),167,"cbc8c1")
        m.light(x,side*9.4,7.5,18,"364aff")
        if m.detail:
            w = m.wall((x+4.15*side,8.94*side),(x-4.15*side,8.94*side))
            for z in range(4,95,4):
                w.panel(4.15,z,8.27,.076,"ccc6ba",.05)
            w.panel(2.07,0,.075,95.8,"cdcabc",.08)
            w.panel(6.22,0,.075,95.8,"cdcabc",.08)
    m.box(x,0,161.8,8.35,3.14,5.2,STONE,top="cbc8c1",bottom=False)
    for z in (6,55,109,159):
        m.box(sign*23.2,0,z,.2,3.16,.48,CHORD)
    if m.detail:
        for j in range(37):
            m.box(sign*23.14,0,4*j+5,.19,3.1,.21,FASCIA)
    m.light(x,0,167,2.05,"ff6e47",True)


def bridge(m,z,top,depth):
    # Each frame carries the block below it. Leave the bright crossed
    # diagonals open so the sky is visible between them.
    m.box(0,0,top-1.04,31.7,2*depth+1.1,1.04,FASCIA,top="8c98a2")
    for side in (-1,1):
        y = side*depth
        for level in (z,top-1.54):
            m.box(0,y,level,31.3,.67,.56,CHORD)
            m.box(0,y+side*.34,level+.15,31.2,.12,.26,BLUE)
        for i in range(3):
            x = -15.45+10.3*i
            for a,b in ((z+.28,top-1.26),(top-1.26,z+.28)):
                m.beam((x,y,a),(x+10.3,y,b),.37,CHORD,n=6 if m.detail else 4)
                m.wire((x,y+side*.33,a),(x+10.3,y+side*.33,b),.17,BLUE)
            if m.detail:
                m.box(x,y,z+.22,.38,.52,top-z-1.41,CHORD)
                m.box(x+5.15,y,(z+top)/2-.95,1.16,.81,.89,CHORD)
        for x in (-10,10):
            m.light(x,y+side*.2,z+2.9,9.6,"345dff")
    if m.detail:
        for x in (-10.3,0,10.3):
            m.box(x,0,top-1.45,.47,depth*2,.54,CHORD)


def suspended(m,z,top,half_depth,levels,bank):
    # Horizontal blue-grey glass strips, opaque spandrels and a few
    # occupied suites are shared between levels of detail.
    width = 31.35
    pitch = (top-z)/levels
    ring = rectangle(0,0,width,half_depth*2)
    m.box(0,0,z,width,half_depth*2,top-z,RECESS,top="72818b")
    m.box(0,0,z-.41,width+.26,half_depth*2+.26,.47,FASCIA,top=False)
    for side,w in enumerate(m.walls(ring)):
        n = 16 if side%2==0 else 9
        length = w.length
        for j in range(levels):
            a = z+pitch*j
            glaze = glass(("354f5c","42626b","344c5b","405969")[(j+2*bank)%4])
            w.panel(length/2,a+.56,length,pitch*.58,glaze,.08)
            if side%2==0 and (j+2*bank+side)%5==1:
                bay = (j*3+bank*2+side*5)%10+1
                w.panel((bay+1.5)*length/n,a+.67,length*3/n,pitch*.47,warm("778686"),.145)
            if m.detail:
                w.panel(length/2,a+.37,length,.094,metal("6d828a"),.14)
                w.panel(length/2,a+pitch*.75,length,.14,FASCIA,.12)
                for k in range(1,n):
                    w.panel(k*length/n,a+.55,.155,pitch*.60,FASCIA,.22)
        if m.detail:
            for k in (0,n):
                w.box(k*length/n,z,.22,.28,top-z,FASCIA,.15)
            if side%2==0:
                for k in (1,5,11,15):
                    w.box(k*length/n,z,.17,.29,top-z,metal("3c5260"),.19)


def entry(m):
    m.box(0,0,0,30.9,15.5,5.62,glass("324d59"),bottom=False)
    for side in (-1,1):
        m.box(0,side*8.4,4.35,23,7.5,.46,FASCIA,top="9da9aa")
        m.box(0,side*12.18,4.44,22.7,.12,.2,lit("eee5c7"))
        m.box(0,side*7.79,0,8.5,.28,4,warm("967d61"))
        for x in (-9.7,9.7):
            m.box(x,side*11.65,0,.44,.47,4.35,CHORD,bottom=False)
            m.light(x,side*9.91,3.95,8,"f6c891")
        if m.detail:
            for j in range(-7,8):
                m.box(j*2.06,side*7.99,0,.15,.23,4.35,CHORD,bottom=False)
            for j in range(3):
                m.box(0,side*(10.75+j*.63),0,16+j,.72,.42-j*.12,"c7c7bc",bottom=False)


def build(m):
    for side in (-1,1):
        support(m,side)
    entry(m)
    suspended(m,5.55,49.5,11.24,11,0)
    bridge(m,49.5,59.1,6.7)
    suspended(m,59.35,101.5,10.33,11,1)
    bridge(m,101.5,111.4,6.2)
    suspended(m,111.7,157.7,5.87,12,2)
    bridge(m,157.7,167,4.5)
