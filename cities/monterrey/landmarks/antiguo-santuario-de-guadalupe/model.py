"""Antiguo Santuario de Nuestra Señora de Guadalupe · Monterrey, Nuevo León. Terrain study for city integration."""
from math import cos, pi, sin

from art import glass, metal, rectangle, warm, washed


PLACE = dict(
    name='Antiguo Santuario de Nuestra Señora de Guadalupe',
    at=[-100.314412379, 25.657003755],
    angle=169.45,
    group='building',
    view=[-0.18, -1.49, 6.08, 19.58, 62, 157],
    detail=55,
    replace=[[[-7.6, -17.2], [-5.94, -17.2], [-5.94, -23.25], [2.94, -23.25], [2.94, -17.2],
      [4.6, -17.2], [4.6, 6.75], [11.65, 6.75], [11.65, 18.9], [4.6, 18.9], [4.6, 25.5],
      [-7.6, 25.5], [-7.6, 18.9], [-14.65, 18.9], [-14.65, 6.75], [-7.6, 6.75]]],
)


X, Y = -1.5, -20.1
CROSSING = 12.97
DECK = 1.26
OCHRE = 'e2aa47'
STUCCO = 'f5cb69'
YELLOW = 'ecc675'
PARCHMENT = 'f1dba6'
RED = '962f29'
RUST = 'b34930'
DEEP = '6f2420'
LIME = 'f0e4c7'
VAULT = 'ddd2b8'
LEAD = metal('777367')
IRON = metal('4e473e')
BELL = metal('76532f')
GLASS = glass('384448')
DOOR = '6c4131'
ASHLAR = 'aba297'
GRANITE = '918981'
WASH = washed('f6cb77')


def crest(m, x, y, z, scale):
    if m.detail:
        m.lathe(x, y, [(r*scale,z+v*scale) for r,v in (
            (.13,0),(.15,.21),(.27,.44),(.18,.62),(.06,.69),(.025,.93))], RUST, 7)
    else:
        m.column(x,y,z,.17*scale,.72*scale,RED,5,.07*scale)


def cross(m, x, y, z, height, tint):
    b = .09*height
    m.box(x,y,z,b,b,height,tint)
    m.box(x,y,z+height*.64,height*.58,b,b,tint)


def ring(w, s, spring, r, width, out, color, n):
    m = w.model
    for i in range(n):
        def point(j, radius):
            a = pi*j/n
            return w.pt(s+radius*cos(a), spring+radius*sin(a), out)
        m.quad(point(i,r), point(i,r+width), point(i+1,r+width),
               point(i+1,r),color)


def checkers(w, s, floor, h, r, out, n):
    for sign in (-1,1):
        w.panel(s+sign*(r+.095),floor,.19,h,RED,out)
        for j in range(n):
            w.panel(s+sign*(r+.282),floor+(j+.19)*h/n,.21,h*.46/n,RED,out)


def opening(w, s, z, width, cap, thick, trim):
    """Voided masonry arch, with an intrados and a painted outer band."""
    m = w.model
    r = width/2
    spring = cap-.43-r
    n = 9 if m.detail else 5
    for i in range(n):
        def at(j,d):
            a = pi*j/n
            return w.pt(s+r*cos(a),spring+r*sin(a),d)
        def end(j,d):
            return w.pt(s+r*cos(pi*j/n),cap,d)
        m.quad(at(i+1,0),at(i,0),end(i,0),end(i+1,0),STUCCO)
        m.quad(at(i,-thick),at(i+1,-thick),end(i+1,-thick),end(i,-thick),OCHRE)
        m.quad(at(i,0),at(i+1,0),at(i+1,-thick),at(i,-thick),RUST)
    ring(w,s,spring,r,.195,.063,trim,n)
    if not m.detail:
        return
    for sign in (-1,1):
        w.box(s+sign*(r+.12),spring-.12,.38,.27,.2,RED,.025)
    w.box(s,cap-.37,.33,.23,.35,trim,.037)
    checkers(w,s,z,spring-z,r,.058,3 if r<1 else 6)


