"""Iglesia del Perpetuo Socorro · Monterrey, Nuevo León."""
from math import cos, pi, sin

from art import glass, metal, rectangle, warm, washed


PLACE = dict(
    name='Iglesia del Perpetuo Socorro',
    at=[-100.31644932, 25.67763294],
    angle=82.91,
    group='building',
    view=[-3.95, -2.67, 14.24, 19.4, 62.0, -114.0],
    detail=124,
    replace=[[[-14.91, -24.25], [10.84, -24.25], [10.84, 4.1], [11.5, 4.1], [11.5, 16.84],
      [5.34, 16.84], [5.34, 20.02], [1.93, 23.14], [-5.04, 23.14], [-9.05, 20.02],
      [-9.05, 16.84], [-14.91, 16.84]]],
    lot={'ground': [[-15.73, -25.57], [11.74, -25.57], [11.74, 3.2], [12.24, 3.2],
                [12.24, 17.69], [6.06, 17.69], [6.06, 20.2], [2.29, 24.16], [-5.79, 24.16],
                [-9.94, 20.2], [-9.94, 17.69], [-15.73, 17.69]],
     'surface': 'plaza'},
)


PLASTER = "eadcd2"
CUT = "f6e9d9"
COVE = "cbb8a6"
SHADOW = "a38975"
PAVING = "b6a28f"
DOOR = "573e31"
DARK = "463e3b"
SAGE = metal("80958a")
COPPER = metal("69877c")
HONEY = "d3ab65"
BRONZE = metal("71563a")
GLASS = glass("384347")
LIT = warm("a88c62")
LAMPS = washed("efd7b5")
ROOF = "b8b3aa"
X, Y = -1.85, 10.23
ENTRY = -23.82


def window(w, s, z, width, h, pane, tracery=True):
    m = w.model
    w.arch(s, z-.18, width+.35, h+.36, COVE, .035, 8 if m.detail else 4)
    w.arch(s, z, width, h, pane, .075, 8 if m.detail else 4)
    if m.detail:
        w.box(s, z-.18, width+.53, .34, .17, CUT, .09)
        w.box(s, z+h-.04, .36, .33, .28, CUT, .08)
        if tracery:
            w.panel(s, z, .079, h-.03, BRONZE, .11)
            for j in range(4):
                w.panel(s, z+.21*h*(j+1), (1.0 if j<3 else .93)*width, .071, BRONZE, .12)


def pair(w, s, z, span, h, glow=False):
    w.arch(s, z-.21, span+.47, h+.52, COVE, .045, 9 if w.model.detail else 4)
    w.arch(s, z-.09, span+.25, h+.31, CUT, .087, 9 if w.model.detail else 4)
    for t in (-1, 1):
        u = s+t*span*.248
        w.arch(u, z, span*.416, h-.47, LIT if glow else GLASS, .123, 7 if w.model.detail else 4)
        if w.model.detail:
            for j in range(3):
                w.panel(u, z+(j+1)*(h-.62)/4, span*.414, .069, BRONZE, .151)
            w.panel(u, z, .074, h-.49, BRONZE, .153)
    if w.model.detail:
        w.arch(s, z+h-.73, span*.2, .69, GLASS, .144, 6)
        w.box(s, z-.14, span+.59, .44, .14, CUT, .19)


def balusters(w, z, height, out=.07):
    m = w.model
    width = w.length
    w.box(width/2, z+height-.15, width, .245, .15, CUT, out)
    if not m.detail:
        w.panel(width/2, z, width, height-.14, COVE, out)
        return
    w.box(width/2, z, width, .218, .12, COVE, out)
    n = max(2, round(width/.528))
    for i in range(n):
        w.box(width*(i+.5)/n, z+.08, .142, .161, height-.19, CUT, out)


def orb(m, x, y, z, size):
    m.box(x,y,z,.5*size,.5*size,.3*size,COVE)
    m.lathe(x, y, [(.1*size,z+.29*size),(.256*size,z+.52*size),
                   (.16*size,z+.73*size),(.02*size,z+.91*size)], CUT, 6)


