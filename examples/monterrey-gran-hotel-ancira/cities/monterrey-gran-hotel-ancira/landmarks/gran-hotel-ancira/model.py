"""Gran Hotel Ancira · Monterrey, Nuevo León."""
from math import cos, pi, sin, sqrt

from art import ashlar, glass, lit_stone, metal, rectangle, warm


PLACE = dict(
    name='Gran Hotel Ancira',
    at=[-100.31269436, 25.66600196],
    angle=-10.6,
    group='building',
    view=[4.3, 0.1, 5.7, 19.055, 59.0, -126.0],
    detail=123,
    replace=[[[-40.0, -22.5], [34.7, -22.5], [40.0, -17.2], [40.0, 20], [38.3, 24.1], [34.2, 25.8],
      [-21.25, 25.8], [-21.25, -0.55], [-40, -0.55]]],
    lot={'ground': [[-40.7, -23.4], [35.1, -23.25], [40.8, -17.5], [40.8, 20.6], [39.2, 24.6],
                [35.4, 26.55], [-22.0, 26.55], [-22.0, 0.25], [-40.7, 0.25]],
     'surface': 'plaza'},
)


CANTERA = ashlar("cfb694")
PILASTER = "e4cca8"
LEDGE = "f4dfbd"
JOINT = "966f55"
RECESS = "8a705f"
SASH = "f0e5d0"
TINT = glass("435061")
LIGHT = warm("c39565")
RAIL = metal("706355")
RED = "9f2d39"
SLATE = metal("5e5151")
FLASH = "85746c"
DECK = "b8a693"
CROWN = lit_stone("e5cb9d")
BEAD = lit_stone("f4ddb1")


def corner(angle, d=0):
    a = pi*angle/180
    return (34.2+(5.8+d)*cos(a), 20+(5.8+d)*sin(a))


def outline(m, d=0, lobby=False):
    """Hidalgo curves into Escobedo. The opposite corner is cut flat."""
    n = 12 if m.detail else 4
    bend = [corner(i*90/n, -2.13 if lobby else d) for i in range(n+1)]
    if lobby:
        bend = [(40, 15.9), (37.87, 15.9)]+bend+[(30.1, 23.67), (30.1, 25.8)]
    q = (sqrt(2)-1)*d
    return [(-40-d, -22.5-d), (34.7+q, -22.5-d), (40+d, -17.2-q)]+bend+[
        (-21.25-d, 25.8+d), (-21.25-d, -.55+d), (-40-d, -.55+d)]


def shell(m):
    foot = outline(m, lobby=True)
    rim = outline(m)
    court = rectangle(16, 1.6, 20, 17)[::-1]
    m.sides(foot, 0, foot, 4.25, CANTERA)
    m.cap(rim, 4.25, RECESS)
    m.sides(rim, 4.25, rim, 20.13, CANTERA)
    m.sides(court, 14.23, court, 23.64, RECESS)
    m.cap(court[::-1], 14.23, DECK)
    for z, depth, height, shade in [(4.25, .36, .47, PILASTER), (9.41, .09, .16, PILASTER),
                                    (17.27, .32, .36, LEDGE), (19.94, .4, .27, PILASTER)]:
        if not m.detail and z==9.41:
            continue
        outer = outline(m, depth)
        m.sides(rim, z, outer, z+height*.55, shade)
        m.sides(outer, z+height*.55, outer, z+height, CROWN if z>16 else shade)
        m.sides(outer, z+height, rim, z+height+.06, LEDGE)
    eaves, ridge = outline(m, .12), outline(m, -1.2)
    m.sides(eaves, 20.22, ridge, 23.64, SLATE)
    m.cap(ridge, 23.64, DECK, [court])
    m.sides(ridge, 23.64, ridge, 23.98, FLASH)
    reveal = outline(m, -1.53)
    m.sides(ridge, 23.98, reveal, 23.98, LEDGE)
    m.sides(reveal, 23.98, reveal, 23.64, FLASH)
    if m.detail:
        for w in m.walls(court):
            w.box(w.length/2, 23.62, w.length+.3, .35, .46, FLASH, top=PILASTER)
            for i in range(5):
                for z in (15.05, 18.29, 21.42):
                    w.panel((i+.5)*w.length/5, z, 1.6, 1.74, TINT)
    # Covered atrium, with a shallow glazed top above the lobby.
    skylight = rectangle(16, 1.6, 17.3, 13.8)
    cap = rectangle(16, 1.6, 15.5, 12)
    m.prism(skylight, 14.23, 14.91, FLASH, glass("95a6ab"), roof=cap)
    if m.detail:
        for i in range(9):
            m.box(9.2+1.7*i, 1.6, 14.915, .085, 12, .08, SASH)
        for j in range(5):
            m.box(16, -2.8+2.2*j, 14.932, 15.6, .09, .09, FLASH)
    if m.detail:
        for x, y in ((-17, 18), (-14.5, 18), (-12, 18), (-11.2, -18.3), (-13.7, -18.3)):
            m.box(x, y, 23.6, 2.23, 3.29, .84, FLASH, top=SASH)
            for shift in (-.68, .68):
                m.column(x, y+shift, 24.44, .58, .08, RAIL, 10)
    # The two high returns at the west edge of the court are distinct.
    for x, y, w, d, ht in [(-4.9, 6.4, 6.7, 9, 29.77), (-1.75, -6.1, 5.05, 5.4, 28.51),
                            (-7.2, .4, 9.8, 12, 25.1), (-25.2, -12, 7.8, 4.6, 24.83)]:
        m.box(x, y, 23.59, w, d, ht-23.59, PILASTER, top=FLASH)
        m.box(x, y, ht, w+.26, d+.26, .26, LEDGE)
        if m.detail:
            for i in (-1, 1):
                m.box(x+i*w*.21, y, ht+.26, w*.32, d*.61, .24, FLASH, top=RAIL)
                m.box(x+i*w*.21, y-d*.5, ht-.93, w*.35, .16, .54, RAIL)


