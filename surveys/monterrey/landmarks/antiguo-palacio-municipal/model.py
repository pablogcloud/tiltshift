"""Antiguo Palacio Municipal de Monterrey · Monterrey, Nuevo León."""
from math import cos, pi, sin

from art import glass, rectangle, warm


PLACE = dict(
    name='Antiguo Palacio Municipal de Monterrey',
    at=[-100.31131271, 25.66625361],
    angle=80.5,
    group='building',
    view=[-1, -2, 3.7, 19.71, 65, -104],
    detail=120,
    replace=[[[-18.44, -21.64], [18.44, -21.64], [18.44, 21.64], [-18.44, 21.64]]],
    clear=[[(-19.46, -22.69), (19.46, -22.69), (19.46, 22.69), (-19.46, 22.69)]],
)


CREAM = "f2e1bb"
OCHRE = "d5a25a"
TRIM = "bf8b47"
WOOD = "71492f"
IRON = "443c37"
BASE = "c49d6b"
ROOF = "b7a997"
WALLS = rectangle(0, 0, 36.7, 43.1)


def arch(m, w, s, dz, r, top, outer, inside):
    """Two spandrels and a curved soffit. The walkway remains open."""
    n = 9 if m.detail else 5
    def point(i, radius, out):
        t = pi*(1-i/n)
        return w.pt(s+radius*cos(t), dz+radius*sin(t), out)

    for i in range(n):
        a, b = point(i, r, outer), point(i+1, r, outer)
        m.quad(a, b, (*b[:2], top), (*a[:2], top), CREAM)
        if m.detail:
            c, d = point(i, r, inside), point(i+1, r, inside)
            m.quad(c, d, (*d[:2], top), (*c[:2], top), "e6d1a6")
            m.quad(a, c, d, b, "d5bd92")
            m.quad(point(i, r, outer+.046), point(i+1, r, outer+.046),
                   point(i+1, r+.23, outer+.046), point(i, r+.23, outer+.046), OCHRE)


def doorway(m, w, s, main, lit):
    # Timber French doors on a continuous wrought iron balcony.
    width = 2.04 if main else 1.4
    high = 3.1 if main else 2.53
    w.panel(s, 5.07, width+.96, high+.46, OCHRE, .075)
    w.panel(s, 5.07, width+.16, high+.08, "533e2c", .12)
    w.panel(s, 5.12, width, high, warm("9c6c45") if lit else glass("624838"), .165)
    if m.detail:
        w.panel(s, 5.12, .12, high, WOOD, .24)
        w.panel(s, 5.12+high*.65, width, .12, WOOD, .24)
        w.panel(s, 5.12, width, .47, WOOD, .24)
        if not main:
            w.panel(s, 8.47, 2.47, .69, TRIM, .056)
            w.panel(s, 8.56, 2.28, .51, CREAM, .115)
    if main:
        for k in [-1, 1]:
            w.box(s+k*1.29, 5.1, .28, .36, 3.31, TRIM, .2)
        w.box(s, 8.42, 3.16, .44, .25, TRIM, .16)
        w.box(s, 8.72, 3.45, .52, .14, OCHRE, .19)


def pediment(m, w):
    # The relief and inscribed stone are represented by their outer profile.
    c = w.length*.5
    profile = [(0, 13.64), (.45, 13.4), (.5, 13.04), (1.07, 12.78),
               (1.39, 12.23), (2.15, 11.98), (2.7, 11.96), (2.93, 11.62),
               (3.56, 11.48), (3.56, 10.62)]
    for k in (-1, 1):
        for i, ((a, z), (b, h)) in enumerate(zip(profile, profile[1:])):
            x, y = c+a*k, c+b*k
            for d in (.43, -.15):
                u, v = w.pt(x, z, d), w.pt(y, h, d)
                if i == len(profile)-2:
                    continue
                m.quad((*u[:2], 10.62), (*v[:2], 10.62), v, u, "c48866")
            m.quad(w.pt(x, z, -.15), w.pt(x, z, .43), w.pt(y, h, .43),
                   w.pt(y, h, -.15), "ab7959")