def bent(w, mid, start, span, cap, sill):
    m = w.model
    r = span/2
    spring = cap-r-.67
    if not m.detail:
        w.arch(mid, start, span, cap-start-.52, DARK, .045, 5)
        return
    for j in range(7):
        a, b = j*pi/7, (j+1)*pi/7
        def at(t, d, k=0):
            return w.pt(mid+(r+k)*cos(t), spring+(r+k)*sin(t), d)
        def top(t,d):
            return w.pt(mid+r*cos(t), cap, d)
        m.quad(at(b,0), at(a,0), top(a,0), top(b,0), PLASTER)
        m.quad(at(a,-.52), at(b,-.52), top(b,-.52), top(a,-.52), COVE)
        m.quad(at(a,0), at(b,0), at(b,-.52), at(a,-.52), SHADOW)
        m.quad(at(a,.066), at(a,.066,.127), at(b,.066,.127), at(b,.066), CUT)
    for sign in (-1, 1):
        w.box(mid+sign*(r+.074), start, .155, .24, spring-start, CUT, .035)
        w.box(mid+sign*(r+.072), spring-.22, .32, .32, .21, COVE, .069)
    balusters(m.wall(w.xy(mid-r,-.16), w.xy(mid+r,-.16)), start, sill, 0)


def gallery(m, x, y, base, top, size, twin):
    half = size/2
    span = size*(.583 if twin else .463)
    side = half-span/2
    floor = base+.52
    cap = top-.53
    m.box(x, y, base, size+.17, size+.17, .52, COVE, top=CUT)
    if m.detail:
        for u,v in rectangle(x, y, size-side, size-side):
            m.box(u,v,floor,side,side,cap-floor,PLASTER,top=False,bottom=False)
    else:
        m.box(x,y,floor,size,size,cap-floor,PLASTER,top=False,bottom=False)
    for w in m.walls(rectangle(x,y,size,size)):
        if twin:
            if m.detail:
                w.box(half, floor, .27, .56, cap-floor, PLASTER, -.27)
            for sign in (-1,1):
                bent(w, half+sign*(span+.27)/4, floor, (span-.27)/2, cap, .82)
        else:
            bent(w, half, floor, span, cap, .69)
        if m.detail:
            for u in (.32, size-.32):
                w.box(u, floor, .56, .19, cap-floor, CUT, .044)
                w.box(u, floor+.07, .78, .24, .37, COVE, .113)
                w.box(u, cap-.5, .74, .29, .36, COVE, .107)
            w.box(half, cap-.23, size+.08, .31, .2, COVE, .067)
    m.box(x, y, cap, size+.63, size+.63, .31, COVE)
    m.box(x, y, top-.22, size+.8, size+.8, .22, CUT, top=SHADOW)
    if m.detail:
        m.box(x, y, cap-1.37, .21, size*.76, .24, BRONZE)
        m.lathe(x,y,[(.72,cap-3.06),(.68,cap-2.92),(.41,cap-2.49),
                     (.35,cap-1.62),(.1,cap-1.35)],BRONZE,8)
        m.column(x,y,cap-3.26,.077,.45,BRONZE,6)


def tower(m, x, sign):
    width = 6.18
    y = ENTRY+width/2
    m.box(x, y, 0, width, width, 15.74, PLASTER, bottom=False)
    for z, ext, h, color in [(0,.04,.99,SHADOW), (6.69,.16,.27,COVE),
                             (15.14,.45,.41,COVE), (15.5,.72,.27,CUT)]:
        m.box(x,y,z,width+ext,width+ext,h,color,bottom=z>0)
    w = m.wall((x-width/2, ENTRY), (x+width/2, ENTRY))
    w.arch(width/2, .1, 2.88, 5.26, COVE, .1, 8)
    w.arch(width/2, .14, 2.54, 5.06, DARK, .15, 8)
    w.panel(width/2, .15, 2.29, 3.74, DOOR, .19)
    window(w, width/2, 8.4, 1.94, 4.85, COVE, False)
    w.box(width/2, 8.07, 2.76, .79, .42, CUT, .29)
    for offset in (-1, 1):
        u = width/2+offset*(width/2-.45)
        w.box(u, .03, .79, .43, 15.11, CUT, .126)
        if m.detail:
            w.box(u, 6.53, 1.04, .68, .52, COVE, .19)
            w.box(u, 13.67, 1.14, .64, .55, COVE, .16)
    u = x+sign*width/2
    t = m.wall((u, y-sign*width/2), (u, y+sign*width/2))
    pair(t, width/2, 1.86, 2.89, 5.21)
    if m.detail:
        for i in range(8):
            a, b = i*pi/4, (i+1)*pi/4
            def f(angle, r):
                return t.pt(width/2+r*cos(angle), 10.42+r*sin(angle), .141)
            m.tri(f(0,.01), f(a,1.07), f(b,1.07), GLASS)
            m.beam(f(0,.01), f(a,1.07), .065, CUT, 4)
            m.beam(f(a,1.07), f(b,1.07), .113, CUT, 4)
        m.light(x, ENTRY-.37, 4.18, 3.82, "f4d7a9")
    gallery(m,x,y,15.76,22.84,6,True)
    gallery(m,x,y,22.84,29.06,4.94,False)
    gallery(m,x,y,29.06,34.29,4.04,False)
    m.column(x,y,34.29,2.16,.36,COVE,8,phase=pi/8)
    m.dome(x,y,34.63,2.03,2.49,SAGE,12 if m.detail else 8,5)
    m.column(x,y,37.11,.49,.84,CUT,8)
    m.column(x,y,37.9,.67,.36,COVE,8,upper=.31)
    m.box(x,y,38.21,.15,.15,1.48,BRONZE)
    m.box(x,y,39.13,.94,.15,.15,BRONZE)
    m.light(x, y-.84, 25.83, 3.45, "ffd59b")


