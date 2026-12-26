"""Santuario del Señor de la Expiración · Guadalupe, Nuevo León."""
from math import cos, pi, sin

from art import ashlar, brass, glass, metal, warm


PLACE = dict(
    name='Santuario del Señor de la Expiración',
    at=[-100.26020714, 25.67670751],
    angle=91.5,
    group='building',
    view=[-0.5, -3.3, 5.08, 19.95, 64, -68],
    detail=123,
    replace=[[[-7.39, -19.95], [5.63, -19.95], [5.63, -12.04], [4.08, -12.04], [4.08, 20.68],
      [-7.39, 20.68]]],
    lot={'ground': [[-8.42, -22.82], [6.4, -22.82], [6.4, -11.26], [4.84, -11.26], [4.84, 21.75],
                [-8.42, 21.75]],
     'surface': 'plaza'},
)


LIME = "f1ce8f"
SUN = "f8d99e"
CREAM = "ffedc6"
TRIM = "9a3932"
RED = "b94935"
WINE = "782f2b"
LOAM = ashlar("b79777")
COPING = "ceb090"
SOFFIT = "d2a776"
DECK = "d6bb9d"
WOOD = "5c382d"
DARK = "30241b"
WALNUT = "73432f"
PANE = glass("4e5c6c")
WARM = warm("916949")
IRON = metal("383634")
BELL = brass("ba884e")
FRONT = -19.95
REAR = 20.68


def cross(m, x, y, z, scale=1):
    m.box(x, y, z, .48*scale, .53*scale, .28*scale, WINE)
    m.box(x, y, z+.28*scale, .096*scale, .093*scale, 1.27*scale, IRON)
    m.box(x, y, z+1.02*scale, .86*scale, .12*scale, .101*scale, IRON)


def bell(m, x, y, z, r):
    m.box(x, y, z+.9*r, 2.23*r, .43*r, .32*r, WOOD)
    m.column(x, y, z+.61*r, .11*r, .42*r, IRON, 6)
    profile = [(.98, -.72), (1, -.6), (.74, -.35), (.59, .31), (.53, .55), (.24, .76)]
    m.lathe(x, y, [(a*r, z+b*r) for a, b in profile], BELL, 12 if m.detail else 7)
    m.column(x, y, z-.84*r, .12*r, .48*r, IRON, 6)


def arcade(m, x, y, z, span, depth, h, gaps):
    """Open tunnels and independent bells in the two tiers of the espadaña."""
    border = x-span/2
    n = 17 if m.detail else 6
    left, right = x-span/2, x+span/2
    end = y+depth
    for u, width in gaps:
        r = width/2
        v = u-r
        m.box((border+v)/2, y+depth/2, z, v-border, depth, h, LIME, top=CREAM)
        spring = z+h-r-.55
        for i in range(n):
            a, b = pi*i/n, pi*(i+1)/n
            p, q = u-r*cos(a), u-r*cos(b)
            ea, eb = spring+r*sin(a), spring+r*sin(b)
            for t in (y, end):
                m.quad((p, t, ea), (q, t, eb), (q, t, z+h), (p, t, z+h), SUN)
            m.quad((p, y, ea), (q, y, eb), (q, end, eb), (p, end, ea), "785338")
        for edge in (v-.012, u+r+.012):
            m.box(edge, y+depth/2, z+.06, .049, depth-.024, spring-z-.06, "684939")
        border = u+r
        bell(m, u, y+.35, spring-.64, r*.8)
        if m.detail:
            m.box(u, y+.35, spring-.64+.79*r, width+.05, .18, .14, WALNUT)
    m.box((border+right)/2, y+depth/2, z, right-border, depth, h, LIME, top=CREAM)
    for off, thick, over, color in ((-.08, .17, .14, WINE), (h, .18, .15, RED),
                                    (h+.18, .13, .26, TRIM), (h+.31, .13, .3, CREAM)):
        m.box(x, y+depth/2, z+off, span+2*over, depth+2*over, thick, color)
    for rise in ((.57, h-.95) if m.detail else ()):
        edge = left
        parts = [(a-b/2, a+b/2) for a, b in gaps]+[(right, right)]
        for stop, after in parts:
            for pos in (y-.022, end+.022):
                m.box((stop+edge)/2, pos, z+rise, stop-edge, .076, .112, TRIM)
            edge = after
        for edge in (left, right):
            m.box(edge, y+depth/2, z+rise, .08, depth+.06, .112, TRIM)
    if m.detail:
        for e in (left, right):
            for pos in (y+.13, end-.13):
                m.column(e, pos, z+h+.44, .24, .43, CREAM, n=4, upper=.031)


