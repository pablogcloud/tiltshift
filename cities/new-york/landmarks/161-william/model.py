"""161 William Street, Manhattan. Stepped pale-brick offices of 1951."""
from math import atan2, hypot

from art import brick, glass, metal, room_window, window

PLACE = dict(name="161 William", at=[-74.0061907, 40.7101909], angle=0,
             group="building", view=[0, -3, 48, 18.4, 44, 14],
             detail=50, replace=[[0, 0, 5, 5]])

BRICK = brick("d8d4cb")
COPING = "e6e3dc"
ROOF = "8f8f8d"
INK = metal("25272b")
VENT = metal("3d4045")
FASCIA = glass("1b1e23")
PANE = "8aa0ae"
SHOP = "56676d"

# Shared rear property line, anticlockwise from the William Street party wall.
REAR = [(6.68, 11.0), (2.59, 14.33), (1.53, 15.19), (3.43, 18.0), (4.54, 19.65),
        (3.96, 20.33), (.18, 24.8), (-.15, 24.44)]
EAST = [(11.72, -.33), (13.78, 2.67), (9.66, 6.23), (10.66, 7.79)]
# Every ring starts with the Ann Street front, then the William Street front.
TIERS = [
    (0, 28.5, 8, [(-23.31, -.96), (6.95, -21.39), (22.07, -1.51)] + REAR),
    (28.5, 38.3, 3, [(-22.09, .42), (6.53, -18.77), (20.22, 0)] + REAR),
    (38.3, 48.4, 3, [(-20.22, 2.48), (5.85, -15.21), (17.97, 1.83)] + REAR),
    (48.4, 58.8, 3, [(-18.65, 4.23), (5.22, -12.02), (15.03, 1.54)] + EAST[1:] + REAR),
    (58.8, 69.0, 3, [(-16.9, 6.04), (4.72, -8.46), (11.03, .11)] + EAST + REAR),
    (69.0, 72.1, 1, [(-16.09, 6.98), (4.47, -6.64), (9.97, .86), (11.03, .11)] + EAST + REAR),
]
BULKHEAD = [(2.41, 3.79), (6.72, 11.04), (1.53, 15.23), (1.91, 15.79),
            (1.28, 16.23), (-2.15, 13.11), (-5.03, 8.86)]
PENTHOUSE = [(-8.4, 3.23), (3.97, -5.14), (8.6, 1.79)] + EAST + BULKHEAD[1:] + [(-4.72, 8.67)]
STREET = 8.9   # top of the two-storey black glass base
SHOPS = 8.5    # length of the base that turns onto Ann Street


def face(w, s0, s1, z0, z1, tint, out=0):
    w.panel((s0+s1)/2, z0, s1-s0, z1-z0, tint, out)


def inset(ring, d):
    """Mitred offset toward the inside of an anticlockwise ring."""
    result = []
    for i, p in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        la, lb = hypot(p[0]-a[0], p[1]-a[1]), hypot(b[0]-p[0], b[1]-p[1])
        na = ((a[1]-p[1])/la, (p[0]-a[0])/la)
        nb = ((p[1]-b[1])/lb, (b[0]-p[0])/lb)
        k = d/max(.3, 1+na[0]*nb[0]+na[1]*nb[1])
        result.append((p[0]+k*(na[0]+nb[0]), p[1]+k*(na[1]+nb[1])))
    return result


def parapet(m, ring, z, top, sides):
    inner = inset(ring, .32)
    n = len(ring)
    for i in sides:
        a, b, c, d = ring[i], ring[(i+1) % n], inner[(i+1) % n], inner[i]
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), BRICK)
        m.quad((*a, top), (*b, top), (*c, top), (*d, top), COPING)
        m.quad((*c, z), (*d, z), (*d, top), (*c, top), BRICK)