def facade(m, w, bays, j):
    span = w.length
    step = (span-1.04)/bays
    for i in range(bays):
        mid = .52+(i+.5)*step
        main = (bays == 7 and i == 3)
        r = (step-1.03)/2
        arch(m, w, mid, 2.22, r, 4.82, .015, -.91)
        doorway(m, w, mid, main, (i+2*j)%4 == 1 or main)
        if m.detail:
            for k in range(5):
                # Small brackets beneath the balcony.
                w.panel(mid+(k-2)*step/5, 4.61, .19, .26, TRIM, .66)
            for k in range(6):
                x = mid+(k-2.5)*step/6
                w.panel(x, 10.51, .23, .87, CREAM, .08)
                w.panel(x, 10.66, .37, .28, CREAM, .13)
            for k in range(9):
                x = mid+(k-4)*step/9
                w.panel(x, 5.13, .062, .88, IRON, .972)
        # A recessed outer door in the arcade wall, set back under the gallery.
        count = bays-2
        if 0 < i < bays-1:
            x = 4+(i-.5)*(span-8)/count
            if main:
                for sign in (-1, 1):
                    w.box(x+sign*1.4, .14, .34, .36, 4.2, BASE, -3.08)
                w.box(x, 4.04, 3.25, .37, .32, TRIM, -3.07)
                m.light(*w.xy(x, -6.35), 3.65, 3.3, "ffc274", True)
            else:
                w.arch(x, .3, 1.89, 3.45, BASE, -3.15, 7)
                w.arch(x, .32, 1.47, 3.19, glass("4c352d"), -3.04, 7)
        if i%2 == 1 or main:
            m.light(*w.xy(mid, -1.7), 3.83, 3.6, "ffb35e", True)

    for i in range(bays+1):
        s = .52+i*step
        if i < bays:
            w.box(s, .12, 1.03, .94, 4.67, OCHRE, -.452)
            if m.detail:
                w.box(s, .1, 1.29, 1.18, .44, BASE, -.45)
                w.box(s, 2.12, 1.27, 1.15, .18, TRIM, -.45)
                w.box(s, 2.26, 1.4, 1.26, .12, "e2bd85", -.45)
        w.panel(s, .65, .64, 1.29, CREAM, .08)
        if m.detail:
            w.panel(s, .73, .47, 1.13, OCHRE, .12)
            w.box(s, 9.14, .91, .39, .24, TRIM, .065)
        w.panel(s, 5.09, .65, 4.12, OCHRE, .115)
        if i < bays:
            w.box(s, 10.37, .65, .73, 1, OCHRE, -.16)
            if m.detail:
                x, y = w.xy(s, -.16)
                m.column(x, y, 11.51, .2, .27, OCHRE, 6, upper=.33)
                m.column(x, y, 11.78, .33, .52, TRIM, 6, upper=.04)
            m.light(*w.xy(s, .59), 5.49, 3.83, "ffc373")

    w.panel(span/2, 9.26, span, .19, OCHRE, .14)
    w.panel(span/2, 10.04, span, .37, TRIM, .18)
    w.box(span/2, 11.31, span+.36, .64, .21, TRIM, -.04)
    w.panel(span/2, 5.93, span+1.86, .1, IRON, 1)
    if m.detail:
        w.panel(span/2, 5.2, span+1.86, .084, IRON, 1)
        w.panel(span/2, 5.78, span+1.86, .059, IRON, 1)
        for i in range(bays*2+1):
            w.panel(.52+i*step/2, 5.1, .105, .85, IRON, 1.02)


def courtyard(m):
    # The upper gallery is recessed on all four sides of the inner court.
    low = rectangle(0, 0, 12.6, 17.6)
    high = rectangle(0, 0, 17.6, 22.6)
    m.sides(low, 0, low, .16, BASE)
    m.cap(low, .16, "b47856")
    for j, w in enumerate(m.walls(low[::-1])):
        if j%2:
            w.panel(w.length/2, .16, w.length, 4.9, "e7cda0", 0)
        else:
            span = (w.length-2.8)*.5
            for x in [span/2, w.length-span/2]:
                w.panel(x, .16, span, 4.9, "e7cda0", 0)
            w.panel(w.length/2, 4.23, 2.8, .83, "e7cda0", 0)
    m.sides(high[::-1], 5.06, high[::-1], 10.37, "d3b78a")
    m.cap(high, 5.06, "c38c69", holes=[low])
    for j, w in enumerate(m.walls(low[::-1])):
        n = 3 if j%2 == 0 else 4
        d = w.length/n
        for i in range(n):
            s = d*(i+.5)
            if j%2 or i != n//2:
                w.panel(s, .19, 1.67, 3.64, BASE, .09)
                w.panel(s, .23, 1.21, 3.29, WOOD, .16)
            if m.detail:
                arch(m, w, s, 7.62, (d-.55)*.5, 10.02, .01, -.48)
                x, y = w.xy(i*d, -.24)
                m.column(x, y, 5, .29, 2.7, OCHRE, 7)
                w.box(i*d, 7.54, .81, .78, .25, TRIM, -.23)
                w.panel(s, 5.12, 1.45, 2.85, glass("634635"), -2.37)
        w.panel(w.length*.5, 5.93, w.length, .13, IRON, .075)
        w.panel(w.length*.5, 9.94, w.length, .69, OCHRE, .04)
        m.light(*w.xy(w.length/2, -.91), 7.45, 4.6, "ffb45c")
    m.cap(WALLS, 10.42, ROOF, holes=[low])
    if m.detail:
        for x in [-1, 1]:
            for y in [-1, 1]:
                m.box(x*11.7, y*15.7, 10.37, 2.4, 1.9, .28, "9c9080", bottom=False)
                m.box(x*11.7, y*15.7, 10.65, 2.06, 1.58, .2, "d2c9b3", bottom=False)


def build(m):
    base = rectangle(0, 0, 30.3, 36.7)
    court = rectangle(0, 0, 12.6, 17.6)
    m.sides(WALLS, 0, WALLS, .12, BASE)
    m.cap(WALLS, .12, "c69e7e", holes=[court])
    for j, w in enumerate(m.walls(base)):
        if j%2:
            w.panel(w.length/2, .12, w.length, 4.7, "dbc293", 0)
        else:
            span = (w.length-2.8)*.5
            for x in [span/2, w.length-span/2]:
                w.panel(x, .12, span, 4.7, "dbc293", 0)
            w.panel(w.length/2, 4.23, 2.8, .59, "dbc293", 0)
            for sign in (-1, 1):
                w.box(w.length/2+sign*1.43, .12, .18, 9.58, 4.16, "a78558", -4.79)
    m.sides(WALLS, 5.08, WALLS, 10.37, CREAM)
    for w, d, z, h, color in [(38.53, 44.93, 4.78, .31, "e6ca96"),
                              (37.19, 43.59, 9.34, .22, OCHRE),
                              (37.52, 43.92, 10.21, .34, "d6a35e")]:
        outer = rectangle(0, 0, w, d)
        m.sides(outer, z, outer, z+h, color)
        m.cap(outer, z+h, color, holes=[court if z < 5 else WALLS])
        if z < 5:
            m.cap(outer, z, "e3ccb1", holes=[court])
    for j, w in enumerate(m.walls(WALLS)):
        facade(m, w, 7 if j%2 == 0 else 9, j)
        if j == 0:
            pediment(m, w)
    courtyard(m)
