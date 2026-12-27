"""Pabellón Sopladores · Monterrey, Nuevo León."""
from math import cos, pi, sin, sqrt, tau
from art import ashlar, brick, glass, metal, standing_seam, warm


PLACE = dict(
    name='Pabellón Sopladores',
    at=[-100.28004449, 25.67662157],
    angle=-84.9,
    group='building',
    view=[1.43, 0.16, 8.48, 19.96, 64, -61],
    detail=84,
    replace=[[[-20.25, -8.57], [20.25, -8.57], [20.25, 8.57], [-20.25, 8.57]]],
    lot={'ground': [[-21.15, -9.47], [21.15, -9.47], [21.15, 9.47], [-21.15, 9.47]],
     'surface': 'plaza'},
)


# X follows the gable south. The stove row is west of the hall.
RIDGE = 23.63
END = 19.98
SIDE = 8.29
EAVE = 18.94
BRICK = brick("ae5640")
PIER = brick("b76145")
ARCH = brick("c56b47")
STONE = ashlar("77706b")
SILL = "bc8460"
SHADOW = "452e28"
SLATE = metal("403f3e")
IRON = metal("393632")
STRAP = metal("4e392c")
DUCT = metal("65513e")
FLANGE = metal("957b5f")
TILE = standing_seam("ca6649")
COPPER = metal("9d4b34")
GLASS = glass("364549")
WARM = warm("65665e")


def sheet(m, a, b, c, d):
    # Folded edge and darker steelwork visible from the footpath.
    top = [a, b, c, d]
    under = [(x, y, z-.125) for x, y, z in top]
    m.quad(*top, TILE)
    m.quad(*reversed(under), SHADOW)
    for i in range(4):
        j = (i+1)%4
        m.quad(under[i], under[j], top[j], top[i], COPPER)


def segment(w, s, z, width, h, rise, tint, out, n):
    # Rise of the segmental brick lintel above each opening.
    r = width*.5
    w.panel(s, z, width, h-rise, tint, out)
    if n:
        center = w.pt(s, z+h-rise, out)
        def point(i):
            a = pi*i/n
            return w.pt(s+r*cos(a), z+h-rise+rise*sin(a), out)
        for i in range(n):
            w.model.tri(center, point(i), point(i+1), tint)


def sash(w, s, z, width, h, color=GLASS):
    m = w.model
    out = 0
    if not m.detail:
        w.panel(s, z, width, h, color, out+.1)
        w.panel(s, z, .18, h, IRON, out+.15)
        return
    rise = .19
    segment(w, s, z-.04, width+.3, h+.31, rise, ARCH, out+.045, 6)
    segment(w, s, z, width+.1, h+.05, rise, SHADOW, out+.09, 6)
    segment(w, s, z+.065, width-.06, h-.12, rise, color, out+.14, 6)
    w.box(s, z-.115, width+.38, .29, .12, SILL, out+.12)
    w.panel(s, z+h*.53, width, .107, IRON, out+.19)
    w.panel(s, z+.025, .147, h-.05, IRON, out+.19)
    count = 6
    for i in range(1, count):
        if i==3:
            continue
        u = s+width*(i/count-.5)
        m.wire(w.pt(u, z+.05, out+.186), w.pt(u, z+h-rise, out+.186), .028, "433c34")
    for i in (1, 2, 4, 5):
        a = z+h*i/6
        m.wire(w.pt(s-width*.48, a, out+.18), w.pt(s+width*.48, a, out+.18),
               .026, "524940")


def portal(w, x, width, h):
    m = w.model
    n = 12 if m.detail else 4
    rise = .46 if width<3 else 1.06
    segment(w, x, 0, width+.5, h+.28, rise, ARCH, .04, n)
    segment(w, x, .03, width+.14, h+.04, rise, SHADOW, .085, n)
    segment(w, x, .04, width, h-.08, rise, IRON, .126, n)
    for d in (-1, 1):
        c = x+d*width*.237
        w.panel(c, .16, width*.436, h-rise-.26, SLATE, .162)
        if m.detail:
            w.box(x+d*.118, 1.33, .071, .09, .42, FLANGE, .21)
            for j in (-1, 1):
                u = c+j*.172*width
                w.panel(u, .29, .052, h-rise-.49, IRON, .196)
            for z in (.3, .89, 2.42, h-rise-.27):
                w.panel(c, z, .381*width, .057, IRON, .208)
    w.box(x, .012, width+.22, .49, .1, STONE, .216)


