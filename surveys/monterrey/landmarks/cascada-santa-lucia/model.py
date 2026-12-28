"""Cascada de la Plaza de los 400 Años · Monterrey, Nuevo León. Local city study."""
from math import sin, cos, tau
from art import cascade, circle, metal, pavers, spray, water

PLACE = {'name': 'Cascada de la Plaza de los 400 Años',
 'at': [-100.307297465, 25.671615912],
 'angle': 0,
 'group': 'attraction',
 'view': [0, 0, 8.4, 19.08, 56, 35],
 'detail': 135}


def fountain(m):
    # Interpret a partial pulse, scaled to the circular well. Keep a strong
    # central column and the perimeter crown in both meshes.
    core = spray("c6f3fb")
    foam = spray("a7e2ed")
    n = 14 if m.detail else 8
    previous = None
    for z, r, wind in [(.3,.42,0), (5,.52,.03), (11,.68,.11), (15,1,.19),
                       (17,1.36,.35), (18.3,.99,.55), (18.96,.22,.69)]:
        strip = []
        for i in range(n):
            a = i*tau/n
            rho = r*(1+.13*cos(5*a+z))
            strip.append((wind+rho*cos(a),rho*sin(a),z+.17*r*sin(4*a+z)))
        if previous:
            for i in range(n):
                m.quad(previous[i-1],previous[i],strip[i],strip[i-1],core)
        previous = strip
    # Crown arcs rise through the upper opening and fall back inside it.
    count = 24 if m.detail else 12
    steps = 9 if m.detail else 5
    for j in range(count):
        a = j*tau/count
        def jet(t):
            r = 9.63-4.4*t
            return (r*cos(a), r*sin(a), .32+(37+1.8*sin(6*a))*t*(1-t))
        for k in range(steps):
            m.beam(jet(k/steps),jet((k+1)/steps),.09 if m.detail else .14,foam,4)
        if m.detail:
            x,y,_ = jet(1)
            m.column(x,y,.31,.38,.13,foam,6,upper=.11)
            reach = 1.25+.3*cos(5*a)
            m.beam((.29+.72*cos(a),.72*sin(a),16),
                   (.54+reach*cos(a),reach*sin(a),17.9+1.13*sin(3*a)),
                   .19,core,4,.058)
            m.beam((.54+reach*cos(a),reach*sin(a),17.2+.9*sin(3*a)),
                   (.9+1.4*reach*cos(a),1.4*reach*sin(a),13.9+2*sin(5*a)),
                   .07,foam,4,.027)
    m.light(0,0,3.25,9,"8cd9ff")


def build(m):
    fountain(m)
    # Upper deck bridges the low level. The hole through the deck is real.
    n = 72 if m.detail else 36
    rim = circle(0,0,11.68,n)
    wall = circle(0,0,11.7,n)
    deck = [(-25,-23.8),(37,-23.8),(37,24.5),(-25,24.5)]
    m.cap(deck,6.46,pavers("e0cbaa"),[rim[::-1]])
    m.sides(deck,5.68,deck,6.46,"bd9e76")
    m.sides(wall[::-1],.12,wall[::-1],6.46,"8e7258")
    m.sides(circle(0,0,10.62,n)[::-1],.29,circle(0,0,11.53,n)[::-1],6.41,cascade("8ed8d5"))
    m.cap(circle(0,0,11.59,n),.3,water("50b6b3"))
    m.cap(circle(0,0,12.4,n),6.51,"f4e4c5",[rim[::-1]])
    for j in range(n):
        a,b=tau*j/n,tau*(j+1)/n
        def at(t,r,h):
            return r*cos(t),r*sin(t),h
        m.beam(at(a,12.2,7.5),at(b,12.2,7.5),.071,metal("76563e"),4)
        if j%2==0:
            m.beam(at(a,12.2,6.5),at(a,12.2,7.52),.072,"564c44",4)
        if m.detail:
            m.beam(at(a,12.2,6.94),at(b,12.2,6.94),.038,"775a41",4)
            m.beam(at(a,10.59,.31),at(b,10.59,.31),.2,"bcece4",4)
            if j%3==1:
                m.beam(at(a,11.46,6.33),at(a,10.53,.4),.055,"d0eee6",4)
        if j%(n//6)==0:
            m.light(*at(a,10,2),5.3,"86e5ff")
    # Keep both back corners open for the lower promenade.
    for s in (-1,1):
        m.box(s*17,0,.1,1.6,44,5.58,"ad8a67")
    # Long apron seams stop at the coping. Keep a six metre gap for
    # the stairs down to the boat landing in the south-east corner.
    for end, left, right in [(-23.45,-24.8,17.97), (24.1,-24.8,36.9)]:
        bays = round((right-left)/2.65)
        for h in (6.95,7.55):
            m.beam((left,end,h),(right,end,h),.08,metal("775943"),4)
        for i in range(bays+1):
            u=left+(right-left)*i/bays
            m.box(u,end,6.46,.14,.16,1.13,"835f45")
            if i%5==0:
                m.light(u,end,7.55,5,"ffdfad",True)
    for u in (-23,33.5):
        m.box(u,0,.05,3.3,47.8,5.63,"b69f7d")
    # The original deck ended short of the museum-side apron.
    m.box(41.86,0.35,0,9.72,48.3,6.46,"bda282",top=pavers("e0cbaa"),bottom=False)
    m.box(39.36,-31.78,0,9.28,15.96,6.46,"ba9971",top=pavers("e0cbaa"),bottom=False)
    m.box(39.36,-39.65,6.46,9.3,.31,.52,"ac8f6b",top="e0cbaa")
    # Recessed light pockets and scored upper paving.
    for i in range(-2,4):
        u=i*6.65
        for v in (-23.92,24.62):
            m.box(u,v,5.89,1.66,.29,.21,"b7a278")
            m.light(u,v,5.75,4.4,"ffd499")
    if m.detail:
        for i in range(-4,8):
            x=i*5.75
            gap=max(0,12.66**2-x*x)**.5
            for low,high in [(-23.34,-gap-.08),(gap+.08,23.82)]:
                m.box(x,(low+high)/2,6.468,.084,high-low,.019,"c3a680",bottom=False)
        for sign in (-1,1):
            m.box(10.72,sign*18.45,6.468,71.3,.36,.027,"c3a680",bottom=False)
            for j in range(7):
                m.box(-15+j*7,sign*21.75,6.46,3.4,.54,.39,"ad8c64",top="e8d8bd")