def frame(m, x, y, z, width, d, cap, portals):
    """Four walls of an open square stage. Keep the full arcade at street scale."""
    plaster = washed("f5ca68") if portals>1 else STUCCO
    for i,w in enumerate(m.walls(rectangle(x,y,width,d))):
        number = portals if i%2==0 else max(1,portals-1)
        gap = w.length/2
        if portals==1:
            spans = [(gap,3.62 if i%2==0 else 2.52)]
        elif number==3:
            spans = [(gap-2.09,1.31),(gap,1.86),(gap+2.09,1.31)]
        else:
            spans = [(gap-1.06,1.37),(gap+1.06,1.37)]
        edge = 0
        thick = .58 if portals>1 else .81
        for mid,span in spans:
            end = mid-span/2
            w.box((edge+end)/2,z,end-edge,thick,cap-z,plaster,-thick/2)
            opening(w,mid,z,span,cap,thick,RED)
            edge = mid+span/2
        w.box((edge+w.length)/2,z,w.length-edge,thick,cap-z,plaster,-thick/2)
        if m.detail:
            if i%2==0 and portals==1:
                for sign in (-1,1):
                    for off in (2.51,3.41):
                        u = gap+sign*off
                        w.box(u,z,.39,.42,cap-z,RED,.09)
                        w.box(u,z,.62,.68,.5,ASHLAR,.13)
                        w.box(u,cap-.32,.62,.68,.32,RUST,.13)
            if portals>1:
                for j in (0.16,w.length-.16):
                    w.panel(j,z,.25,cap-z,RUST,.034)
    m.box(x,y,cap,width+.35,d+.35,.32,RED,top=RUST)


def approach(m):
    # A high north porch and a lower lateral entry. Extend all bases below the sloped terrain.
    m.box(X,-20.05,-3.2,15.1,8.75,DECK+3.2,ASHLAR,top='c7b9a8')
    m.box(X+8.81,-4.54,-2.12,5.62,22.76,3.38,GRANITE,top='c5b59e')
    m.box(X+8.81,-16.1,-2.12,5.62,1.45,3.38,ASHLAR,top='b8ab99')
    # Narrow extra step under the downhill end. The first full tread crosses the grade.
    m.box(X-2.91,-28.95,-2.8,.84,.32,1.045,GRANITE,top='bcb098')
    m.box(X-2.68,-28.67,-2.8,1.31,.32,1.18,GRANITE,top='baaea0')
    m.box(X-1.35,-28.4,-2.8,3.96,.32,1.335,GRANITE,top='c2b7a8')
    risers = [-1.29,-1.09,-.89,-.7,-.51,-.31,-.115,.115,.31,.5,.69,.88,1.07,DECK]
    for i,z in enumerate(risers):
        y = -28.12+.285*i
        if m.detail or i%3==0 or i==13:
            depth = .303 if m.detail else .868
            m.box(X,y,-2.73,6.66,depth,2.73+z,GRANITE,top='c5b6a2')
    m.box(9.5,-20.45,-1.9,1.24,.348,1.043,GRANITE,top='b6a691')
    for i,z in enumerate((-.725,-.52,-.32,-.115,.115,.31,.5,.69,.88,1.07,DECK)):
        m.box(8.065,-20.12+i*.33,-1.9,4.085,.345,1.9+z,GRANITE,
              top='c9b798' if i%2==0 else 'c8ad70')
    if not m.detail:
        return
    for a in (-1,1):
        x = X+3.24*a
        for j in (0,4,9,13):
            m.box(x,-28.12+.285*j,risers[j],.069,.069,.98,IRON)
        m.beam((x,-28.23,-.38),(x,-24.41,2.24),.051,IRON)
        edge = X+7.32*a
        for end in (X+a*3.3,edge):
            m.box(end,-24.25,DECK,.15,.15,1.11,IRON)
        for z in (1.46,2.23):
            m.box(X+5.31*a,-24.25,z,4.18,.094,.091,IRON)
        for i in range(1,16):
            m.box(X+a*(3.3+i*.25),-24.25,1.48,.04,.04,.75,IRON)
        m.box(edge,-20.57,2.21,.09,7.4,.09,IRON)
        for j in range(23):
            m.box(edge,-24.15+j*.33,DECK,.045,.045,.95,IRON)


