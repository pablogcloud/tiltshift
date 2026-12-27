"""Restored steel portal of the former Pier 54 shed, without its lettering.

Local +y runs along the portal, about 7 degrees east of true north. +x faces
the street. The street frame carries the arch. The river frame is one long
plate girder on three posts. Principal levels are 2014 lidar elevations less
the local ground. The plinths, member sections and lighting are estimates.
"""
from math import asin, cos, pi, sin, sqrt
from art import lit

PLACE = dict(name="Pier 54 Arch", at=[-74.00939470, 40.74133184], angle=-6.99,
             group="attraction", view=[0, 0, 6.6, 20.15, 62, -62],
             detail=60, anchor=[2.4, .1, 15.2])

RUST = "7c5140"
DEEP = "68432f"
FLANGE = "8a5c48"
PLINTH = "86584a"
PANEL = "94604a"
LAMP = lit("ffe2b4")

E, W = 2.35, -2.35           # street and river frames
C = .05                      # arch centre
POSTS = [-14.35, -9.2, C, 9.0, 14.4]
TOP, UNDER = 7.7, 6.25       # main girders
TRANSOM = 4.55
SILL = 8.85                  # head of the solid panels
BAR = 11.4
R, RI, ZC = 7.55, 6.83, 7.15 # outer sweep, inner sweep, centre height
BAY = 1.5


def post(m, x, y, z, top):
    """Two flanges and a web, on the box plinth added in the restoration."""
    m.box(x, y, 0, .78, .78, z, PLINTH, bottom=False)
    m.box(x-.17, y, z, .06, .4, top-z, RUST, bottom=False)
    m.box(x+.17, y, z, .06, .4, top-z, RUST, bottom=False)
    m.box(x, y, z, .28, .1, top-z, DEEP, bottom=False)


def along_y(m, x, a, b, z, top, web=.12, flange=.46):
    m.box(x, (a+b)/2, z+.07, web, b-a, top-z-.14, RUST, top=False, bottom=False)
    for q in (z, top-.07):
        m.box(x, (a+b)/2, q, flange, b-a, .07, FLANGE)


def across(m, y, z, top, a=W+.23, b=E-.23, flange=.34):
    m.box((a+b)/2, y, z+.06, b-a, .1, top-z-.12, DEEP, top=False, bottom=False)
    for q in (z, top-.06):
        m.box((a+b)/2, y, q, b-a, flange, .06, RUST)


def sweep(m, outer, inner, x0, x1, tint, n):
    """Rectangular section following the arch down to the girder."""
    def pt(r, i, x):
        t = asin((TOP-ZC)/r)
        t += (pi-2*t)*i/n
        return (x, C+r*cos(t), ZC+r*sin(t))
    for i in range(n):
        j = i+1
        o0, o1, p0, p1 = (pt(outer, k, x) for k in (i, j) for x in (x0, x1))
        i0, i1, j0, j1 = (pt(inner, k, x) for k in (i, j) for x in (x0, x1))
        m.quad(o0, o1, p1, p0, tint)
        m.quad(i1, i0, j0, j1, tint)
        m.quad(i1, o1, p1, j1, tint)
        m.quad(o0, i0, j0, p0, tint)


def bracket(m, y, side, n=5):
    """Curved knee plate below the lintel."""
    size, x0, x1 = 1.05, E-.09, E+.09
    corner = (y, UNDER)
    curve = [(y+side*size*(1-sin(pi/2*i/n)), UNDER-size*(1-cos(pi/2*i/n)))
             for i in range(n+1)]
    for (a, p), (b, q) in zip(curve, curve[1:]):
        front = [(x1, *corner), (x1, b, q), (x1, a, p)]
        back = [(x0, *corner), (x0, a, p), (x0, b, q)]
        under = [(x0, a, p), (x1, a, p), (x1, b, q), (x0, b, q)]
        if side < 0:
            front, back, under = front[::-1], back[::-1], under[::-1]
        m.tri(*front, DEEP)
        m.tri(*back, DEEP)
        m.quad(*under, DEEP)