def storey(m, w, z0, z1, s0, s1, corner, group):
    """One brick course and its recessed strip of sash windows and ribbed panels."""
    rise = z1-z0
    low, high = z0+rise*.27, z0+rise*.84
    near, end = 1.15, .65
    a, b = (s0+near, s1-end) if corner == 0 else (s0+end, s1-near)
    face(w, s0, s1, z0, low, BRICK)
    face(w, s0, s1, high, z1, BRICK)
    face(w, s0, a, low, high, BRICK)
    face(w, b, s1, low, high, BRICK)
    depth = -.24 if m.detail else 0
    if m.detail:
        m.quad(w.pt(a, low), w.pt(b, low), w.pt(b, low, depth), w.pt(a, low, depth), COPING)
        m.quad(w.pt(a, high, depth), w.pt(b, high, depth), w.pt(b, high), w.pt(a, high), INK)
        m.quad(w.pt(a, low), w.pt(a, low, depth), w.pt(a, high, depth), w.pt(a, high), BRICK)
        m.quad(w.pt(b, low, depth), w.pt(b, low), w.pt(b, high), w.pt(b, high, depth), BRICK)
    n = max(2, round((b-a)/1.42))
    step = (b-a)/n
    bays = []
    for i in range(n):
        k = i if corner == 0 else n-1-i     # count bays from the street corner
        blank = k % (group+1) == group
        s = a+(i+.5)*step
        bays.append((s, VENT if blank else room_window(PANE, *w.pt(s, low))))
    if m.detail:
        face(w, a, b, low, high, INK, depth)
        middle = (low+high)/2
        for s, tint in bays:
            if tint == VENT:
                face(w, s-step/2, s+step/2, low, high, VENT, depth+.07)
                for q in (-.25, 0, .25):
                    face(w, s+q*step-.03, s+q*step+.03, low, high, INK, depth+.1)
            else:
                face(w, s-step/2+.07, s+step/2-.07, low+.08, middle-.04, tint, depth+.04)
                face(w, s-step/2+.07, s+step/2-.07, middle+.04, high-.07, tint, depth+.07)
    else:
        start = 0
        for i in range(1, n+1):
            if i == n or bays[i][1] != bays[start][1]:
                face(w, a+start*step, a+i*step, low, high, bays[start][1], depth)
                start = i


def shopfront(m, w, s0, s1, n, busy):
    step = (s1-s0)/n
    for i in range(n):
        a, b = s0+i*step+.05, s0+(i+1)*step-.05
        face(w, a, b, .7, 3.75, (window if i in busy else glass)(SHOP), .05)
        face(w, a, b, 3.95, 5.35, FASCIA, .05)
        face(w, a, b, 5.5, 8.35, glass(SHOP), .05)


def base(m, ann, william):
    # William Street. Two pairs of doors sit in a recess beside the corner.
    l = william.length
    a, b, back = 1.9, 6.5, -.9
    face(william, 0, a, -.4, 3.9, INK)
    face(william, b, l, -.4, 3.9, INK)
    face(william, 0, l, 3.9, STREET, INK)
    face(william, a, b, -.4, 3.9, INK, back)
    for s, t in ((a, 1), (b, -1)):
        p, q = william.pt(s, -.4), william.pt(s, -.4, back)
        if t < 0:
            p, q = q, p
        m.quad(p, q, (*q[:2], 3.9), (*p[:2], 3.9), INK)
    m.quad(william.pt(a, 3.9, back), william.pt(b, 3.9, back),
           william.pt(b, 3.9), william.pt(a, 3.9), INK)
    m.quad(william.pt(a, .04), william.pt(b, .04),
           william.pt(b, .04, back), william.pt(a, .04, back), "77777a")
    for i in range(4):
        s = a+(i+.5)*(b-a)/4
        face(william, s-.47, s+.47, .2, 2.75, window(SHOP) if i in (0, 2) else glass(SHOP), back+.05)
        if m.detail:
            william.box(s+(.34 if i % 2 == 0 else -.34), .75, .05, .06, 1.4, metal("b9bcc0"), back+.14)
    face(william, a+.1, b-.1, 2.95, 3.75, window(SHOP), back+.05)
    face(william, .15, a-.15, .7, 8.35, FASCIA, .05)
    face(william, a, b, 3.95, 5.35, FASCIA, .05)      # blank sign panel
    for i in range(2):
        s = a+i*(b-a)/2
        face(william, s+.05, s+(b-a)/2-.05, 5.5, 8.35, (glass, window)[i](SHOP), .05)
    shopfront(m, william, b+.1, l-.4, 6, (1, 4))

    # Ann Street. The glass base stops short and brick continues to the west.
    l = ann.length
    turn = l-SHOPS
    face(ann, turn, l, -.4, STREET, INK)
    shopfront(m, ann, turn+.4, l-.15, 3, (1,))
    face(ann, 0, turn, -.4, 5, INK)
    storey(m, ann, 5, STREET, 0, turn, 1, 4)
    for i in range(4):
        s = 13.2+i*3.7
        face(ann, s-1.6, s+1.6, .8, 3.9, metal("596775"), .05)    # plain display panels
    face(ann, 1, 5.2, 0, 3.7, metal("70747a"), .05)
    face(ann, 6.2, 7.4, 0, 2.5, metal("53575e"), .05)
    face(ann, 7.9, 10.8, .8, 3.9, metal("44484e"), .05)
    if m.detail:
        for i in range(1, 8):
            face(ann, 1, 5.2, i*.46, i*.46+.05, INK, .08)
        for i in range(8):
            face(ann, 7.95, 10.75, 1.0+i*.36, 1.06+i*.36, INK, .08)
    # Continuous metal lip above the shop windows.
    ann.box((turn+l)/2, STREET-.28, SHOPS, .2, .3, INK, .1)
    william.box(william.length/2, STREET-.28, william.length, .2, .3, INK, .1)

    # One unlettered projecting banner on each front.
    for w, s in ((ann, 21.5), (william, 15.8)):
        w.box(s, 9.6, .1, 1.25, 6.4, "26478e", .95)
        for z in (9.45, 16.05):
            w.box(s, z, .08, 1.6, .08, INK, .8)


