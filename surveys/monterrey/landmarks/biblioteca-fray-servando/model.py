"""Biblioteca Central del Estado Fray Servando Teresa de Mier · Monterrey, Nuevo León. Terrain study for city integration."""
from math import pi, sqrt

from art import glass, metal, rectangle, warm, washed


PLACE = dict(
    name='Biblioteca Central del Estado Fray Servando Teresa de Mier',
    at=[-100.308840232, 25.669971883],
    angle=-10,
    group='building',
    view=[-5.44, 0.87, 14.34, 19.05, 61, 126],
    detail=75,
    replace=[[[-30.78, -16.3], [-25.88, -16.3], [-25.88, -17.31], [-9.5, -17.31], [-9.5, -18.4],
      [15.55, -18.4], [15.55, 16.9], [8.81, 16.9], [8.81, 20.13], [-20.3, 20.13],
      [-20.3, 17.54], [-25.88, 17.54], [-25.88, 15.2], [-30.78, 15.2]]],
)


# Biblioteca Central and the state offices. The entrance is on a raised
# public deck. The two bars of offices turn diagonally away from the podium.
FLOOR = 4.02
ROOF = 12.73
AGGREGATE = 'd3cabb'
BLADE = 'e7dfd0'
SHADE = 'a59d91'
JOINT = 'aba092'
COPING = 'eee9df'
CROWN = 'd2cabb'
LIMESTONE = 'dddcd6'
TRAVERTINE = 'c6c3ba'
STONE = 'd9d3c7'
SOAP = 'a8a398'
SLATE = '827c74'
METAL = metal('695f53')
RECESS = '403d3d'
BLACK = '272829'
GLASS = glass('465158')
BRONZE = glass('534c46')
GLOW = warm('d5ae75')
ANGLE = pi/4
ROOT = sqrt(.5)


def slab(m, x0, x1, y0, y1, z0, z1, face, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, face, top=cap)


def xy(u, v):
    return (u-v)*ROOT, (u+v)*ROOT


def diag(m, u0, u1, v0, v1, z0, z1, face, roof=None):
    m.box(*xy((u0+u1)/2, (v0+v1)/2), z0, u1-u0, v1-v0,
          z1-z0, face, angle=ANGLE, top=roof)


def slots(m, front):
    # Broad, deeply recessed glazing. Shadow lips on each face give the
    # blade walls and horizontal slots a different scale from the seam lines.
    if front:
        n, z0, top, a, b, inner, face = 7, 15.713, 44.11, -11.814, 12.6, 7.13, 8.19
    else:
        n, z0, top, a, b, inner, face = 5, 15.462, 36.257, -10.12, 10.416, -7.037, -8.136
    sign = 1 if front else -1
    y0, y1 = sorted((inner, face))
    z = ROOF
    for j in range(n):
        sill = z0 + 3.792*j
        lintel = sill+1.472
        diag(m, a, b, y0, y1, z, sill, BLADE if front else AGGREGATE, SHADE)
        v = inner+sign*.021
        left, right = ((b, v), (a, v)) if front else ((a, v), (b, v))
        w = m.wall(xy(*left), xy(*right))
        w.panel(w.length/2, sill, w.length, 1.472, GLASS if front else BRONZE)
        if m.detail:
            piers = 17 if front else 14
            span = w.length/piers
            for i in range(piers):
                pos = (i+.5)*span
                if (i+j*3) % 9 in (0, 3):
                    color = GLOW if (j*7+i) % 3 == 1 else '495056'
                    w.panel(pos, sill+.123, span-.115, 1.147, color, .056)
                w.box(pos-span/2, sill, .064, .119, 1.467, METAL, .099)
            w.box(w.length/2, lintel-.145, w.length, .101, .087, BLACK, .119)
            w.box(w.length/2, sill+.063, w.length, .117, .058, METAL, .124)
            # The projecting sill catches the light, with a dark recessed strip beneath.
            w.box(w.length/2, sill-.166, w.length, 1.164, .163, AGGREGATE, .525)
            w.box(w.length/2, lintel-.044, w.length, 1.112, .063, SHADE, .517)
            seam = sill-1.572
            w.box(w.length/2, seam, w.length, .036, .021, JOINT, 1.111)
        z = lintel
    diag(m, a, b, y0, y1, z, top, BLADE if front else AGGREGATE, COPING)


def blade(m, u0, u1, v0, v1, high, tall):
    diag(m, u0, u1, v0, v1, ROOF-.192, high, BLADE if tall else AGGREGATE, COPING)
    if not m.detail:
        return
    for w in m.walls(rectangle(*xy((u0+u1)/2, (v0+v1)/2), u1-u0, v1-v0, ANGLE)):
        for i in range(1, 9):
            z = 12.631+i*3.792
            if z < high-.339:
                w.panel(w.length/2, z, w.length, .026, 'c0b7a9', .012)
        w.panel(w.length/2, high-.271, w.length, .046, SHADE, .013)


