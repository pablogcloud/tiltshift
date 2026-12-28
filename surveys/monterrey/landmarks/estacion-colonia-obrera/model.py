"""Estación Colonia Obrera · Monterrey, Nuevo León. Independent station study."""
from math import sin, pi
from art import metal, lit, glass, pavers

CENTER = -2.86
FLOOR = 16.03
HALL = 8.12
SLOPE = 0
ACCESS = [(-12.78, .43), (19.6, .08)]
BEARING = -68
Y = 1

PLACE = dict(name='Estación Colonia Obrera', at=[-100.2976067002, 25.6782684302],
             angle=-7.1141, group="building",
             view=[CENTER,Y,FLOOR-3,18.55,58,BEARING],
             detail=170, replace=[[0,Y,25,121]], clear=[[CENTER,Y,19,120]])

RED = metal("973534")
IVORY = "ded6bf"
STONE = "afa690"
WALK = pavers("d0bfa2")
DARK = "57463b"


def stairs(m, x, a, b, z, h, width):
    # Thin open-web flights let daylight through to the street.
    if not m.detail:
        m.quad((x-width/2,a,z),(x+width/2,a,z),(x+width/2,b,h),(x-width/2,b,h),STONE)
        for s in (-1,1):
            m.beam((x+s*width/2,a,z),(x+s*width/2,b,h),.23,RED,4)
        return
    n = max(5, round((h-z)/.18))
    for j in range(n):
        t = (j+.5)/n
        m.box(x, a+(b-a)*t, z+(h-z)*(j+1)/n-.31,
              width, abs(b-a)/n+.014, .31, STONE, top=IVORY)
    for s in (-1,1):
        u = x+s*(width/2-.08)
        m.beam((u,a,z-.27),(u,b,h-.27),.29,RED,4)
        m.beam((u,a,z+.94),(u,b,h+.94),.079,DARK,4)
        for j in range(7):
            y = a+(b-a)*j/6
            m.box(u,y,z+(h-z)*j/6,.09,.09,1,DARK)


def access(m, x, base):
    s = 1 if x>CENTER else -1
    m.box((x+CENTER)/2,Y,HALL-.83,abs(x-CENTER)+4,9,.83,STONE,top=WALK)
    for edge in [-4.4,4.4]:
        m.box((x+CENTER)/2,Y+edge,HALL,abs(x-CENTER)+4,.16,1.06,IVORY)
    m.box(x,Y,-.84,3.92,3.92,HALL+4.51,IVORY)
    m.box(x+s*1.98,Y,base+.47,.1,2.64,HALL+2.81-base,glass("708282"))
    m.box(x,Y,HALL+3.64,4.21,4.21,.27,RED)
    if m.detail:
        for a in (-1.42,1.42):
            m.box(x+s*2.05,Y+a,base,.18,.16,HALL+3.61-base,RED)
        m.box(x+s*2.32,Y,base+2.75,.86,3.26,.24,RED)
    # Two street staircases converge at the lift tower.
    for end in [-1,1]:
        stairs(m,x,Y+end*24.7,Y+end*4.5,base,HALL,3.6)
        m.column(x,Y+end*15,-.72,.58,(HALL+base)/2+.55,STONE,8)
        m.box(x,Y+end*25.42,base-.9,4.05,1.5,.94,STONE,top=WALK)
        m.light(x,Y+end*5,HALL+2,5.1,"ffd1a1",True)


def build(m):
    for x,z in ACCESS:
        access(m,x,z)
    for side in (-1,1):
        x = CENTER+side*6.52
        for j in range(6):
            y = Y-50+20*j
            h = FLOOR+SLOPE*(y-Y)
            m.box(x,y,h-1.04,3.66,20,1.04,IVORY,top=WALK)
            m.box(x-side*1.57,y,h,.27,20,.058,"d19c3e")
            m.box(x+side*1.79,y,h,.18,20,1.01,"ad9e88")
            if m.detail:
                m.box(x+side*1.86,y,h+1.03,.11,20,.13,RED)
                m.box(x,y,h+4.21,.27,11,.11,lit("fff1ca"))
            m.light(x,Y-50+20*j,h+3.85,7,"ffd49c")
        for t in (-1,1):
            start,stop=Y+4*t,Y+24*t
            stairs(m,x+side*2.44,start,stop,HALL,FLOOR+SLOPE*24*t,2.16)
            m.box(x+side*2.44,Y+25.1*t,FLOOR+SLOPE*25*t-.31,2.22,2.3,.31,IVORY)
        for j in range(5):
            y=Y-57.5+28.75*j
            m.box(CENTER+side*5.31,y,FLOOR-2.04+SLOPE*(y-Y),6.22,1.22,1.1,STONE)

    # Repeated red bow trusses supporting the continuous light canopy.
    n = 14 if m.detail else 6
    def arc(t,y):
        return CENTER+19.45*t-9.25,y,FLOOR+4.84+2.66*sin(pi*t)+SLOPE*(y-Y)
    for j in range(13):
        y = Y-60+j*10
        for s in (-1,1):
            x=CENTER+s*8.21
            h=FLOOR+SLOPE*(y-Y)
            m.box(x,y,h,.28,.29,5.64,RED)
            m.beam((x,y,h+3.71),(CENTER+s*4.7,y,h+6.64),.12,RED,4)
        for i in range(n):
            a,b=i/n,(i+1)/n
            u,v=arc(a,y),arc(b,y)
            if m.detail or j%3==0:
                m.beam(u,v,.132,RED,4)
            if j<12:
                p,q=arc(a,y+10),arc(b,y+10)
                def lift(r):
                    return r[0],r[1],r[2]+.088
                m.quad(lift(u),lift(v),lift(q),lift(p),"f1eade" if j%2 else "e7e3d7")
                if m.detail and i%3==0:
                    m.beam(u,p,.083,RED,4)
    for s in (-1,1):
        m.beam(arc((s+1)/2,Y-60),arc((s+1)/2,Y+60),.16,RED,4)