def gable(m, sign):
    x = sign*END
    w = m.wall((x, 0), (x, sign))
    m.tri(w.pt(-SIDE, 19.3), w.pt(SIDE, 19.3), w.pt(0, RIDGE-.104), BRICK)
    # Three brick frames, two upper corner lights and a taller middle door.
    for i in (-1, 0, 1):
        y = i*5.51
        sash(w, y, 9.18, 2.66, 2.82, WARM if i==-sign else GLASS)
        if i:
            sash(w, y, 1.51, 2.56, 2.76)
        else:
            portal(w, y, 3.64, 5.29)
        w.box(y, 17.31, 5.55, .29, .41, PIER, .069)
    for i in (-3, -1, 1, 3):
        y = i*2.755
        h = 19.174 if abs(i)==3 else 21.79
        w.box(y, .11, .52, .35, h, PIER, .093)
        if m.detail:
            w.box(y, .062, .58, .43, .41, STONE, .122)
            w.box(y, 17.24, .56, .48, .17, ARCH, .127)
    if sign>0:
        for y in (-5.7, 5.7):
            m.light(*w.pt(y, 1.34, .71), 9.2, "ffc65d")
    m.light(*w.pt(0, 2.2, .88), 7.14, "ffb039")
    for d in (-1,1):
        m.beam(w.pt(0, RIDGE-.88, .068), w.pt(8.4*d, 18.5, .068), .17, PIER, 4)
        if m.detail:
            m.beam(w.pt(0, RIDGE-1.13, .068), w.pt(8.4*d, 18.25, .068), .089, ARCH, 4)


def nave(m):
    m.box(0, 0, 0, 2*END+.19, 2*SIDE+.16, .34, STONE, bottom=False)
    m.box(0, 0, .32, 2*END, 2*SIDE, 18.98, BRICK, top=False, bottom=False)
    m.box(0, 0, RIDGE-.16, 41.56, .38, .23, COPPER)
    for d in (-1, 1):
        gable(m, d)
        x = 20.75*d
        sheet(m, (-x, 0, RIDGE), (x, 0, RIDGE),
              (x, 9.3*d, EAVE), (-x, 9.3*d, EAVE))
        m.box(0, 9.23*d, EAVE-.21, 41.53, .18, .21, SLATE, top=COPPER)
        w = m.wall((0, d*SIDE), (-d, d*SIDE))
        # Wide louvred band under the overhang, with narrow steel mullions.
        w.box(0, 16.96, 2*END, .206, 2.31, IRON, .042)
        w.box(0, 16.75, 2*END, .397, .32, PIER, .091)
        for j in range(9 if m.detail else 3):
            z = 17.18+j*(.235 if m.detail else .71)
            w.box(0, z, 2*END, .24, .088, "766c61", .174)
        for j in range(11):
            s = END*(j/5-1)
            w.box(s, .081, .49, .337, 17.1, PIER, .098)
            w.box(s, 17, .169, .34, 2.29, FLANGE, .101)
            if m.detail:
                w.box(s, .08, .54, .43, .47, STONE, .122)
                m.beam(w.pt(s, 18.03, .18), w.pt(s, 18.8, .94), .085, SLATE, 4)
                if 0<j<10 and j%2:
                    w.box(s+.282, .068, .13, .15, 18.88, STRAP, .281)
                    m.beam(w.pt(s+.282, 18.8, .28), w.pt(s+.282, 18.84, .94),
                           .097, STRAP, 6)
        for i in range(10):
            s = END*((i+.5)/5-1)
            sash(w, s, 9.23, 2.19, 2.72, WARM if (i-d)%7==2 else GLASS)
            if d==1 and i in (2,4):
                portal(w, s, 2.39, 4.25)
            else:
                sash(w, s, 1.56, 2.22, 2.67, WARM if (i+d)%6==2 else GLASS)


def delta(a, b):
    return tuple(x-y for x,y in zip(a,b))


def unit(d):
    q = sqrt(sum(k*k for k in d))
    return tuple(k/q for k in d)


def pipe(m, route, r, tint=DUCT):
    # Bend the pipe on a small fillet at each right-angle turn.
    n = 12 if m.detail else 6
    curve = [route[0]]
    for a,b,c in zip(route, route[1:], route[2:]):
        left, right = delta(a, b), delta(c, b)
        lim = .47*sqrt(min(sum(d*d for d in v) for v in (left, right)))
        rad = min(2.32*r, lim)
        steps = 5 if m.detail else 2
        for i in range(steps+1):
            u = i/steps
            curve.append(tuple(k+rad*((1-u)**2*x+u*u*y)
                               for k,x,y in zip(b, unit(left), unit(right))))
    curve.append(route[-1])
    a,b,c = unit(delta(curve[1], curve[0]))
    ref = (0, 1, 0) if abs(b)<.5 else (0, 0, 1)
    last = None
    for i,p in enumerate(curve):
        d = unit(delta(curve[min(i+1,len(curve)-1)], curve[max(i-1,0)]))
        scale = sum(k*l for k,l in zip(d, ref))
        ref = unit(tuple(l-scale*k for k,l in zip(d, ref)))
        x,y,z = d
        u,v,w = ref
        norm = (y*w-z*v, z*u-x*w, x*v-y*u)
        ring = []
        for j in range(n):
            t = tau*j/n
            ring.append(tuple(k+r*(l*cos(t)+h*sin(t))
                              for k,l,h in zip(p,ref,norm)))
        for j in range(n):
            if last:
                m.quad(last[j-1], last[j], ring[j], ring[j-1], tint)
            else:
                m.tri(p, ring[j], ring[j-1], STRAP)
            if i==len(curve)-1:
                m.tri(p, ring[j-1], ring[j], STRAP)
        last = ring