def service_slot(w, floors):
    for j in range(floors):
        z = 12.938 + j*3.792
        w.panel(w.length/2, z, w.length, 3.55, GLASS, .064)
        w.box(w.length/2, z+2.865, w.length, .156, .556, RECESS, .147)
        for i in range(1, 4):
            w.box(w.length*i/4, z, .069, .082, 2.866, METAL, .116)
        if w.model.detail and j in (2, 4):
            w.panel(w.length*.372, z+.195, .768, 2.121, GLOW, .104)


def offices(m):
    # The taller end faces back towards the theatre. A dark vertical slot
    # separates the full-height western blade from the lower return.
    diag(m, -12.124, 12.842, .328, 7.146, ROOF-.176, 44.039, RECESS, CROWN)
    diag(m, -11.483, 10.685, -7.066, -2.941, ROOF-.163, 36.142, RECESS, CROWN)
    diag(m, -12.448, 11.803, -3.127, .917, ROOF-.16, 35.814, RECESS, SHADE)
    slots(m, True)
    slots(m, False)
    blade(m, -14.575, -11.796, .162, 8.812, 47.23, True)
    blade(m, -11.852, -8.257, .162, 7.118, 47.065, True)
    blade(m, 12.578, 15.169, -.414, 8.552, 44.719, True)
    blade(m, -14.001, -10.101, -9.821, -3.251, 39.143, False)
    blade(m, 10.392, 12.485, -8.874, -3.071, 36.972, False)
    for sign in (-1, 1):
        u = -12.45 if sign == -1 else 11.812
        start, end = (.181, -3.316) if sign == -1 else (-3.116, -.375)
        service_slot(m.wall(xy(u, start), xy(u, end)), 6)
    if m.detail:
        for side, top in ((7.042, 44.039), (-6.937, 36.142)):
            for u in (-6.1, -1.4, 3.3, 8.0):
                diag(m, u-.024, u+.024, min(side, .632), max(side, .632), top, top+.095, SHADE)
        for u in (-4.278, .573, 5.422):
            diag(m, u-1.298, u+1.298, 2.768, 4.479, 44.039, 44.787, TRAVERTINE, SOAP)
            for slot in range(7):
                pos = u-1.072+slot*.351
                diag(m, pos-.073, pos+.073, 2.963, 4.272, 44.787, 44.847, METAL)
    for z in (17.351, 32.563):
        for u in (-9.53, 1.817, 11.261):
            m.light(*xy(u, 9.652), z, 13.75, 'fff3d3')
    m.light(*xy(-15.274, 4.351), 25.923, 15.266, 'ffe2bc')


def glazing(w, count, z, high, doors=False):
    m = w.model
    span = w.length/count
    w.panel(w.length/2, z, w.length, high, GLASS)
    w.box(w.length/2, z+high-.243, w.length, .174, .243, METAL, .119)
    for i in range(count):
        pos = span*(i+.5)
        if m.detail:
            w.box(pos-span/2, z, .075, .176, high, METAL, .124)
            if doors and i in (2, 3):
                w.panel(pos, z+.041, span-.137, 2.892, '445153', .132)
                w.box(pos, z+2.927, span, .146, .119, COPING, .169)
                w.box(pos, z+.29, span, .136, .092, COPING, .168)
                for j in (-1, 1):
                    w.box(pos+j*(span/2-.064), z+.031, .067, .148, 2.886, COPING, .176)
                w.box(pos+(.391 if i == 2 else -.391), z+1.037, .051, .276, .928, COPING, .26)
            elif i % 4 == 2:
                w.panel(pos, z+.34, span-.143, high-.939, BRONZE, .053)


def monument(m):
    # Small, freestanding limestone figure on the original stepped pedestal.
    x, y = -27.613, -12.566
    m.box(x, y, FLOOR, 2.022, 1.84, .167, SLATE)
    m.box(x, y, FLOOR+.167, 1.71, 1.532, .127, SHADE)
    m.lathe(x, y, [(.999, 4.313), (.714, 5.675), (.788, 5.856)], TRAVERTINE, 4)
    m.lathe(x, y, [(.358, 5.856), (.321, 6.646), (.398, 7.172), (.166, 7.304),
                   (.187, 7.517), (.126, 7.665)], STONE, 7 if m.detail else 5)
    if m.detail:
        m.beam((x-.11, y-.27, 7.108), (x-.443, y-.182, 6.836), .088, STONE)
        m.beam((x-.443, y-.182, 6.836), (x-.438, y+.171, 6.908), .078, STONE)