def belfry(m):
    frame(m,X,Y,DECK,8.62,6.65,7.72,1)
    m.box(X,Y,8.04,8.48,6.48,.89,OCHRE)
    m.box(X,Y,8.93,8.72,6.76,.25,RED)
    m.box(X,Y,9.18,7.83,5.99,5.06,STUCCO)
    for i,w in enumerate(m.walls(rectangle(X,Y,7.83,5.99))):
        mid = w.length/2
        width = 2.83 if i%2==0 else 2.28
        h = 3.82
        z = 9.27
        w.arch(mid,z,width,h,GLASS,.06,9 if m.detail else 5)
        if m.detail:
            ring(w,mid,z+h-width/2,width/2,.26,.087,DEEP,10)
            checkers(w,mid,z,h-width/2,width/2,.094,4)
            for sign in (-1,1):
                for off in (.32,1.04) if i%2==0 else (.32,):
                    w.box(mid+sign*(mid-off),9.2,.27,.31,4.76,RED,.08)
                w.box(mid+sign*width*.21,z,.073,.09,h-.21,IRON,.109)
                m.beam(w.pt(mid+sign*(width/2+.47),13.45,.09),
                       w.pt(mid,13.67,.09),.082,RED,4)
            w.panel(mid,z+1.58,width,.088,IRON,.12)
            w.box(mid,13.7,.42,.18,.38,RED,.08)
    m.box(X,Y,13.9,8.07,6.22,.26,RED)
    m.box(X,Y,14.16,8.31,6.48,.25,RUST)
    frame(m,X,Y,14.41,7.66,5.83,19.76,3)
    m.box(X,Y,20.08,7.8,5.98,.19,RUST)
    for x,y in rectangle(X,Y,7.07,5.42):
        m.box(x,y,20.27,.56,.56,.64,OCHRE)
        crest(m,x,y,20.91,1.18)
    # A small open bell gable, square clock and stepped crest over the triple arcade.
    m.box(X,Y-1.89,20.27,6.31,1.37,.37,OCHRE)
    gable = m.wall((X-3.04,Y-2.72),(X+3.04,Y-2.72))
    for side in (-1,1):
        m.box(X+side*1.25,Y-2.22,20.64,.65,1.,2.21,STUCCO)
        m.box(X+side*1.94,Y-2.22,20.64,.72,1.,.91,OCHRE)
        m.box(X+side*2.58,Y-2.22,20.64,.63,1.,.33,STUCCO)
    opening(gable,3.04,20.64,1.85,22.85,1.,RED)
    m.box(X,Y-2.22,22.85,3.54,1.27,.23,RED)
    m.box(X,Y-2.22,23.08,3.07,1.02,1.52,OCHRE)
    m.box(X,Y-2.22,24.60,3.4,1.24,.19,RED)
    m.box(X,Y-2.22,24.79,2.5,1.14,.39,OCHRE)
    for j in (-1,1):
        m.box(X+j*.97,Y-2.22,25.18,.32,1.04,.29,RUST)
    m.box(X,Y-2.22,25.18,1.53,1.06,.54,STUCCO)
    cross(m,X,Y-2.22,25.72,1.18,washed('8dc4d7'))
    if m.detail:
        gable.clock(3.04,23.87,.592,.12,face=WASH,ink=RED,hour=12,minute=12)
        m.box(X,Y-2.19,21.79,2.01,.23,.22,IRON)
        for j in (-1,0,1):
            px = X+2.09*j
            if j==0:
                m.box(X,Y-1.7,17.64,7.28,.32,.25,IRON)
            size = .76 if j else 1
            for py,foot,u in [(Y-1.7,16.66,size)]+([(Y-2.21,20.98,.77)] if j==0 else []):
                m.lathe(px,py,[(r*u,foot+t*u) for r,t in (
                    (.12,0),(.17,.1),(.13,.19),(.68,.25),(.48,.44),(.39,.83),(.26,1.02),(.09,1.25))],BELL,10)
        for u in (-3.11,3.11):
            m.light(X+u,Y-3.47,6.93,3.61,'ffb348',bulb=False)
            m.light(X+u,Y-3.25,14.6,4.24,'ffb655',bulb=False)
    else:
        m.box(X,Y-1.7,17.64,7.28,.32,.25,IRON)
        m.column(X,Y-1.7,16.87,.72,.86,BELL,6,.31)
        m.column(X,Y-2.24,21.09,.47,.87,BELL,6,.19)
    m.light(X,Y,16.78,7.39,'ffc452',bulb=False)
    m.light(X,Y-2.7,21.09,3.27,'ffca5a',bulb=False)
    m.light(X,Y-1.3,2,4.49,'ffb057',bulb=False)
    if m.detail:
        for q in (-1,1):
            m.light(X+q*4.25,Y-.27,15.18,4.38,'ffc252',bulb=False)
            m.light(X+q*4.55,Y-1.2,3.24,3.86,'ff793a',bulb=False)


