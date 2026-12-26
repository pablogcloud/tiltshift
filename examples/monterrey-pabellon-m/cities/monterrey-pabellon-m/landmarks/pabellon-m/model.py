"""Pabellón M · Monterrey, Nuevo León."""
from math import cos, sin, pi, tau

from art import circle, curtain, glass, glow, rectangle, warm


PLACE = dict(
    name='Pabellón M',
    at=[-100.31684908, 25.66566392],
    angle=-10.6,
    group='building',
    view=[-11, -2, 86, 17.36, 58, -19.4],
    detail=82,
    replace=[[[-66, -66], [-30, -66], [-30, -56], [49, -56], [67, -28], [67, 66], [-66, 66]]],
    lot={'ground': [[-68, -68], [-28, -68], [-28, -58], [51, -58], [69, -29], [69, 68],
                [-68, 68]],
     'surface': 'plaza'},
    anchor=[-48, -47, 206.5],
)


CONCRETE = "d8d1bf"
ZINC = "a8b9c4"
TRIM = "334754"
SOFFIT = "283743"


def tower(m):
    # On the Constitución frontage. The double frames pass through two
    # outdoor mechanical galleries and project beyond all four faces.
    x, y = -48, -47
    m.box(x, y, 0, 24, 24, 201, glass("1b3544"), top=SOFFIT, bottom=False)
    for z, high, count, color in ((9, 63, 14, "274758"), (68, 109, 11, "24586d"),
                                  (114, 199, 22, "285b72")):
        r = rectangle(x, y, 32.6, 32.6)
        m.prism(r, z, high, curtain(color), cap=SOFFIT)
        m.cap(r, z, SOFFIT)
        for w in m.walls(r):
            for level in (z, high-.58):
                w.panel(16.3, level, 32.6, .57, TRIM, .09)
            if m.detail:
                for i in range(1, count):
                    w.panel(16.3, z+(high-z)*i/count-.32, 32.6, .64, "223f51", .085)
                for i in range(1, 20):
                    w.panel(32.6*i/20, z+.55, .105, high-z-1.2, "456373", .17)
    # The blades are solid concrete, including the projecting edges above
    # the crown. Leave air in between them instead of lighting the slots.
    for side, w in enumerate(m.walls(rectangle(x, y, 36.4, 36.4))):
        for s in (12.2, 24.2):
            w.box(s, 0, 1.42, 8.9, 206.5, CONCRETE, -3.8)
            w.panel(s, .4, .98, 6, "bcab8d", .71)
            if m.detail:
                for level in [8.2, 64, 109.8, 199.35]:
                    w.panel(s, level, 1.46, .23, "a09f98", .71)
            m.light(*w.xy(s, .1), .65, 5.4, "ffbc78", True)
        for z in (63, 109):
            w.panel(18.2, z+.28, 11, .18, glow("c48b4c"), -5.98)
            if m.detail:
                for j in range(6):
                    w.panel(18.2, z+.95+j*.56, 10, .24, TRIM, -5.91)
                w.box(18.2, z+.9, 31.8, .13, .12, "73858c", -2.1)
        for i in range(6):
            s = 8.2+i*4
            w.panel(s, .45, 3.35, 6.65, warm("57747c") if (i+side)%3 == 1 else glass("325365"), -5.92)
        w.box(18.2, 6.9, 12, 5.94, .48, TRIM, -3)
        w.panel(18.2, 6.96, 10, .13, glow("ffbb6b"), .02)
        if m.detail:
            for j in (-1, 1):
                w.box(18.2+j*4.35, 0, .47, .48, 6.85, CONCRETE, -.56)
                w.box(18.2+j*2.20, 199, .95, 3.2, 2.4, ZINC, -4)
    # Non-lettered landing deck, parapet lights and a recessed mechanical floor.
    m.box(x, y, 201, 25.6, 25.6, 2.25, TRIM, top="5c7775", bottom=False)
    m.box(x, y, 203.25, 29.4, 29.4, .88, "526467", top="60807c")
    a = circle(x, y, 9.3, 32 if m.detail else 16)
    b = circle(x, y, 8.84, len(a))
    m.cap(a, 204.22, "e0bb62", holes=[b])
    for u, v in rectangle(x, y, 28, 28):
        m.light(u, v, 204.32, 2, "ff6855", True)
    if m.detail:
        for w in m.walls(rectangle(x, y, 29.4, 29.4)):
            w.panel(14.7, 203.42, 29.4, .22, glow("678ed7"), .12)
            for i in range(8):
                w.box(2.1+i*3.6, 199, .44, .48, 4.15, "7d9094", -1.5)