def rooftop(m):
    # Cooling tower outline from the city survey. Its height is estimated.
    x, y, a = -3.65, 15.4, atan2(5.15, 4.35)
    m.box(x, y, 72.75, 6.75, 3.5, 3.5, metal("9ba1a4"), a, metal("7f8588"))
    m.column(x, y, 76.25, 1.45, .55, metal("b9bec0"), 16 if m.detail else 8, cap=INK)
    m.box(x, y, 72.1, 6.1, 2.9, .65, INK, a, False, False)
    # Penthouse hatches and the flagpole seen above the blank brick shaft.
    m.box(3.1, 10.9, 84.1, 2.4, 1.5, .5, metal("b3b8ba"), a, "c1c5c6")
    m.box(8.8, 4.3, 75.8, 1.2, 1.2, .6, metal("b3b8ba"), a, "c1c5c6")
    m.column(1.9, 6.3, 84.1, .09, 6.2, "d9dad8", 6)
    for z, h, tint in ((88.4, .95, "a34045"), (89.35, .75, "38486d")):
        p, q = (1.99, 6.3), (3.15, 5.75)
        m.quad((*p, z), (*q, z), (*q, z+h), (*p, z+h), tint)
        m.quad((*q, z), (*p, z), (*p, z+h), (*q, z+h), tint)
    if m.detail:
        for k in (-1, 1):
            m.beam((x+k*2.2, y+k*2.55-1, 76.3), (x+k*2.2, y+k*2.55+.7, 76.3), .07, "c9cccc", 4)
        for x, y, z in ((-20.7, .9, 28.5), (-18.7, 3, 38.3), (-17.2, 4.7, 48.4),
                        (17.7, -1.4, 28.5), (13.3, .6, 48.4), (3.6, -3.2, 75.8), (4.2, 7.9, 84.1)):
            m.column(x, y, z, .24, .6, metal("a9adaf"), 7)


def build(m):
    for number, (z0, z1, floors, ring) in enumerate(TIERS):
        walls = m.walls(ring)
        for w in walls[2:]:
            face(w, 0, w.length, -.4 if number == 0 else z0, z1, BRICK)
        m.cap(ring, z1, ROOF)
        if number == 0:
            base(m, *walls[:2])
            z0, floors = STREET, 6
        rise = (z1-z0)/floors
        for floor in range(floors):
            z = z0+floor*rise
            storey(m, walls[0], z, z+rise, 0, walls[0].length, 1, 4)
            storey(m, walls[1], z, z+rise, 0, walls[1].length, 0, 3 if number < 3 else 2)
        # The highest full tier also has open edges around the rear plant roof.
        n = len(ring)
        parapet(m, ring, z1, z1+.75, (0, 1) if number < 5 else (0, 1, *range(n-6, n)))
    # Low shoulder beside the northern party wall.
    m.prism([(17.03, 2.67), (10.66, 7.79), (9.66, 6.23), (13.78, 2.67),
             (15.03, 1.54), (15.66, .98)], 48.4, 51.4, BRICK, ROOF)

    walls = m.walls(PENTHOUSE)
    for i, w in enumerate(walls):
        if i < 2:
            storey(m, w, 72.1, 75.8, 0, w.length, 1-i, 4-2*i)
        else:
            face(w, 0, w.length, 72.1, 75.8, BRICK)
    m.cap(PENTHOUSE, 75.8, ROOF)
    parapet(m, PENTHOUSE, 75.8, 76.4, (0, 1, 2, 3, 4, 5, 6, len(PENTHOUSE)-1))

    m.sides(BULKHEAD, 75.8, BULKHEAD, 84.1, BRICK)
    m.cap(BULKHEAD, 84.1, ROOF)
    parapet(m, BULKHEAD, 84.1, 84.7, range(len(BULKHEAD)))
    rooftop(m)