def roof(m):
    # Shallow barrel over the narrow arm. Cast three transverse bands at the buttresses.
    count = 12 if m.detail else 6
    for i in range(count):
        def pt(j, y, rise=0):
            t = pi*j/count
            return X+5.66*cos(t),y,12.43+1.64*sin(t)+rise
        m.quad(pt(i,-16.8),pt(i,25.61),pt(i+1,25.61),pt(i+1,-16.8),VAULT)
        m.tri((X,25.61,12.39),pt(i+1,25.61),pt(i,25.61),YELLOW)
        if m.detail:
            for y in (-9.26,-1.24,6.67,19.18):
                m.quad(pt(i,y,.095),pt(i,y+.3,.095),pt(i+1,y+.3,.095),pt(i+1,y,.095),LIME)
    m.column(X,CROSSING,11.43,5.74,2.19,PARCHMENT,12)
    m.column(X,CROSSING,13.62,5.88,.31,LIME,12)
    m.column(X,CROSSING,13.93,5.69,.23,LEAD,12)
    n = 24 if m.detail else 12
    profile = [(5.61,14.16),(5.41,15.05),(4.72,16.04),
                (3.63,16.83),(2.35,17.36),(1.02,17.68)]
    m.lathe(X,CROSSING,profile,VAULT,n)
    if m.detail:
        for j in range(12):
            a = j*pi/6
            m.rail([(X+r*cos(a),CROSSING+r*sin(a),z) for r,z in profile],.084,LEAD,4)
    m.column(X,CROSSING,17.68,1.12,.21,LIME,8)
    m.column(X,CROSSING,17.89,.85,1.18,GLASS,8)
    if m.detail:
        for i in range(8):
            m.column(X+.83*cos(i*pi/4),CROSSING+.83*sin(i*pi/4),17.89,.104,1.18,LIME,5)
    m.column(X,CROSSING,19.07,1.02,.16,LIME,8)
    m.column(X,CROSSING,19.23,.91,.77,VAULT,8,.18)
    cross(m,X,CROSSING,20,.87,IRON)


def fanlight(w, s, y, r, z, tint):
    m = w.model
    w.arch(s,z,2*r,r+y,tint,.108,10 if m.detail else 5)
    if m.detail:
        ring(w,s,z+y,r,.21,.143,LIME,11)
        for i in range(-2,3):
            o = i*.305*r
            h = y+(r*r-o*o)**.5
            w.box(s+o,z,.086,.14,h,PARCHMENT,.18)
        w.box(s,z-.11,2*r+.26,.28,.18,LIME,.112)