def shade(w, s, width, z=4.03, depth=1.04):
    m = w.model
    n = 5 if m.detail else 1
    for k in range(n):
        a, b = k*pi/(2*n), (k+1)*pi/(2*n)
        def pt(offset, t):
            return w.pt(s+offset*width/2, z-.86*(1-cos(t)), .07+depth*sin(t))
        m.quad(pt(-1, b), pt(1, b), pt(1, a), pt(-1, a), RED)
    w.panel(s, z-1.02, width, .16, RED, out=.07+depth)


def dormer(w, s, lit):
    m = w.model
    # Stone dormer face projects from the steep zinc apron.
    w.panel(s, 20.23, 1.82, 2.36, PILASTER, out=.18)
    w.panel(s, 20.31, 1.25, 1.96, LIGHT if lit else TINT, out=.21)
    if m.detail:
        w.box(s, 22.55, 2.13, 1.42, .22, BEAD, out=-.29)
        for i in (-1, 1):
            a = s+.9*i
            m.tri(w.pt(a, 20.27, .16), w.pt(a, 22.55, -.86), w.pt(a, 22.55, .17), FLASH)
        m.tri(w.pt(s-1.08, 22.76, .29), w.pt(s+1.08, 22.76, .29), w.pt(s, 23.06, .29), PILASTER)
        w.panel(s, 20.32, .09, 1.95, SASH, out=.235)


def bay(w, s, i, street, width):
    m = w.model
    hero = (street==1 or street==2 and i in (0, 10) or street==3 and i in (0, 14))
    if m.detail:
        w.panel(s, 4.96, width-.23, 12.3, PILASTER, out=.057)
    if street==1:
        w.panel(s, .55, 3, 3.4, RECESS)
    elif street==3 and i<1 or street==2 and i>=10:
        pass  # Open loggia behind columns.
    elif street==0 and i in (13, 14, 15):
        w.panel(s, .075, width-.07, 3.85, RECESS)
        if m.detail:
            w.panel(s, .12, width-.46, 3.17, LIGHT if i==14 else TINT, out=.08)
    else:
        w.panel(s, .37, 2.36, 3.44, LIGHT if i%9==6 else TINT, out=.09)
        if street==2 or street==0 and i in (3, 10, 18):
            shade(w, s, min(width-.11, 3.07))
        if m.detail:
            w.panel(s, .37, .12, 3.44, SASH, out=.14)
            w.panel(s, 2.62, 2.36, .13, SASH, out=.15)
    for j, (z, h) in enumerate([(5.53, 3.12), (10.04, 2.71), (13.89, 2.63), (17.93, 1.67)]):
        tint = LIGHT if (i*5+j*7+3*street)%15 in (0, 2) else TINT
        span = 1.45 if j!=3 else 1.24
        if hero and j==0:
            w.arch(s, z-.05, 2.52, h+.23, LEDGE, out=.16, n=8)
            w.arch(s, z, 2.18, h, tint, out=.18, n=8)
        else:
            if m.detail:
                w.panel(s, z-.09, span+.28, h+.25, JOINT, out=.09)
            w.panel(s, z, span, h, tint, out=.13)
        if not m.detail:
            continue
        if j<3:
            w.panel(s, z+.1, .11, h-.18, SASH, out=.215)
            w.panel(s, z+h-.63, span, .105, SASH, out=.22)
            w.box(s, z-.11, span+.48, .41, .145, LEDGE, out=.24)
            w.panel(s, z+.42, span+.42, .095, RAIL, out=.46)
            for u in (-1, 0, 1):
                w.panel(s+u*.72, z, .091, .43, SASH, out=.453)
        if hero:
            for u in (-1, 1):
                w.panel(s+u*(width*.5-.16), z-.17, .24, h+.31, LEDGE, out=.19)
    if m.detail:
        for i0 in (-1, 1):
            w.box(s+i0*.65, 16.94, .24, .59, .38, LEDGE, .27)
        if hero:
            w.box(s, 19.69, width+.15, .63, .33, BEAD, .18)
            for i0 in range(-4, 5):
                w.box(s+i0*.35, 20.35-.06*i0*i0, .37, .51, .24, PILASTER, out=.23)
    if i%5!=3 or hero:
        dormer(w, s, (i+street)%3!=2)