def build(m):
    for y in POSTS:
        end = abs(y) > 12
        post(m, E, y, 2.0, TOP+.2 if end else UNDER)
    for y in (POSTS[0], C, POSTS[-1]):
        post(m, W, y, 1.15, TOP+.2 if y != C else UNDER)

    # River girder, street lintel and the lighter street wings.
    along_y(m, W, POSTS[0]+.2, POSTS[-1]-.2, UNDER, TOP)
    along_y(m, E, POSTS[1]-.25, POSTS[3]+.25, UNDER, TOP, .34, .56)
    for a, b in ((POSTS[0]+.2, POSTS[1]-.25), (POSTS[3]+.25, POSTS[4]-.2)):
        along_y(m, E, a, b, TOP-.62, TOP-.04, .1, .26)
        along_y(m, .7, a, b, TOP-.62, TOP-.04, .1, .26)
    for y in POSTS:
        end = abs(y) > 12
        across(m, y, TOP-(.62 if end else 1.25), TOP-.08)
    for y in (-4.5, 4.6):
        across(m, y, TOP-.6, TOP-.15, flange=.24)

    # Transom and the open screen between it and the lintel.
    along_y(m, E, POSTS[1]-.35, POSTS[3]+.35, TRANSOM-.34, TRANSOM, .16, .4)
    for i in range(-5, 6):
        if i:
            m.box(E, C+i*BAY, TRANSOM, .24, .15, UNDER-TRANSOM, RUST, top=False, bottom=False)
    for y, side in ((C-5*BAY+.07, 1), (C+5*BAY-.07, -1), (C-.2, -1), (C+.2, 1)):
        bracket(m, y, side, 5 if m.detail else 2)

    # Arch: recessed web between two projecting flanges, mullions and one bar.
    n = 36 if m.detail else 20
    if m.detail:
        sweep(m, R-.07, RI+.07, E-.22, E+.22, RUST, n)
        sweep(m, R, R-.07, E-.34, E+.34, FLANGE, n)
        sweep(m, RI+.07, RI, E-.34, E+.34, FLANGE, n)
    else:
        sweep(m, R, RI, E-.32, E+.32, RUST, n)
    for i in range(-4, 5):
        head = ZC+sqrt(RI**2-(i*BAY)**2)
        m.box(E, C+i*BAY, TOP, .3, .16, head+.05-TOP, RUST, top=False, bottom=False)
    reach = sqrt(RI**2-(BAR-ZC)**2)
    m.box(E, C, BAR-.11, .2, 2*reach+.1, .22, RUST)
    reach = sqrt(RI**2-(SILL-ZC)**2)
    m.box(E, C, TOP, .1, 2*reach+.1, SILL-TOP-.1, PANEL, top=False, bottom=False)
    m.box(E, C, SILL-.1, .24, 2*reach+.1, .1, FLANGE)

    # Raking braces hold the arch back to the river girder.
    for i in (-3, 0, 3):
        z = min(BAR, ZC+sqrt(RI**2-(i*BAY)**2))
        m.beam((E-.15, C+i*BAY, z), (W+.1, C+i*BAY, TOP), .11, DEEP, 4)

    # Small shielded fixtures below the girders and at the foot of the arch.
    # Faint downlight on the posts, kept low so it stays off the girders.
    for y in (-11.7, -4.6, 4.8, 11.7):
        m.light(0, y, 2.4, 5.6, "ffe0b0")
    for y in (-4.4, C, 4.6):
        m.light(E+.5, y, SILL-.4, 3.2, "ffad5c")

    if not m.detail:
        return
    # Web stiffeners.
    for i in range(1, 28):
        y = POSTS[0]+.2+i*(POSTS[-1]-POSTS[0]-.4)/28
        m.box(W, y, UNDER+.07, .36, .05, TOP-UNDER-.14, DEEP, top=False, bottom=False)
    for y in (-8.7, -7.55, C, 7.75, 8.6):
        m.box(E, y, UNDER+.07, .5, .08, TOP-UNDER-.14, DEEP, top=False, bottom=False)
    # Radial splice ribs in the recess of the arch.
    for i in range(1, 14):
        t = pi*i/14
        a, b = ((E, C+r*cos(t), ZC+r*sin(t)) for r in (RI+.07, R-.07))
        for x in (E-.27, E+.27):
            m.beam((x, *a[1:]), (x, *b[1:]), .045, DEEP, 4)
    # Fields of the solid panels. Flat faces keep the uplight free of flicker.
    for i in range(-4, 4):
        a, b = C+(i+.5)*BAY-.53, C+(i+.5)*BAY+.53
        z0, z1, x = TOP+.2, SILL-.25, E+.09
        m.quad((x, a, z0), (x, b, z0), (x, b, z1), (x, a, z1), DEEP)
        x = E-.09
        m.quad((x, b, z0), (x, a, z0), (x, a, z1), (x, b, z1), DEEP)
    # Plinth collars, wing struts, lamp heads.
    for x, y, z in [(E, y, 2.0) for y in POSTS]+[(W, y, 1.15) for y in (POSTS[0], C, POSTS[-1])]:
        m.box(x, y, z, .6, .6, .06, DEEP)
    for y, q in ((POSTS[0]+.4, POSTS[1]-.4), (POSTS[4]-.4, POSTS[3]+.4)):
        m.beam((E, y, TOP-.3), (.7, q, TOP-.3), .05, DEEP, 4)
    for i in range(8):
        y = -12.6+i*3.6
        m.box(W-.05, y, UNDER-.2, .14, .14, .2, DEEP, bottom=False)
        m.box(W-.05, y, UNDER-.23, .11, .11, .03, LAMP)
    for y in (-7.0, -3.4, 3.6, 7.2):
        m.box(E-.35, y, UNDER-.2, .14, .14, .2, DEEP, bottom=False)
        m.box(E-.35, y, UNDER-.23, .11, .11, .03, LAMP)