def tower(m):
    x = 2.5
    m.box(x, -16, 0, 6.26, 7.9, 8.92, LIME, top=COPING)
    arcade(m, x, FRONT, 8.92, 6.26, 7.9, 4.24, [(1.49, 1.08), (3.51, 1.08)])
    arcade(m, x, -19.09, 13.6, 4.53, 5.94, 3.97, [(2.5, 1.02)])
    m.box(x, -16.12, 17.98, 4.42, 5.83, .19, SUN)
    m.prism([(x-2.22, -19.01), (x+2.22, -19.01), (x+2.22, -13.23), (x-2.22, -13.23)],
            18.17, 19.74, SUN, CREAM, roof=[(x-.17, -16.24), (x+.17, -16.24), (x+.17, -16), (x-.17, -16)])
    cross(m, x, -16.12, 19.74, .84)
    for u in (1.46, 3.5):
        m.light(u, -19.25, 10.4, 4.72, "ffce8a")
    m.light(x, -18.91, 15.11, 5.69, "ffda8c")


def fan(w, s, z, r):
    m = w.model
    def pt(j, d):
        return w.pt(s+r*cos(pi*j/10), z+r*sin(pi*j/10), d)
    for i in range(10):
        m.tri(w.pt(s, z, .19), pt(i, .19), pt(i+1, .19), PANE)
        if m.detail:
            m.beam(w.pt(s, z, .225), pt(i, .232), .039, IRON, n=4)
    w.box(s, z, r*2, .16, .13, IRON, out=.19)


def front(m):
    w = m.wall((-7.39, FRONT), (5.63, FRONT))
    s = 3.82
    w.box(w.length/2, .03, w.length, .23, .23, RED, out=.025)
    w.arch(s, .26, 3.41, 5.72, TRIM, out=.17, n=16)
    w.arch(s, .27, 2.89, 5.39, IRON, out=.18, n=16)
    for i in (-1, 1):
        u = s+i*.682
        w.panel(u, .31, 1.32, 3.7, WOOD, out=.21)
        w.box(s+i*1.57, .22, .29, .32, 3.95, WINE, out=.153)
        w.box(s+i*1.57, 4.04, .48, .49, .19, RED, out=.15)
        if m.detail:
            for j in range(3):
                w.panel(u, .53+j*1.12, 1.05, .91, WALNUT, out=.235)
    if m.detail:
        for i in range(17):
            w.panel(s+(i-8)*.16, .3, .048, 3.7, IRON, out=.277)
    fan(w, s, 4, 1.383)
    w.box(s, 5.8, .47, .51, .5, RED, out=.145)
    # Tall choir opening beneath the quiet, flat left part of the façade.
    w.panel(s, 7.35, 2.13, 3.32, TRIM, out=.12)
    for x, top, width, tint, d in ((10.65, 10.91, 1.065, TRIM, .12),
                                   (10.38, 10.6, .83, PANE, .16)):
        m.tri(w.pt(s-width, x, d), w.pt(s+width, x, d), w.pt(s, top, d), tint)
    w.panel(s, 7.61, 1.66, 2.83, PANE, out=.16)
    w.panel(s, 7.61, .072, 2.83, IRON, out=.2)
    w.panel(s, 8.83, 1.66, .086, IRON, out=.205)
    w.box(s, 10.59, .44, .4, .44, RED, out=.124)
    for k in (-1, 1):
        m.beam(w.pt(s, 10.91, .136), w.pt(s+1.04*k, 10.64, .136), .045, WINE, n=4)
    for u in (.64, 6.56):
        w.box(u, 8.43, .66, .39, 4.63, SUN, out=.06)
    w.arch(11.43, 1.43, 1.72, 2.89, TRIM, out=.13, n=10)
    w.arch(11.43, 1.63, 1.29, 2.42, WARM, out=.17, n=10)
    for k in (-1, 0, 1):
        w.panel(11.43+k*.27, 1.63, .059, 2.23, IRON, out=.185)
    w.box(11.43, 2.51, 1.34, .09, .08, IRON, out=.18)
    cross(m, -3.57, -19.62, 13.06)
    for k in range(4):
        w.box(s, 0, 4.68-k*.051, 1.82-k*.4, .087*(k+1), LOAM, out=.92-.20*k, top=COPING)
    m.light(*w.pt(s, 3.4, 1.57), 8.65, "ffd48d")
    m.light(*w.pt(11.43, 4.9, .92), 6.2, "ffe2a7")