def approach(m):
    # Upper landing and approach deck, cut at the site edge. Its north,
    # west and south continuations are part of the adjacent public plaza.
    slab(m, -30.78, -25.846, -16.3, 15.2, -2.81, 3.59, SLATE)
    slab(m, -30.78, -25.846, -16.3, 15.2, 3.59, FLOOR, SOAP, TRAVERTINE)
    slab(m, -25.88, -20.576, -7.69, 7.313, -2.811, FLOOR, SLATE, TRAVERTINE)
    if m.detail:
        for y in range(-15, 16, 3):
            m.box(-28.281, y, FLOOR, 4.74, .028, .017, SHADE)
    monument(m)
    slab(m, -25.88, -20.579, -17.31, -7.628, -2.811, 12.304, LIMESTONE)
    slab(m, -25.88, -20.579, 7.257, 17.54, -2.811, 12.304, LIMESTONE)
    slab(m, -25.88, -20.629, -7.689, 7.332, 10.011, 12.304, LIMESTONE)
    # Faceted, deeply set glazed entrance. Two tapered cheek walls.
    a, b, c = (-25.792, -7.586), (-21.191, -1.426), (-21.191, 3.683)
    glazing(m.wall(c, b), 5, FLOOR, 6.008, True)
    glazing(m.wall(b, a), 8, FLOOR, 6.008)
    m.prism([(-25.868, 15.88), (-25.868, 7.241), (-21.181, 3.646),
             (-20.55, 3.646), (-20.55, 15.88)], FLOOR, 10.063, LIMESTONE)
    if m.detail:
        for lo, hi in ((-17.264, -7.691), (7.34, 15.29)):
            for i in range(1, 12):
                m.box(-25.895, (lo+hi)/2, FLOOR+.504*i, .032, hi-lo, .026, 'cbc8bf')
        for i in range(4):
            m.box(-23.512, -5.423+i*3.134, 9.962, .418, .242, .064, GLOW)
    for y in (-5.481, 2.321, 8.369):
        m.light(-26.425, y, 7.824, 7.152, 'fff0ce')


def street(m):
    # Recessed lower doors at the Coss side. Thresholds follow local grade.
    for start, end, sill in ((-16.34, -13.472, .418), (-6.431, -3.491, -.322),
                             (8.571, 11.742, -.107)):
        w = m.wall((15.556, start), (15.556, end))
        w.box(w.length/2, -2.814, w.length, .299, 2.814+sill, SHADE, .133)
        w.panel(w.length/2, sill, w.length, 3.048, RECESS, .027)
        for i in (-1, 1):
            w.panel(w.length/2+i*w.length*.243, sill+.241 if start > 0 else sill+.063, w.length*.448, 2.738, '594d41', .059)
        w.box(w.length/2, sill+3.048, w.length+.592, 1.157, .185, LIMESTONE, .445)
        if m.detail:
            w.box(w.length/2, sill+.923, w.length-.073, .145, .086, METAL, .118)
            m.light(*w.pt(w.length/2, sill+2.791, .674), 4.375, 'ffd5a0')


def podium(m):
    slab(m, -20.69, 15.55, -17.31, 16.90, -2.842, 12.418, AGGREGATE)
    slab(m, -9.5, 15.55, -18.4, -17.301, -2.84, 12.435, AGGREGATE)
    slab(m, -20.3, 8.81, 16.89, 20.13, -2.849, 12.437, TRAVERTINE)
    slab(m, -25.919, 15.659, -17.341, 16.951, 12.297, ROOF, CROWN, 'b2aaa0')
    slab(m, -9.58, 15.66, -18.487, -17.32, 12.377, ROOF, CROWN, 'b2aaa0')
    slab(m, -20.401, 8.873, 16.919, 20.23, 12.372, ROOF, CROWN, 'b2aaa0')
    for y in (-18.485, 20.229):
        a, b = (-9.58, 15.658) if y < 0 else (-20.4, 8.869)
        m.box((a+b)/2, y, ROOF, b-a, .162, .282, COPING)
    for x in (-25.849, 15.597):
        m.box(x, -.15, ROOF, .149, 34.29, .279, COPING)
    # Deep high-level opening on the south wall. Exposed concrete framing
    # and a wider band of glazing at the opposite corner facing north.
    flank = m.wall((-25.874, -17.324), (-9.512, -17.324))
    flank.panel(flank.length/2, 8.974, 10.797, 1.437, RECESS)
    flank.box(flank.length/2, 8.838, 11.273, .477, .186, COPING)
    back = m.wall((8.81, 20.136), (-20.3, 20.136))
    glazing(back, 14, 4.04, 7.335)
    for i in range(8):
        back.box(i*back.length/7, 3.871, .277, .535, 8.508, AGGREGATE)
    for h in (3.794, 7.964, 11.165):
        back.box(back.length/2, h, back.length, .474, .405, AGGREGATE)
    w = m.wall((15.55, -18.402), (15.55, 16.91))
    w.panel(w.length/2, 8.968, w.length-3.01, 1.043, RECESS)
    for i in range(6):
        w.box(3.021+i*5.845, 8.954, .141, .268, 1.142, TRAVERTINE)
    if m.detail:
        for i in range(9):
            pos = 2.461+i*3.719
            w.panel(pos, 5.125, 2.296, .876, '5e554b')
            for j in range(3):
                w.box(pos, 5.291+j*.242, 2.342, .145, .071, TRAVERTINE, .124)
        for x in (-19.512, -16.575):
            m.box(x, -9.912, ROOF, 2.26, 3.628, 1.094, SHADE, top=TRAVERTINE)
            for i in range(12):
                m.box(x, -11.335+i*.261, ROOF+1.094, 1.93, .084, .048, METAL)
    street(m)


def build(m):
    podium(m)
    approach(m)
    offices(m)