def catwalk(m, x, z, length, depth):
    # Cantilevered steel deck with a continuous bottom chord.
    back = 8.19
    y = back+depth
    m.box(x, back+depth*.5, z, length, depth, .19, STRAP)
    for i in (-1, 0, 1):
        s = x+i*(length*.5-.22)
        m.beam((s, back, z-1.42), (s, y-.12, z), .129, STRAP, 4)
        if m.detail:
            m.box(s, back+.15, z-1.56, .24, .31, 1.66, IRON)
            m.box(s, back+depth*.5, z-.14, .19, depth, .2, IRON)
    if not m.detail:
        return
    for j in range(7):
        s = x+length*(j/6-.5)
        m.box(s, y, z+.15, .065, .065, 1.02, STRAP)
    for h in (.3,.7,1.13):
        m.box(x, y, z+h, length, .079, .063, IRON)
        for s in (x-length*.5, x+length*.5):
            m.box(s, back+depth*.5, z+h, .079, depth, .064, STRAP)


def ironwork(m):
    # The upper air line rounds the southeast corner and crosses the gable.
    pipe(m, [(21, -8.7, 13.19), (21, 9.66, 13.19), (-1.52, 9.66, 13.19),
             (-1.52, 8.06, 13.19)], .526)
    pipe(m, [(19.29, 8, 6.31), (19.29, 9.34, 6.31), (1.82, 9.34, 6.31),
             (1.82, 8, 6.31)], .603)
    pipe(m, [(16.04, 9.66, 13.19), (16.04, 9.66, 9.95), (12.35, 9.66, 9.95),
             (12.35, 8.03, 9.95)], .313)
    pipe(m, [(7.58, 9.66, 13.19), (7.58, 9.66, 10.53), (7.58, 8, 10.53)], .284)
    catwalk(m, 10.2, 14.73, 8.27, 2.69)
    catwalk(m, 2.17, 6.97, 4.24, 1.96)
    for x in (8.25, 11.96):
        pipe(m, [(x, 8.08, 13.19), (x, 10.57, 13.19)], .749, STRAP)
        if not m.detail:
            continue
        pipe(m, [(x, 10.47, 13.19), (x, 10.61, 13.19)], .848, FLANGE)
        pipe(m, [(x, 10.58, 13.19), (x, 10.67, 13.19)], .614, IRON)
        for j in range(12):
            t = tau*j/12
            m.box(x+.743*cos(t), 10.645, 13.145+.743*sin(t),
                  .081, .105, .089, FLANGE)
    if not m.detail:
        return
    # Band clamps and the surviving hanger brackets on the masonry piers.
    for z,y,r in ((6.31,9.34,.659),(13.19,9.66,.584)):
        for i in range(5):
            x = 4*i+1.1
            pipe(m, [(x-.068, y, z), (x+.068, y, z)], r, STRAP)
            m.box(x, (8.31+y)*.5, z-r-.083, .17, y-8, .168, STRAP)
            m.beam((x,8.24,z-r-.84), (x,y-.06,z-r-.147), .083, IRON, 4)
    for y in (-8.2,-2.75,2.75,7.54):
        pipe(m, [(21, y-.082, 13.19), (21, y+.082, 13.19)], .599, STRAP)
        m.box(20.52, y, 12.46, 1.4, .25, .16, STRAP)
        m.beam((19.97,y,11.82), (21.06,y,12.51), .109, IRON, 4)
    for s in (-1,1):
        m.box(10.42+.37*s, 10.36, 8.51, .078, .082, 6.49, STRAP)
    for i in range(21):
        m.box(10.42, 10.36, 8.58+.31*i, .8, .083, .069, STRAP)
    m.box(10.42, 9.35, 8.379, 1.06, 2.21, .15, IRON)
    for s in (10.01, 10.8):
        m.beam((s, 8.08, 7.35), (s, 10.31, 8.44), .083, IRON, 4)
    # Short inspection port below the blind flange.
    pipe(m, [(8.25, 9.84, 13.13), (8.25, 9.84, 11.78),
             (8.25, 10.81, 11.78)], .39, STRAP)
    pipe(m, [(8.25, 10.77, 11.78), (8.25, 10.84, 11.78)], .454, FLANGE)
    pipe(m, [(8.25, 10.82, 11.78), (8.25, 10.91, 11.78)], .339, IRON)
    for x in (6.17, 14.23):
        m.beam((x, 8.11, 16.99), (x, 10.84, 14.87), .067, STRAP, 4)
    for x,z in ((12.35, 9.95), (7.58, 10.53)):
        pipe(m, [(x,8.411,z), (x,8.66,z)], .4, STRAP)


def build(m):
    nave(m)
    ironwork(m)
    for x,z,r in ((10, 3.33, 7.5), (2, 2.45, 6.81), (12, 12.83, 7.13)):
        m.light(x, 9.47, z, r, "ffb855")
