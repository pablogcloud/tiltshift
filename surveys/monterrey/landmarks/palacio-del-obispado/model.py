"""Palacio del Obispado · Monterrey, Nuevo León. Terrain study for city integration."""
from math import cos, pi, sin

from art import ashlar, circle, glass, metal, rectangle, warm


PLACE = dict(
    name='Palacio del Obispado',
    at=[-100.34235788, 25.67339435],
    angle=45,
    group='building',
    view=[-0.32, -3.01, 4.58, 19.78, 54, -14],
    detail=52,
    replace=[[[-15.42, -13.99], [-5.13, -13.99], [-5.13, -17.95], [5.13, -17.95], [5.13, -13.99],
      [15.42, -13.99], [15.42, 19.38], [-15.42, 19.38]]],
)


# Elevations are relative to the surveyed ground under the center, on a hill.
# The upper patio and vestibule are level. The lower loggia opens downhill.
BASE = -2.62
FLOOR = 3.44
CHAPEL_Y = -12.23
LIME = "f5e9cb"
TRIM = "fff2d0"
OCHRE = ashlar("d7a45e")
CANE = "dbae68"
HONEY = "ebc98a"
GOLD = "f4dcac"
BROWN = "83583b"
COPING = "ba894f"
RED = "ad5741"
ROOF = "d4bea0"
STONE = ashlar("a59a87")
STAIR = "d7c8b4"
PATIO = ashlar("b5a083")
WOOD = "563e34"
DOOR = "6a442e"
SHADE = "342e2b"
LEAD = metal("56493d")
GLASS = glass("45403e")
LAMP = warm("956b38")


def arch(w, s, radius, spring, height, wall, trim, thickness=.38):
    """Through arch, shaded soffit and an applied narrow edge."""
    m = w.model
    n = 10 if m.detail else 5
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n

        def p(t, out, r=radius):
            return w.pt(s+r*cos(t), spring+r*sin(t), out)

        def q(t, out):
            return w.pt(s+radius*cos(t), height, out)

        m.quad(p(b, 0), p(a, 0), q(a, 0), q(b, 0), wall)
        m.quad(p(a, -thickness), p(b, -thickness),
               q(b, -thickness), q(a, -thickness), wall)
        m.quad(p(a, 0), p(b, 0), p(b, -thickness), p(a, -thickness), ROOF)
        if m.detail:
            m.quad(p(a, .028), p(a, .028, radius+.095),
                   p(b, .028, radius+.095), p(b, .028), trim)


def window(w, s, z, width, height, lit=False, trim=TRIM):
    w.panel(s, z, width, height, LAMP if lit else GLASS, .078)
    if w.model.detail:
        w.panel(s, z-.07, width+.17, height+.18, WOOD, .045)
        w.box(s, z-.16, width+.34, .29, .13, trim, .082)
        w.panel(s, z, .06, height, WOOD, .117)
        w.panel(s, z+.58*height, width, .074, WOOD, .12)


def court(m):
    """Trabeated room roofs surround a smaller open, arcaded court."""
    # The opening is inset in the northern half of the square block.
    lower = rectangle(0, 4, 8.22, 8.22)
    edge = rectangle(0, 4, 16.18, 16.18)
    m.box(0, 4, BASE, 16.18, 16.18, FLOOR-BASE, LIME, top=PATIO, bottom=False)
    m.cap(edge, 7.68, ROOF, holes=[lower])
    m.sides(edge, 7.42, edge, 7.68, LIME)
    for w in m.walls(edge):
        w.panel(8.09, FLOOR, 16.18, 7.47-FLOOR, LIME, -.012)
        for t in (3.98, 8.09, 12.2):
            w.panel(t, FLOOR, 1.24, 2.55, WOOD, -.051)
    for i, w in enumerate(m.walls(lower)):
        # Reverse the wall so trim and soffits face the court.
        w = m.wall(w.b, w.a)
        pitch = w.length/3
        w.box(w.length/2, 7.4, w.length+.29, .32, .53, LIME, -.11)
        w.box(w.length/2, 7.91, w.length+.37, .41, .097, COPING, -.12)
        for j in range(3):
            x, y = w.xy(j*pitch, -.12)
            m.column(x, y, FLOOR, .195, 2.15, LIME, 8 if m.detail else 5)
            if m.detail:
                m.column(x, y, FLOOR, .31, .17, RED, 8)
                m.column(x, y, FLOOR+1.81, .21, .21, TRIM, 8, upper=.35)
                m.box(x, y, FLOOR+2.02, .65, .62, .16, RED)
            w.box(j*pitch, 5.58, .35, .49, 1.82, LIME, -.22)
            arch(w, (j+.5)*pitch, (pitch-.35)/2, 5.58, 7.4, LIME, TRIM)
        if i%2==0:
            m.light(*w.pt(4.1, 4.17, .45), 6.1, "ffc981")