def calle_guadalupe(m):
    """The buttressed street elevation is quite distinct from the painted plaza end."""
    side = m.wall((-7.39, REAR), (-7.39, FRONT))
    pale = ashlar("cfb793")
    shade = ashlar("b59c80")
    buff = ashlar("dcc6a6")
    w = side.length
    side.box(w/2, .1, w-.06, .083, 12.27, pale, .05, top=COPING)
    side.box(w/2, 0, w-.06, .14, 1.08, CREAM, .081)
    # The courses step towards the forecourt above the shoulder of the return.
    side.box(w-2.08, .28, 3.71, .66, 8.88, shade, .354, top=buff)
    side.box(w-2.08, .02, 3.81, .76, 1.06, CREAM, .41)
    spans = [.64, 7.98, 15.17, 22.35, 29.53, 36.69]
    for i, t in enumerate(spans):
        side.box(t, .17, .88, .73, 7.55, buff, .407)
        side.box(t, 0, .914, .81, 1.06, CREAM, .43)
        side.box(t, 7.65, .72, .431, 4.92, pale, .253)
        for face in (-1, 1):
            a, b = t+face*.44, t+face*.36
            m.quad(side.pt(a, 7.72, .04), side.pt(a, 7.72, .77),
                   side.pt(b, 8.64, .47), side.pt(b, 8.64, .04), shade)
        m.quad(side.pt(t-.44, 7.72, .77), side.pt(t+.44, 7.72, .77),
               side.pt(t+.36, 8.64, .47), side.pt(t-.36, 8.64, .47), buff)
        if m.detail and i>0:
            m.beam(side.pt(t-.28, .94, .82), side.pt(t-.28, 7.75, .82), .062, "d6d0ba", n=5)
            m.beam(side.pt(t-.28, 7.75, .82), side.pt(t-.28, 8.72, .48), .062, "d6d0ba", n=5)
    for j, (left, right) in enumerate(zip(spans, spans[1:])):
        s = (left+right)/2
        if j!=2:
            side.box(s, 8.28, 1.72, .14, 2.84, shade, .134)
            side.panel(s, 8.46, 1.32, 2.43, WARM if j==1 else PANE, .218)
            side.box(s, 8.31, 1.77, .35, .17, buff, .22)
            if m.detail:
                for i in range(-2, 3):
                    side.panel(s+.237*i, 8.44, .046, 2.47, IRON, .248)
                for i in range(5):
                    side.panel(s, 8.69+.46*i, 1.36, .041, IRON, .255)
        if m.detail:
            for k in range(10):
                t = left+.91+(k*1.71+j*1.32)%5.61
                side.panel(t, 1.4+(k*3.27+j*.19)%6.29, .61, .32, shade if (k+j)%3 else buff, .112)
    # Semicircular street portal with a deep stone reveal and a dark leaf.
    s = (spans[2]+spans[3])/2
    side.arch(s, .14, 3.44, 5.28, DARK, .169, 15)
    for sign in (-1, 1):
        side.box(s+sign*1.65, .1, .32, .581, 3.47, buff, .383)
        side.box(s+sign*1.65, 3.47, .43, .695, .19, pale, .421)
        side.panel(s+sign*.66, .19, 1.27, 3.29, WOOD, .201)
    for i in range(15):
        def ring(j, r, d):
            angle = pi*j/15
            return side.pt(s+r*cos(angle), 3.57+r*sin(angle), d)
        m.quad(ring(i, 1.5, .673), ring(i, 1.82, .673), ring(i+1, 1.82, .673),
               ring(i+1, 1.5, .673), buff if i%3 else pale)
        for r, color in ((1.5, "75553a"), (1.82, shade)):
            m.quad(ring(i, r, .18), ring(i, r, .673), ring(i+1, r, .673), ring(i+1, r, .18), color)
    side.box(s, .02, 3.09, .81, .14, pale, .422)
    m.light(*side.pt(s, 4.11, 1.12), 6.17, "ffda96")


def build(m):
    # Set the nave back on the right to leave the lower adjoining walk open.
    m.box(-4.01, -16, 0, 6.76, 7.90, 12.31, LIME, top=DECK)
    m.box(-1.655, 4.315, 0, 11.47, 32.73, 12.31, LIME, top=DECK)
    m.box(-4.01, -19.59, 12.31, 6.76, .72, .75, LIME, top=CREAM)
    m.box(-1.655, 20.5, 12.31, 11.47, .36, .52, SUN)
    for x, y, length in ((-7.23, .35, 39.96), (3.92, 4.315, 32.73)):
        m.box(x, y, 12.31, .32, length, .54, SUN, top=CREAM)
    # Low rise over the nave with a shallower return behind the tower.
    for x in (-6.99, 3.72):
        m.quad((x, -12.03, 12.44), (x, 20.33, 12.44),
               (-1.63, 20.33, 13.23), (-1.63, -12.03, 13.23), COPING)
    m.box(-4.01, -15.44, 12.31, 5.82, 7.12, .39, DECK, top=COPING)
    m.box(-1.655, 4.16, 0, 11.51, 33.07, .42, LOAM)
    calle_guadalupe(m)
    w = m.wall((4.08, -12.05), (4.08, REAR))
    for j in range(5):
        s = w.length*(j+.6)/5.28
        w.arch(s, 7.17, 1.33, 3.28, SOFFIT, out=.051, n=8 if m.detail else 4)
        w.arch(s, 7.39, 1.01, 2.89, WARM if j==2 else PANE, out=.066, n=8 if m.detail else 4)
        if m.detail:
            w.box(s, 7.13, 1.48, .25, .17, CREAM, .12)
            w.panel(s, 7.39, .062, 2.76, IRON, .111)
            w.panel(s, 8.85, 1.05, .084, IRON, .115)
    w.box(w.length/2, 12.13, w.length, .18, .24, SUN)
    tower(m)
    front(m)