def street_fronts(m):
    walls = [((-40, -22.5), (34.7, -22.5), 21),
             ((34.7, -22.5), (40, -17.2), 1),
             ((40, -17.2), (40, 20), 11),
             ((34.2, 25.8), (-21.25, 25.8), 15)]
    for street, (a, b, n) in enumerate(walls):
        w = m.wall(a, b)
        width = w.length/n
        for i in range(n):
            s = (i+.5)*width
            bay(w, s, i, street, width)
            if m.detail and (i%4==1 or street in (2, 3) and i in (1, n-1)):
                w.box(i*width, 4.67, .38, .42, 12.67, PILASTER, out=.19)
                w.box(i*width, 16.85, .74, .58, .44, LEDGE, out=.22)
            if i%5==1 or street==1:
                m.light(*w.pt(s, 18.05, .94), 5.11, "ffd890")
        if street==0:
            s = 14.5*width
            shade(w, s, width*3, 4.18, 1.42)
            for i in (-1, 1):
                m.column(*w.xy(s+1.43*i*width, .58), 0, .17, 3.93, PILASTER, 8)
            m.light(*w.pt(s, 2.6, 1.38), 8.69, "ffc16c")
        if street in (2, 3):
            s = width*.5 if street==3 else w.length-width*.5
            w.box(s, 4.32, width+.36, 1.09, .41, PILASTER, out=.45)
            w.box(s, 5.45, width+.36, .31, .19, LEDGE, out=.87)
            for i in range(7):
                u = s+(i-3)*width/6
                w.panel(u, 4.73, .15, .76, PILASTER, out=.9)
    # Plain inner elevations of the later, taller western block.
    ends = [((-21.25, 25.8), (-21.25, -.55), 7),
            ((-21.25, -.55), (-40, -.55), 5), ((-40, -.55), (-40, -22.5), 5)]
    for a, b, n in ends:
        w = m.wall(a, b)
        for z in (10.1, 14.0, 18.0):
            w.row(n, z, 1.79, 1.31, TINT, margin=1)
        if m.detail:
            w.row(n, 6, 1.87, 1.39, TINT, margin=1)


def crescent(m, start, end, z, h, d, tint, n):
    def pt(k, height):
        return (*corner(start+(end-start)*k/n, d), height)
    for k in range(n):
        m.quad(pt(k, z), pt(k+1, z), pt(k+1, z+h), pt(k, z+h), tint)