def rooms(m):
    # Flat perimeter roofs and the lower, inner gallery roof form two rings.
    for x in (-11.76, 11.76):
        m.box(x, 4.41, BASE, 7.34, 30.13, 8.45-BASE, LIME, top=False, bottom=False)
    m.box(0, 15.785, BASE, 16.18, 7.39, 8.45-BASE, LIME, top=False, bottom=False)
    m.box(0, -7.37, BASE, 16.18, 6.56, 8.45-BASE, LIME, top=False, bottom=False)
    perimeter = rectangle(0, 4.41, 30.86, 30.13)
    m.cap(perimeter, 8.45, ROOF, holes=[rectangle(0, 4, 16.18, 16.18)])
    for i, w in enumerate(m.walls(perimeter)):
        half = w.length/2
        w.box(half, 8.45, w.length, .31, .31, LIME, -.15)
        if m.detail:
            w.box(half, 8.76, w.length+.13, .41, .07, TRIM, -.13)
        for j in range(6):
            # Square stepped merlons punctuate the parapet.
            u = .24+j*(w.length-.48)/5
            if i==0 and 9<u<21:
                continue
            if j==5 and i!=0:
                continue
            w.box(u, 8.63, .42, .47, .98, CANE, -.19)
            if m.detail:
                for z in (9.1, 9.32, 9.54):
                    w.box(u, z, .54, .56, .091, HONEY, -.19)
                w.box(u, 9.68, .64, .62, .11, COPING, -.19)
        if i==0:
            continue
        # The northwest wall is lower above ground than the downhill end.
        w.box(half, BASE, w.length+.09, .19, 3.11, STONE, .01)
        bays = (4.7, 9.86, 14.32, 17.13, 23.5, 28.05) if i in (1, 3) else (3.7, 10.4, 20.4, 27.1)
        for j, u in enumerate(bays):
            s = w.length-u if i==3 else u
            window(w, s, 4.56, 1.18, 1.84, j==1 and i!=2)
        if i==2:
            w.box(half, 1.3, 2.9, .57, 4.43, OCHRE, .08)
            w.panel(half, 1.65, 2.21, 3.46, DOOR, .43)
            w.box(half, 5.72, 3.27, .74, .2, HONEY, .15)
            m.light(*w.pt(half, 3.2, 1.51), 8.13, "ffd095")


def galleries(m):
    """Paired four-bay loggias, with a timber gallery above them."""
    for sign in (-1, 1):
        left = -15.43 if sign<0 else 5.14
        right = left+10.29
        mid = (left+right)/2
        front = -14.03
        w = m.wall((left, front), (right, front))
        m.box(mid, -12.33, BASE, 10.29, 3.4, 2.24, STONE, top=PATIO, bottom=False)
        for j in (1, 3):
            s = j*w.length/4
            w.panel(s, -.38, 1.1, 2.13, DOOR, -3.31)
            w.panel(s, FLOOR, 1.09, 2.2, SHADE, -3.31)
            if m.detail:
                w.panel(s, FLOOR+.19, .84, 1.83, DOOR, -3.27)
        # The shallow arches along the outer ends turn through ninety degrees.
        x = sign*15.43
        a, b = [(x, front+.06), (x, -10.64)]
        side = m.wall(a, b) if sign>0 else m.wall(b, a)
        for v, count in ((w, 4), (side, 1)):
            step = (v.length-.32)/count
            for j in range(count+1):
                s = .16+j*step
                v.box(s, -.41, .34, .41, 3.59, LIME, -.2)
                if m.detail:
                    v.box(s, -.39, .41, .49, .26, RED, -.18)
                if j<count:
                    arch(v, s+step/2, (step-.34)/2, 1.57, 3.18, LIME, RED, .41)
                cx, cy = v.xy(s, -.14)
                m.column(cx, cy, FLOOR, .114, 3.29, TRIM, 8 if m.detail else 5)
                if m.detail:
                    # Alternating paint on the gallery posts and corner blocks.
                    for q in range(4):
                        m.column(cx, cy, FLOOR+1.11+.51*q, .13, .14, RED, 8)
                    m.box(cx, cy, 6.31, .27, .32, .28, WOOD)
                    m.box(cx, cy, 6.59, .53, .46, .14, WOOD)
            v.box(v.length/2, FLOOR+.81, v.length, .09, .091, WOOD, -.12)
            v.box(v.length/2, FLOOR+.075, v.length, .12, .09, WOOD, -.12)
            if m.detail:
                n = 9*count
                for j in range(n):
                    v.box((j+.5)*v.length/n, FLOOR+.15, .043, .06, .68, LEAD, -.12)
            else:
                v.panel(v.length/2, FLOOR+.13, v.length, .65, WOOD, -.12)
        m.box(mid, -12.34, 3.18, 10.47, 3.55, .26, RED, top=WOOD)
        m.box(mid, -12.61, 6.73, 10.99, 4.05, .18, WOOD)
        m.box(mid, -12.61, 6.91, 11.09, 4.17, .14, RED, top="794e40")
        if m.detail:
            for j in range(16):
                m.box(left+.66*j, -12.58, 6.59, .11, 3.89, .17, WOOD)
        m.light(mid, -13.37, 1.12, 7.72, "ffcb88")
        m.light(mid, -12.06, 5.24, 6.96, "ffd598")