def front(m):
    span = 13.06
    face = m.wall((X-span/2, ENTRY+.15), (X+span/2, ENTRY+.15))
    mid = span/2
    m.box(X, ENTRY+2.89, 0, span, 5.48, 17.04, PLASTER, bottom=False)
    for shift, color, r, h in [(.11,SHADOW,6.48,7.26), (.16,CUT,6.27,7.14),
                               (.211,COVE,5.89,6.98),(.24,GLASS,5.36,6.75)]:
        face.arch(mid, .41, r, h, color, shift, 9 if m.detail else 5)
    face.panel(mid, .42, 5.1, 4.05, DOOR, .287)
    face.box(mid, 4.42, 5.21, .19, .157, COVE, .263)
    window(face, mid, 10.59, 3.73, 4.92, GLASS)
    face.box(mid, 8.63, 2.33, .89, .51, COVE, .36)
    face.box(mid, 9.1, 2.62, 1.01, .149, CUT, .41)
    if m.detail:
        for j in range(7):
            a=pi*(j+1)/8
            m.beam(face.pt(mid,4.47,.29), face.pt(mid+2.68*cos(a),4.47+2.68*sin(a),.29),
                   .053, BRONZE,4)
        for dx in (-1.84,-.61,.61,1.84):
            face.panel(mid+dx, .71, 1.07, 3.47, BRONZE, .315)
            face.panel(mid+dx, .82, .88, 3.29, DOOR, .348)
    for sign in (-1,1):
        for d in (3.68, 5.87):
            s = mid+d*sign
            face.box(s, 0, .76, .72, 16.47, CUT, .19)
            for z in [0, 6.09, 6.54, 15.74]:
                face.box(s, z, 1.27, .94, .32, COVE, .27)
            if m.detail:
                x, y = face.xy(s, .51)
                m.column(x, y, .29, .389, 5.78, CUT, 9)
                m.column(x, y, 6.98, .314, 8.93, CUT, 9)
        m.light(*face.pt(mid+sign*3.39, 4.34, .76), 5.73, "ffd9a7", bulb=True)
    # Curved shoulders rise to the empty central plinth. No sculptural copies.
    n = 16 if m.detail else 6
    for j in range(n):
        def p(i, y):
            v = 2*i/n-1
            return X+6.62*v, y, 16.73+3.44*(1-abs(v))**2
        a, b = p(j,ENTRY), p(j+1,ENTRY)
        m.quad((a[0],a[1],16.38), (b[0],b[1],16.38), b, a, PLASTER)
        m.quad(a,b,p(j+1,ENTRY+.64),p(j,ENTRY+.64),COVE)
        if m.detail:
            m.beam(a,b,.177,CUT,5)
    m.box(X,ENTRY+.06,19.48,2.15,1.23,.61,COVE)
    m.box(X,ENTRY+.06,20.08,1.42,1.03,.99,CUT)
    m.box(X,ENTRY+.06,21.04,1.75,1.19,.31,COVE)
    if m.detail:
        for i in range(16):
            def p(t, r):
                a = pi*t/8
                return face.pt(mid+r*cos(a),17.13+r*sin(a),.34)
            m.tri(face.pt(mid,17.13,.34),p(i,.94),p(i+1,.94),CUT)
            m.quad(p(i,.94),p(i,1.08),p(i+1,1.08),p(i+1,.94),COVE)
    steps = 4 if m.detail else 2
    for j in range(steps):
        m.box(X, ENTRY-1.51+(j+.5)*1.61/steps, 0, 6.49, 1.61/steps,
              .49*(j+1)/steps, COVE, top=CUT, bottom=False)


