"""Embarcadero de los museos · local study, Monterrey, Nuevo León."""
from art import lit, metal, pavers

PLACE = dict(name="Embarcadero de los museos", at=[-100.307138065, 25.671290954],
             angle=0, group="attraction", view=[1, 0, 3, 19.72, 53, 50],
             detail=130)

STONE = "b19676"
EDGE = "ebdbbd"
RAIL = metal("5c5145")
WALK = pavers("d5bf9e")


def handrail(m, a, b, bays):
    m.beam(a, b, .073, RAIL, 4)
    if not m.detail:
        return
    for j in range(bays+1):
        x, y, z = (s+(t-s)*j/bays for s,t in zip(a,b))
        m.column(x,y,z-1.14,.059,1.14,RAIL,5)


def terrace(m):
    # The foot of the stairs meets the quay. The head joins the existing
    # upper apron at its new opening. The landing separates two equal runs.
    m.box(-.7,2.78,0,5.4,16.36,.56,STONE,top=WALK,bottom=False)
    m.box(7.68,-7.3,0,22.16,3.8,.56,STONE,top=WALK,bottom=False)
    m.box(13.36,4.1,0,10.72,16.2,6.46,STONE,top=WALK,bottom=False)
    m.box(5,-4.7,0,6,1.4,.56,STONE,top=WALK,bottom=False)
    m.box(5,4.1,0,6,1.8,3.51,STONE,top=WALK,bottom=False)
    # Top surface descends toward the mooring, uninterrupted at either end.
    n = 18 if m.detail else 9
    for floor, y in [(.56,-4), (3.51,5)]:
        for j in range(n):
            h = floor+2.95*(j+1)/n
            m.box(5,y+7.2*(j+.5)/n,0,6,7.2/n,h,"b89f7d",top=EDGE,bottom=False)
        for x in (2.09,5,7.91):
            handrail(m,(x,y,floor+1.07),(x,y+7.2,floor+4.02),6)
            if y<0:
                handrail(m,(x,3.2,4.02),(x,5,4.02),1)
    handrail(m,(8.2,-3.75,7.49),(8.2,12.2,7.49),9)
    handrail(m,(8.2,-3.75,7.49),(18.65,-3.75,7.49),6)
    for j in range(3):
        x = 9.6+3.45*j
        m.box(x,-4.06,0,.39,.24,6.47,"ccae88",bottom=False)
        m.box(x,-4.24,2.1,.45,.16,.27,lit("ffdc9b"))
        m.light(x,-4.47,2.25,5,"ffce88")
    for j in range(5):
        y = -3.5+j*3.2
        m.column(-3.21,y,.56,.115,.32,RAIL,7)
        m.column(-3.21,y,.87,.16,.065,RAIL,7)
        if m.detail:
            m.box(-3.48,y,.17,.19,.72,.39,"474343")
    if m.detail:
        m.box(-3.03,2.78,.569,.21,16.34,.038,"efd786")
        for j in range(4):
            y = 6.9+j*1.25
            for x in (-2.5,.6):
                m.column(x,y,.55,.066,1,RAIL,5)
            m.beam((-2.5,y,1.52),(.6,y,1.52),.05,RAIL,5)


def launch(m):
    # Moored on the east side of the turning pool. Static, with no lettering.
    x = -5.41
    hull = [(x-1.12,-4.15),(x+1.12,-4.15),(x+1.58,-3.43),
            (x+1.58,4.6),(x-1.58,4.6),(x-1.58,-3.43)]
    m.prism(hull,.032,.69,"eee7d4",cap="99775a")
    m.prism(hull,.43,.51,"3a656d",cap=False)
    for s in (-1,1):
        m.box(x+s*1.53,.55,.69,.11,8.1,.45,"ede8d7")
        m.box(x+s*1.53,.55,1.14,.14,8.1,.1,"b97548")
        for k in range(5):
            m.column(x+s*1.48,-3.09+k*1.9,.69,.056,1.94,metal("cbd0bf"),5)
    # Cambered canvas and tubular end bows.
    n = 8 if m.detail else 4
    def rib(j,y):
        t = 2*j/n-1
        return x+1.61*t, y, 2.57+.46*(1-t*t)
    for j in range(n):
        m.quad(rib(j,-3.24),rib(j+1,-3.24),rib(j+1,4.63),rib(j,4.63),
               "16837a" if j%2 else "217a71")
        for y in (-3.24,4.63):
            m.beam(rib(j,y),rib(j+1,y),.047,EDGE,4)
    if m.detail:
        for j in range(7):
            y = -2.7+j*.88
            m.box(x,y,.78,2.68,.43,.24,"ae8057",top="d5a56d")
            m.box(x,y+.19,1.02,2.68,.07,.39,"905e43")
        m.box(x+.67,3.95,.69,.84,.68,.88,"e5e6d5")
        for s in (-1,1):
            m.beam((x+1.58,s*3.1+.2,1.19),(-3.21,s*3.2-.3,.84),.033,"74583f",4)
    m.light(x,.64,2.42,3.1,"ffd392",True)


def build(m):
    terrace(m)
    launch(m)