def stair(m):
    # The front terrace is 1.2 m below the central terrain datum.
    # Uniform 208.5 mm rises straddle zero without auto-seating the middle tread.
    z0 = -1.3555
    dy = 7.96
    end = -18.12
    count = 23 if m.detail else 8
    for j in range(count):
        start = end-dy+j*dy/count
        finish = start+dy/count
        high = z0+(FLOOR-z0)*(j+1)/count
        low = high-(FLOOR-z0)/count if j else BASE
        m.quad((-3.42, start, low), (3.42, start, low),
               (3.42, start, high), (-3.42, start, high), STONE)
        m.quad((-3.42, start, high), (3.42, start, high),
               (3.42, finish, high), (-3.42, finish, high), STAIR)
    m.box(0, -17.9, BASE, 7.48, .72, FLOOR-BASE, OCHRE, top=STAIR, bottom=False)
    for side in (-1, 1):
        x = side*3.52
        a, b = (x, end-dy, z0+.73), (x, end, FLOOR+.83)
        for k in (-1, 1):
            xx = x+.23*k
            m.quad((xx, a[1], BASE), (xx, b[1], BASE), (xx, b[1], b[2]), (xx, a[1], a[2]), HONEY)
        m.beam(a, b, .36, TRIM, n=4)
        m.box(x, end-dy, BASE, .67, .73, z0+1.05-BASE, CANE, top=TRIM)
        m.box(x, end, BASE, .66, .61, FLOOR+.98-BASE, HONEY, top=TRIM)


def ogee(w):
    """A pair of reverse curves meets above the timber portal."""
    m = w.model
    center = w.length/2
    spring = 5.68
    profile = [(1.22, 0), (1.17, .24), (1.06, .43), (.88, .59), (.63, .69),
               (.37, .74), (.19, .83), (.08, .97), (0, 1.19)]
    w.panel(center, FLOOR, 2.44, spring-FLOOR+.01, SHADE, .36)
    for sign in (-1, 1):
        w.panel(center+sign*.49, FLOOR, .95, 2.11, DOOR, .41)
        if m.detail:
            for i in (0, 1):
                w.panel(center+sign*.49, FLOOR+.17+i*.93, .7, .75, WOOD, .43)
        w.box(center+sign*1.32, FLOOR, .27, .35, spring-FLOOR, GOLD, .31)
        for (x0, z0), (x1, z1) in zip(profile, profile[1:]):
            a, b = center+sign*x0, center+sign*x1
            p, q = w.pt(a, spring+z0, .36), w.pt(b, spring+z1, .36)
            m.tri(w.pt(center, spring, .36), p, q, SHADE)
            m.beam(p, q, .159, GOLD, 5)
    w.box(center, 7.06, 3.17, .4, .19, GOLD, .23)