def auditorium(m):
    # Curving metal ribs run transverse to the long east-west axis.
    # A slightly asymmetrical envelope narrows at the east end.
    n, bands = (24, 18) if m.detail else (12, 10)
    def section(i):
        t = -pi/2+.042+(pi-.084)*i/bands
        x = 24 + 41.7*sin(t)
        k = cos(t)*(1-.14*sin(t))
        return [(x, -3.3 + 32.4*k*cos(tau*j/n), 24.5 + 19.45*cos(t)*sin(tau*j/n))
                for j in range(n)]
    prev = section(0)
    for i in range(1, bands+1):
        cur = section(i)
        for j in range(n):
            b = (j+1)%n
            color = ("d3dade","c9d2d8","ced6db")[(i+j//3)%3]
            m.quad(prev[j], prev[b], cur[b], cur[j], color)
        if m.detail and i < bands:
            for j in range(n//2):
                m.beam(cur[j], cur[j+1], .104, "94a7b2", 4)
        prev = cur
    for i in (0, bands):
        pts = section(i)
        for j in range(n):
            m.tri((pts[0][0], -3.3, 24.5), pts[j], pts[(j+1)%n], ZINC)
    # Warm foyer visible below the lip, without a luminous screen.
    for i in range(12):
        a, b = [-pi+pi*(i+j)/12 for j in (0, 1)]
        def p(t):
            return 24+37*cos(t), -3.3+29*(1-.14*cos(t))*sin(t)
        w = m.wall(p(a), p(b))
        w.panel(w.length/2, 9.8, w.length, 9, glass("36525a"), .04)
        w.panel(w.length/2, 14.05, w.length, .24, glow("e4ad68"), .14)
        if 2 <= i < 11:
            w.panel(w.length/2, 10.05, w.length*.59, 3.4,
                    warm("926d4f") if i%3 else glass("4c6c75"), .18)
            if m.detail:
                w.panel(w.length/2, 9.95, .21, 4.12, TRIM, .26)
        if m.detail:
            w.box(0, 9.8, .55, .65, 10.9, CONCRETE)


def podium(m):
    # Shared concourse, six lower galleries, cinema and meeting rooms.
    base = [(-66,-28),(-30,-28),(-30,-56),(49,-56),(67,-28),(67,66),(-66,66)]
    m.prism(base, 0, 9.8, "b1a999", cap="c4c3b8")
    for w in m.walls(base):
        n = round(w.length/6)
        for i in range(n):
            s = (i+.5)*w.length/n
            w.panel(s, 1, w.length/n-.78, 7.8, glass("365564"), .14)
            if i % 4 == 1:
                w.panel(s, 1.52, w.length/n-1.28, 3.18, warm("7d7768"), .175)
            if m.detail:
                w.panel(s, 5, w.length/n-.73, .3, TRIM, .22)
                w.panel(s, 1, .2, 7.8, ZINC, .24)
        w.panel(w.length/2, 8.85, w.length, .35, CONCRETE, .27)
    # The recessed passage to the tower links the western concourse
    # to the back of the lobby, under the hotel overhang.
    m.box(-48, -31.42, 0, 14, 7.33, 7.85, glass("385666"), top=ZINC, bottom=False)
    m.box(-32.3, -42, 0, 6.68, 9.45, 7.48, glass("405962"), top=ZINC, bottom=False)
    if m.detail:
        for x in [-34.8, -32.5, -30.2]:
            m.box(x, -46.76, 0, .22, .18, 7.48, CONCRETE)
    # West convention hall. The deep vertical folds and blank panels
    # are visible behind the office shaft from the river.
    m.box(-47, 8.5, 9.8, 38, 73, 44.5, "9a8480", top="9fa8aa", bottom=False)
    for w in m.walls(rectangle(-47, 8.5, 38, 73)):
        n = round(w.length/7.5)
        for i in range(n):
            s = w.length*(i+.5)/n
            w.panel(s, 10, w.length/n-.74, 33.55, "876e67", .12)
            w.panel(s, 44, w.length/n-.64, 8.8, "9cadb2", .14)
            if m.detail:
                w.box(i*w.length/n, 10, .58, .75, 43.8, "c5c5bb")
                w.panel(s, 11, .63, 30, glass("3b4b57"), .25)
    m.box(.5, 55.5, 9.8, 133, 21, 31.8, "b8b1a3", top="bab9b4", bottom=False)
    m.box(19.5, 39, 9.8, 95, 12, 29.5, "827e74", top="b6b7ad", bottom=False)
    m.box(58, 26.5, 9.8, 18, 13, 32.2, "909ea0", bottom=False)
    for w in (m.wall((67,66),(-66,66)),m.wall((67,20),(67,66))):
        w.panel(w.length/2, 10.1, w.length, 30.65, curtain("627985"), .18)
        if m.detail:
            for i in range(1,9):
                w.panel(w.length/2, 9.82+i*3.45, w.length, .3, CONCRETE, .3)
    # Raised foyer between shell and tower, and the protected front arrival.
    m.box(-23, -7.5, 9.8, 10, 81, 19.6, glass("405b66"), top="b5bdba", bottom=False)
    m.box(-3, -43, 9.8, 30, 12, 19.4, glass("41545d"), top="babcb4", bottom=False)
    m.box(-2.8, -50, 13, 31, 1.8, 13.3, "272e3a")
    m.box(-5, -53, 10.6, 37.2, 8, .54, "918b7d")
    # Access from the pedestrian level below the marquee.
    entry = m.wall((-28, -56), (13, -56))
    entry.panel(21, .3, 27, 8, glass("304b54"), .4)
    entry.panel(21, 8.05, 27, .27, glow("f4b866"), .49)
    for i in range(6):
        s = 10+i*4.4
        entry.panel(s, .38, 3.8, 4.8, warm("8b775e"), .56)
        if m.detail:
            entry.panel(s, .33, .16, 5.06, TRIM, .7)
            entry.box(s+2, 0, .65, 1.3, 10.6, CONCRETE, .33)
    for i in range(5):
        x = -19+i*7
        m.box(x, -54.8, 9.8, .58, .65, .8, CONCRETE)
        m.light(x, -56.3, 7.8, 6.3, "ffcd86", True)
    if m.detail:
        for x in (-56, -46, -36):
            for y in (-19,1,21,36):
                m.box(x, y, 54.3, 5.5, 7.8, .7, "879795", bottom=False)
                m.box(x, y, 55, 4.2, 6.5, .5, "cbd1ca", bottom=False)
        for x in (-45,-20,17,44):
            m.box(x, 55, 41.6, 12, 8, 1.8, "8a9696", bottom=False)
            for i in range(3):
                m.column(x+i*3-3, 55, 43.4, 1.3, .36, TRIM, 8)
        for i in range(8):
            m.box(-5+i*4, -40, 9.8, .52, .52, 5, "989789")


def build(m):
    tower(m)
    podium(m)
    auditorium(m)