def aisle(m):
    m.box(X,4.18,-3.2,12.2,42.86,15.62,YELLOW,top=VAULT)
    m.box(X,CROSSING,-2.22,26.36,12.3,13.87,'e5b657',top='c8bda3')
    face = m.wall((X-6.1,-17.25),(X+6.1,-17.25))
    face.arch(6.1,DECK,3.93,5.13,DEEP,.037,9)
    face.arch(6.1,DECK,3.56,4.93,DOOR,.085,9)
    if m.detail:
        for u in (5.29,6.9):
            face.panel(u,1.76,1.21,3.15,'86523a',.12)
            face.panel(u,2,1.02,2.67,DOOR,.17)
    for sign in (-1,1):
        corner = X+sign*5.47
        m.box(corner,-17.01,-2.78,1.35,1.39,15.87,OCHRE)
        m.box(corner,-16.99,13.09,.63,.68,2.82,STUCCO)
        crest(m,corner,-16.99,15.91,1.06)
        if m.detail:
            for i in range(7):
                m.box(corner,-17.74,1.75+1.6*i,.69,.12,.79,RED)
        x = X+sign*6.1
        w = m.wall((x,-17.25),(x,6.82)) if sign>0 else m.wall((x,6.82),(x,-17.25))
        for i in range(3):
            u = 4.0117+i*8.023
            w.arch(u,DECK,6.62,8.33,OCHRE,.036,11 if m.detail else 5)
            w.arch(u,DECK,6.06,8.01,PARCHMENT,.092,11 if m.detail else 5)
            fanlight(w,u,.42,1.77,9.91,GLASS if i!=1 else warm('aa9264'))
            if m.detail:
                ring(w,u,6.24,3.32,.12,.092,LIME,12)
        for i in range(4):
            u = .6+i*7.65
            w.box(u,-2.78,1.16,1.25,12.74,OCHRE,.45)
            w.box(u,9.96,1.16,.91,2.78,OCHRE,.293)
            if m.detail:
                w.box(u,9.89,1.22,1.31,.23,YELLOW,.45)
        w.box(12.035,12.35,24.2,.53,.43,OCHRE)
        # Lateral entrances are set back from the face of the bell tower.
        w = m.wall((X-13.18,6.82),(X+13.18,6.82))
        u = 13.18+sign*9.63
        w.box(u,DECK,2.56,.28,3.76,PARCHMENT,.041)
        w.panel(u,DECK,1.88,3.38,DOOR,.208)
        if m.detail:
            for j in (-1,1):
                w.panel(u+j*.44,1.53,.72,2.85,'885433',.244)
            w.box(u,4.96,2.81,.55,.22,LIME,.11)
            w.box(u,5.18,2.09,.41,.27,OCHRE,.072)
        m.box(X+sign*12.7,CROSSING,-2.22,.99,12.9,14.21,YELLOW)
        if sign<0:
            m.box(-9.12,4.68,-2.11,1.68,.31,1.995,GRANITE,top='b6a691')
            for j in range(7):
                m.box(X-9.63,4.963+.287*j,-2.11,5.69,.31,2.24+j*.188,
                      GRANITE,top='b8ad9f')
        end = X+sign*13.18
        w = m.wall((end,CROSSING-sign*6.15),(end,CROSSING+sign*6.15))
        fanlight(w,6.15,.31,2.38,8.29,GLASS)
        for u in (.59,11.71):
            w.box(u,-2.31,1.31,.61,14.14,OCHRE)
        w.box(6.15,11.6,12.85,.63,.32,YELLOW)
        for y in (19.3,25.16):
            m.box(X+5.99*sign,y,-2.19,1.35,1.18,14.91,OCHRE)
    back = m.wall((X+6.1,25.61),(X-6.1,25.61))
    fanlight(back,6.1,.47,1.82,9.17,GLASS)
    back.box(6.1,12.27,12.31,.58,.42,OCHRE)
    roof(m)


def build(m):
    approach(m)
    aisle(m)
    belfry(m)