def chapel(m):
    m.box(0, CHAPEL_Y, BASE, 10.28, 11.35, 12.53-BASE, OCHRE,
          top=COPING, bottom=False)
    # Broad stepped base framing the four ornate pairs of uprights.
    w = m.wall((-5.14, -17.905), (5.14, -17.905))
    w.box(5.14, FLOOR, 9.93, .17, 5.04, HONEY, .08)
    ogee(w)
    for side in (-1, 1):
        s = 5.14+3.03*side
        w.arch(s, 4.85, .78, 1.37, COPING, .19, 7)
        w.arch(s, 5.02, .56, 1.04, BROWN, .22, 6)
        w.box(s, 4.69, 1.21, .49, .16, GOLD, .27)
        for u in (1.94, 3.94, 4.88):
            t = 5.14+side*u
            height = 8.57 if u<4.5 else 12.83
            w.box(t, FLOOR, .48, .42, height-FLOOR, CANE, .36)
            w.box(t, FLOOR, .71, .64, .63, GOLD, .34)
            w.box(t, height-.42, .74, .63, .42, HONEY, .34)
            if m.detail:
                w.box(t, FLOOR+.63, .19, .31, height-FLOOR-1.05, GOLD, .49)
                for j in range(7 if u<4.5 else 13):
                    w.box(t, 4.13+.66*j, .42, .49, .14, HONEY, .47)
        x = side*3.83
        # Low twin bell niches either side of the drum.
        m.box(x, -16.98, 11.71, 2.31, 2.14, 2.69, OCHRE, bottom=False)
        for v in m.walls(rectangle(x, -16.98, 2.31, 2.14))[:3]:
            if abs(v.sn)>.5 and side*v.sn<0:
                continue
            v.arch(v.length/2, 12.09, .77, 1.73, SHADE, .036, 6)
            if m.detail:
                for u in (.26, v.length-.26):
                    v.box(u, 12.0, .29, .26, 1.89, HONEY, .08)
                v.box(v.length/2, 13.81, v.length+.16, .39, .2, GOLD, .08)
        m.box(x, -16.98, 14.12, 2.51, 2.31, .33, HONEY, top=COPING)
        m.dome(x, -16.98, 14.45, .95, .54, GOLD, 10 if m.detail else 6, 3)
        m.light(x, -19.36, 4.82, 8.26, "ffc170")
        m.light(x, -18.74, 11.23, 6.93, "ffcf80")
    for z, h, width, tint in ((8.14, .34, 8.55, COPING), (8.48, .21, 8.94, GOLD),
                              (8.69, .59, 8.66, HONEY), (9.28, .31, 9.31, GOLD)):
        w.box(5.14, z, width, .76, h, tint, .26)
    # Inverted shoulders rising to the middle niche.
    for sign in (-1, 1):
        points = [(0, 12.47), (.81, 12.19), (1.21, 11.83), (1.47, 11.27),
                  (1.78, 10.81), (2.33, 10.55), (2.85, 10.52), (3.17, 10.85)]
        for (x0, z0), (x1, z1) in zip(points, points[1:]):
            a, b = 5.14+x0*sign, 5.14+x1*sign
            p, q = w.pt(a, z0, .58), w.pt(b, z1, .58)
            m.quad(w.pt(a, 9.55, .58), w.pt(b, 9.55, .58), q, p, HONEY)
            m.beam(p, q, .124, GOLD, 5)
    w.arch(5.14, 9.96, 1.04, 1.55, BROWN, .68, 9)
    w.box(5.14, 9.86, 1.48, .67, .19, GOLD, .49)


def drum(m):
    phase = pi/8
    y = CHAPEL_Y
    ring = circle(0, y, 5.41, 8, phase)
    m.column(0, y, 12.38, 5.41, 3.91, CANE, 8, phase=phase)
    for i, w in enumerate(m.walls(ring)):
        c = w.length/2
        window(w, c, 13.11, 1.48, 2.41, i in (0, 4), HONEY)
        for u in (c-1.36, c+1.36):
            w.box(u, 12.44, .33, .36, 3.66, GOLD, .078)
            if m.detail:
                w.box(u, 15.79, .57, .48, .26, COPING, .13)
                w.box(u, 12.61, .56, .48, .26, HONEY, .13)
        if m.detail:
            w.box(c, 15.66, 2.07, .52, .17, BROWN, .17)
        if i%2==1:
            m.light(*w.pt(c, 15.2, 1.21), 6.61, "ffdca0")
    for z, r, h, tint in ((16.06, 5.61, .29, COPING), (16.35, 5.81, .23, GOLD),
                          (16.58, 5.9, .18, BROWN)):
        m.column(0, y, z, r, h, tint, 8, phase=phase)
    # Eight gores defined by the octagon, rounded between masonry ribs.
    n, bands = (5, 7) if m.detail else (2, 4)
    for k in range(8):
        def shell(i, j):
            a = phase+(k+j/n)*pi/4
            t = 1.418*i/bands
            radius = 5.48*cos(t)*(1-.039*sin(pi*j/n))
            return radius*cos(a), y+radius*sin(a), 16.76+3.34*sin(t)

        for i in range(bands):
            for j in range(n):
                m.quad(shell(i, j), shell(i, j+1), shell(i+1, j+1), shell(i+1, j), LIME)
            m.beam(shell(i, 0), shell(i+1, 0), .111, COPING, 4)
    m.column(0, y, 20.02, .96, .21, CANE, 8, phase=phase)
    m.column(0, y, 20.23, .73, .81, BROWN, 8, phase=phase)
    for w in m.walls(circle(0, y, .73, 8, phase)):
        w.panel(w.length/2, 20.27, .27, .69, SHADE, .044)
    m.column(0, y, 21.04, .96, .19, HONEY, 8)
    m.dome(0, y, 21.23, .81, .46, TRIM, 12 if m.detail else 6, 3)
    m.box(0, y, 21.66, .087, .11, 1.13, LEAD)
    m.box(0, y, 22.26, .67, .12, .092, LEAD)


def build(m):
    rooms(m)
    court(m)
    galleries(m)
    chapel(m)
    drum(m)
    stair(m)