def plaza(m):
    n = 12 if m.detail else 4
    # A recessed entrance wraps round the Plaza Hidalgo corner.
    for k in range(3):
        crescent(m, 30*k+3, 30*k+27, .11, 3.68, -1.89, LIGHT if k==1 else TINT, 3)
    for x, y in [(39.8, 16.41), (30.6, 25.6)]+[corner(a, -.29) for a in (8, 82)]:
        m.column(x, y, 0, .35, .47, PILASTER, 8)
        m.column(x, y, .47, .28, 3.4, LEDGE, 10, upper=.235)
        m.column(x, y, 3.87, .39, .38, SASH, 8)
    crescent(m, 0, 90, 4.26, .49, 1, PILASTER, n)
    crescent(m, 0, 90, 5.44, .21, 1, LEDGE, n)
    m.cap([corner(90*i/n, 1) for i in range(n+1)]+[corner(90*i/n, -.01) for i in range(n, -1, -1)], 4.75, LEDGE)
    if m.detail:
        for a in range(0, 91, 5):
            m.column(*corner(a, .85), 4.72, .1 if a%30 else .19, .74, PILASTER, 6)
    # Oriel and upper cornice centre on the tangent, independent of both streets.
    w = m.wall(corner(13, 1.1), corner(77, 1.1))
    c = w.length/2
    w.arch(c, 5.6, 4.46, 3.63, LEDGE, out=.2, n=12)
    w.arch(c, 5.68, 4.06, 3.29, LIGHT, out=.25, n=12)
    if m.detail:
        for i in (-1, 0, 1):
            w.panel(c+.96*i, 5.7, .11, 2.1, SASH, out=.31)
        w.panel(c, 7.77, 3.64, .12, SASH, out=.33)
        for i in (1, 2, 3, 4, 5):
            a = i*pi/6
            m.beam(w.pt(c, 7.77, .32), w.pt(c+1.8*cos(a), 7.77+1.08*sin(a), .32), .045, SASH, n=4)
    for level, z in enumerate([10.02, 13.92, 17.78]):
        for i in (-1, 0, 1):
            w.panel(c+1.28*i, z, 1.15, 2.32 if level<2 else 1.86, SASH, out=.19)
            w.panel(c+1.28*i, z+.12, .94, 2.08 if level<2 else 1.66, LIGHT if level==2 else TINT, out=.23)
        w.box(c, z-.28, 4.33, .91, .26, PILASTER, out=.39)
        if m.detail and level<2:
            w.panel(c, z+.61, 4.29, .081, RAIL, out=.88)
            for i in range(-6, 7):
                w.panel(c+.34*i, z-.02, .074, .64, SASH, out=.89)
    for a in (6, 84):
        u = m.wall(corner(a-6, .11), corner(a+6, .11))
        for h in (10.91, 14.97, 18.69):
            for i in range(n):
                def at(j):
                    return u.pt(u.length/2+.37*cos(2*pi*j/n), h+.52*sin(2*pi*j/n), .05)
                m.tri(at(i), at(i+1), u.pt(u.length/2, h, .05), RECESS)
        m.light(*u.pt(u.length/2, 7.12, 1), 6.08, "ffcb82")
    # The stone crest rises through the mansard. Omit the lettering and portrait.
    w.arch(c, 19.94, 6.74, 6.64, JOINT, out=.3, n=n)
    w.arch(c, 20.14, 6.36, 6.19, CROWN, out=.34, n=n)
    if m.detail:
        w.arch(c, 20.33, 5.54, 5.62, CANTERA, out=.37, n=n)
        # Abstract cartouche with paired stone festoons and radial voussoirs.
        w.arch(c, 22.4, 1.73, 3.0, LEDGE, out=.48, n=10)
        w.arch(c, 22.66, 1.29, 2.31, PILASTER, out=.52, n=10)
        w.box(c, 22.03, 1.24, .64, .31, BEAD, out=.45)
        w.box(c, 25.22, 1.49, .61, .32, LEDGE, out=.48)
        for sign in (-1, 1):
            w.box(c+sign*2.58, 20.27, .27, .59, 3.62, LEDGE, out=.42)
            w.box(c+sign*2.53, 23.85, .52, .73, .36, BEAD, out=.42)
            for i in range(7):
                u = .66+.31*i
                z = 22.62+(u-1.44)**2*.77
                w.box(c+sign*u, z, .31, .46, .31, LEDGE, out=.47)
        for j in range(17):
            a = (j+.5)*pi/17
            w.box(c+3.02*cos(a), 23.21+3.05*sin(a), .25, .49, .22, BEAD, out=.43)
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        def p(t, d):
            return w.pt(c-3.37*cos(t), 23.21+3.37*sin(t), d)
        m.quad(p(a, .31), p(b, .31), p(b, -2.49), p(a, -2.49), PILASTER)
        m.tri(p(a, -2.49), p(b, -2.49), w.pt(c, 23.21, -2.49), RECESS)
    m.light(*w.pt(c, 3.35, 1), 8.08, "ffd898")
    m.light(*w.pt(c, 22.9, 1.58), 8.78, "ffcd7a")


def build(m):
    shell(m)
    street_fronts(m)
    plaza(m)