def dome(m):
    ring = [(X+8.83*cos((j+.5)*pi/4),Y+8.83*sin((j+.5)*pi/4)) for j in range(8)]
    m.prism(ring,21.92,28.92,PLASTER)
    for i,w in enumerate(m.walls(ring)):
        pair(w,w.length/2,23.41,3.76,4.49,i in [0,3,6])
        if m.detail:
            w.box(w.length-.14,22.51,.37,.36,6.08,CUT,.037)
            w.box(w.length/2,22.54,w.length+.21,.42,.37,COVE,.082)
    m.column(X,Y,28.4,9.13,.55,COVE,8,phase=pi/8)
    m.column(X,Y,28.95,9.24,.21,CUT,8,phase=pi/8)
    segments = 6 if m.detail else 4
    for j in range(8):
        def point(turn, p, rad=0):
            a = (turn+.5)*pi/4
            phi = 1.435*p
            radius = 8.81*cos(phi)+rad
            return X+radius*cos(a),Y+radius*sin(a),29.16+7.21*sin(phi)
        def inset(u, v):
            a, b = point(j,v,.081), point(j+1,v,.081)
            return tuple(a[k]*(1-u)+b[k]*u for k in range(3))
        for i in range(segments):
            a, b = i/segments, (i+1)/segments
            m.quad(point(j,a),point(j+1,a),point(j+1,b),point(j,b),SAGE)
            if m.detail:
                m.beam(point(j,a,.04),point(j,b,.04),.108,COVE,5)
        if m.detail:
            for lo,hi,span in [(.047,.386,.192),(.459,.586,.107)]:
                c = (lo+hi)/2
                m.quad(inset(.5,lo),inset(.5+span,c),inset(.5,hi),inset(.5-span,c),HONEY)
                for dx in (-span,span):
                    m.beam(inset(.5,lo),inset(.5+dx,c),.055,BRONZE,4)
                    m.beam(inset(.5,hi),inset(.5+dx,c),.055,BRONZE,4)
    m.column(X,Y,36.18,1.89,.38,COVE,8)
    m.column(X,Y,36.56,1.58,1.29,CUT,8)
    m.dome(X,Y,37.83,1.71,1.38,COPPER,12,4)
    m.column(X,Y,39.2,.62,1.12,COVE,8,upper=.45)


def body(m):
    start, stop = ENTRY+5.48, 4.04
    length = stop-start
    center = (start+stop)/2
    m.box(X, center, 0, 24.47, length, 14.32, PLASTER, top=ROOF, bottom=False)
    m.box(X, center, 14.32, 14.04, length, 7.51, PLASTER, top=ROOF)
    m.box(X, Y, 0, 26.7, 14.14, 22.31, PLASTER, top=ROOF, bottom=False)
    rear = [(X-7.29,16.7),(X+7.29,16.7),(X+7.29,19.71),(X+3.45,23.28),
            (X-3.45,23.28),(X-7.29,19.71)]
    m.prism(rear,0,19.42,PLASTER,cap=ROOF)
    for i,w in enumerate(m.walls(rear)):
        if i>0 and w.length>4:
            pair(w,w.length/2,10.5,2.51,5.31)
            w.box(w.length/2,18.91,w.length+.11,.46,.42,COVE,.075)
    for side in (-1,1):
        x = X+13.35*side
        cross = m.wall((x,Y-side*7.07),(x,Y+side*7.07))
        window(cross, 7.07, 3.94, 6.21, 13.9, GLASS)
        cross.box(7.07, 21.84, 14.14, .43, .45, COVE)
        balusters(cross,22.28,.77)
        for u in (.42, 13.72):
            cross.box(u, 0, .71, .57, 21.9, CUT)
            if m.detail:
                orb(m,*cross.xy(u),22.31,1.21)
        for dx, z, h, crown in [(12.235, 2.33, 5.69,14.32),
                                 (7.02,15.47,4.64,21.83)]:
            v = X+dx*side
            w = m.wall((v,start), (v,stop)) if side>0 else m.wall((v,stop), (v,start))
            for i in range(4):
                u = (i+.5)*length/4
                pair(w,u,z,2.82,h,i in (0,3) and z>10)
                if m.detail and i>0:
                    w.box(i*length/4, z-1.34, .34,.21,h+1.44, CUT)
            w.box(w.length/2,crown-.33,w.length,.71,.32,COVE,.04)
            balusters(w,crown,.74)
        if m.detail:
            for i in range(5):
                y = start+i*length/4
                m.box(X+side*7.08,y,21.83,.65,.64,.89,CUT)
                m.box(X+side*12.18,y,14.32,.54,.51,.89,CUT)
    if m.detail:
        for j in range(3):
            y = -13.63+6.29*j
            m.box(X,y,21.8,13.92,.26,.18,COVE)


def build(m):
    body(m)
    front(m)
    for sign in (-1, 1):
        tower(m, X+9.51*sign, sign)
    dome(m)
