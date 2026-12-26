"""Estadio Mobil Super · Monterrey, Nuevo León."""
from math import cos, pi, radians, sin, tau

from art import along, circle, clay, display, edges, glass, lit, metal, rectangle, seats, turf


PLACE = dict(
    name='Estadio Mobil Super',
    at=[-100.31567028, 25.71819204],
    angle=0,
    group='stadium',
    view=[4.2, -6, 4.5, 17.68, 55, -32],
    detail=155,
    replace=[[[-70.0, -68.0], [-29.0, -68.0], [-29.0, -73.0], [-33.0, -89.0], [-14.0, -96.0],
      [2.0, -102.0], [21.0, -105.0], [41.0, -102.0], [58.0, -95.0], [74.0, -84.0],
      [89.0, -68.0], [99.0, -51.0], [105.0, -29.0], [105.0, -2.0], [101.0, 16.0],
      [96.0, 27.0], [86.0, 36.0], [76.0, 41.0], [76.0, 62.0], [43.0, 70.0], [43.0, 78.0],
      [43.75, 78.58], [48.21, 82.46], [50.9, 87.73], [51.42, 93.62], [49.69, 99.28],
      [45.96, 103.87], [40.79, 106.74], [34.92, 107.46], [29.21, 105.93], [24.48, 102.37],
      [21.43, 97.3], [20.51, 91.46], [21.84, 85.7], [29.0, 75.0], [-11.0, 81.0],
      [-22.0, 81.0], [-37.0, 77.0], [-45.0, 73.0], [-47.95, 78.45], [-46.52, 84.19],
      [-47.34, 90.05], [-50.3, 95.17], [-54.96, 98.81], [-60.65, 100.44], [-66.53, 99.82],
      [-71.75, 97.05], [-75.56, 92.51], [-77.38, 86.89], [-76.97, 80.99], [-74.38, 75.67],
      [-69.98, 71.71], [-60.0, 66.0], [-68.0, 52.0], [-71.0, 37.0], [-71.0, -4.0],
      [-77.0, -4.0], [-80.13, -0.04], [-84.72, 3.69], [-90.38, 5.42], [-96.27, 4.9],
      [-101.54, 2.21], [-105.42, -2.25], [-107.35, -7.84], [-107.04, -13.75],
      [-104.54, -19.11], [-100.21, -23.14], [-94.69, -25.26], [-88.78, -25.16],
      [-83.33, -22.85], [-76.0, -16.0], [-71.0, -16.0]]],
    lot={'ground': [[-71.08, -69.1], [-30.1, -69.1], [-30.1, -72.86], [-34.31, -89.69],
                [-14.38, -97.03], [1.72, -103.07], [21.0, -106.11], [41.3, -103.07],
                [58.53, -95.97], [74.72, -84.84], [89.89, -68.66], [100.02, -51.43],
                [106.1, -29.15], [106.1, -1.88], [102.05, 16.35], [96.91, 27.66],
                [86.63, 36.92], [77.1, 41.68], [77.1, 62.87], [44.1, 70.87], [44.1, 77.46],
                [44.45, 77.73], [49.09, 81.77], [51.98, 87.42], [52.53, 93.74],
                [50.68, 99.81], [46.68, 104.73], [41.14, 107.81], [34.84, 108.58],
                [28.72, 106.94], [23.65, 103.12], [20.38, 97.68], [19.39, 91.42],
                [20.81, 85.26], [26.7, 76.46], [-10.92, 82.1], [-22.14, 82.1],
                [-37.39, 78.03], [-44.54, 74.46], [-46.78, 78.6], [-45.4, 84.13],
                [-46.28, 90.41], [-49.45, 95.91], [-54.45, 99.81], [-60.55, 101.56],
                [-66.86, 100.89], [-72.45, 97.92], [-76.54, 93.05], [-78.49, 87.03],
                [-78.05, 80.7], [-75.28, 75.0], [-70.63, 70.81], [-61.5, 65.59],
                [-69.04, 52.39], [-72.1, 37.11], [-72.1, -2.9], [-76.47, -2.9],
                [-79.34, 0.74], [-84.19, 4.68], [-90.26, 6.53], [-96.58, 5.98],
                [-102.23, 3.09], [-106.39, -1.69], [-108.46, -7.68], [-108.13, -14.02],
                [-105.45, -19.77], [-100.8, -24.09], [-94.88, -26.36], [-88.55, -26.26],
                [-82.72, -23.79], [-75.57, -17.1], [-72.08, -17.1]],
     'surface': 'plaza'},
)


# Local offsets are given relative to a survey point near the backstop.
def xy(x, y):
    return x-8, y+36


def diamond(distance, side=0):
    # The two foul lines are perpendicular. Positive side runs towards first.
    a = radians(-5.43)
    return xy(-8.85 + distance*cos(a) + side*sin(a), -12.23 + distance*sin(a) - side*cos(a))


def grandstand():
    # Pair the lower rail with the back of the top deck. The first base side
    # runs nearly due south and the other arm fans out towards left field.
    sections = [(along(xy(-20, -104), xy(-20, -11), i/7),
                 along(xy(-61, -104), xy(-62, -11), i/7)) for i in range(7)]
    for i in range(9):
        a = pi - i*pi/16
        sections.append((xy(-7 + 13*cos(a), -11 + 13*sin(a)),
                         xy(-7 + 55*cos(a), -11 + 55*sin(a))))
    for i in range(1, 8):
        sections.append((along(xy(-7, 2), xy(84, -18), i/7),
                         along(xy(-7, 44), xy(84, 25.3), i/7)))
    return sections


def terraces():
    # The back of the outfield is lower and rounder than the infield bowl.
    # The two large scoreboards flank a green rise at dead center.
    left = diamond(97.536)
    right = diamond(0, 97.536)
    mid = 121.92 / 2**.5
    return [
        (xy(84, -18), xy(84, 4)),
        (left, xy(93, -1)),
        (xy(92, -29), xy(103, -10)),
        (xy(92.5, -40), xy(108, -21)),
        (xy(93, -51), xy(112, -38)),
        (xy(91.6, -67), xy(112, -64)),
        (xy(88, -79), xy(106, -86)),
        (xy(82, -91), xy(96, -103)),
        (xy(76.5, -98), xy(89.5, -110)),
        (diamond(mid, mid), xy(81, -119)),
        (xy(59, -112), xy(69, -128)),
        (xy(48, -116.5), xy(56, -134)),
        (xy(36, -119.5), xy(42, -138)),
        (xy(24, -119), xy(29, -140)),
        (xy(11, -117), xy(10, -137)),
        (xy(-4, -113.5), xy(-6, -131)),
        (right, xy(-24, -124)),
        (xy(-20, -104), xy(-20, -108)),
    ]


def field(m, border):
    # Warning track, grass, infield skin and basepath paint in separate planes.
    inside = [along(p, xy(31, -60), .074) for p in border]
    m.cap(border[::-1], .10, clay("ab5946"))
    m.cap(inside[::-1], .18, turf("628d46"))
    if m.detail:
        # Clip parallel stripes against the grass without crossing the track.
        def clip(poly, edge, direction):
            out = []
            for a, b in edges(poly):
                s = (a[0]+.8*a[1]-edge)*direction
                t = (b[0]+.8*b[1]-edge)*direction
                if s >= 0:
                    out.append(a)
                if s*t < 0:
                    out.append(along(a, b, s/(s-t)))
            return out

        for n in range(-6, 7):
            patch = clip(clip(inside, n*15, 1), n*15+7.5, -1)
            if len(patch) > 2:
                m.cap(patch[::-1], .25, turf("6f9d4e"))

    ochre = clay("c7875b")
    base = 27.432
    mound = 18.44 / 2**.5
    skin = [diamond(-1.6, -1.6)]
    for i in range(19):
        a = -pi/6 + i*pi/21.6
        skin.append(diamond(mound+28.9*cos(a), mound+28.9*sin(a)))
    m.cap(skin[::-1], .32, ochre)
    m.cap([diamond(x, y) for x, y in [(1.4, 1.4), (1.4, 26), (26, 26), (26, 1.4)]],
          .39, turf("659346"))
    m.column(*diamond(mound, mound), .39, 2.83, .22, ochre, 18, 2.5)
    m.cap(circle(*diamond(0), 3.7, 16), .4, ochre)
    for x, y in [(0, base), (base, 0), (base, base)]:
        m.cap(circle(*diamond(x, y), 2.36, 12), .46, ochre)
        m.cap(rectangle(*diamond(x, y), .62, .62, radians(-5.43)), .54, turf("f3eed8"))
    for side in (False, True):
        path = [(0, -.21), (0, .21), (97.536, .21), (97.536, -.21)]
        m.cap([diamond(y, x) if side else diamond(x, y) for x, y in path], .53, turf("f9efcc"))
    m.cap(rectangle(*diamond(mound, mound), .76, .32, radians(39.57)), .68, turf("f7eacc"))
    if m.detail:
        m.cap(rectangle(*diamond(0), .52, .52, radians(-5.43)), .51, turf("fcfae3"))
        for x, y in ((0, 97.536), (97.536, 0)):
            m.column(*diamond(x, y), .13, .15, 14.2, "f9be32", 6)


def rake(m, p, q, r, s, color, aisle=.1):
    if not m.detail:
        m.quad(p, q, r, s, seats(color))
        return
    a, b = along(q, p, aisle), along(r, s, aisle)
    for j in range(3):
        m.quad(along(p, s, j/3), along(a, b, j/3), along(a, b, (j+1)/3), along(p, s, (j+1)/3), seats(color))
    m.quad(a, q, r, b, "c9c7bc")


def stands(m, sections):
    # A projecting front for each successive tier leaves a deep shadow above
    # the suites. The roof covers only a narrow gallery at the very top.
    navy, pale = "112948", "ccc7b9"
    tiers = (
        (0, 0, navy), (0, 1.15, None), (.44, 7.6, "172734"),
        (.44, 9.3, navy), (.36, 9.3, "b8bbc0"), (.36, 10.2, None),
        (.68, 14.8, "192b41"), (.68, 16.5, navy), (.59, 16.5, "afbbca"),
        (.59, 17.45, None), (.94, 24.45, "193459"), (.94, 29.2, navy),
        (1, 29.55, "5a6874"), (1, 23.5, "b1ad9f"), (.88, 18, "263641"),
        (.88, 15, pale), (.99, 15, pale), (.99, 13.95, "404c56"),
        (.88, 13.95, "3d5059"), (.88, 6.9, pale), (.99, 6.9, pale),
        (.99, 6, "46555e"), (.88, 6, "2c3842"), (.88, 0, "323e45"),
    )
    simple = [0, 1, 2, 5, 6, 9, 10, 11, 12, 13, 14, 17, 22, 23]
    idx = list(range(len(tiers))) if m.detail else simple
    for i, (a, b) in enumerate(zip(sections, sections[1:])):
        def pos(section, t, h):
            return (*along(*section, t), h)

        def point(section, k):
            return pos(section, *tiers[k][:2])

        for j, k in zip(idx, idx[1:]):
            p, q, r, s = point(a, j), point(b, j), point(b, k), point(a, k)
            color = tiers[j][2]
            if color is None:
                tint = "18385b" if i in range(7, 15) and j < 9 else "19579b" if j == 9 else "135eb5"
                rake(m, p, q, r, s, tint, .16 if 7 <= i < 15 else .095)
            else:
                m.quad(p, q, r, s, color)
            if i in (0, len(sections)-2):
                # Close the exposed concrete cheek at each foul line.
                c = a if i == 0 else b
                center = pos(c, .75, 12)
                m.tri(point(c, j), point(c, k), center, "b3b4ae")
                if j == 0:
                    m.tri(point(c, -1), point(c, 0), center, "b3b4ae")

        # Rear concrete frames, canopy and twin rows of recessed suites.
        if m.detail:
            for h in (7.9, 15.2):
                t = .432 if h < 10 else .675
                m.quad(pos(a, t, h), pos(b, t, h), pos(b, t, h+1.1), pos(a, t, h+1.1),
                       glass("26435a"))
            for h in (6.9, 15.05):
                lo, hi = pos(a, .89, h), pos(a, .89, h+1.8)
                m.quad(lo, pos(b, .89, h), pos(b, .89, h+1.8), hi, glass("344954"))
            for t, z in ((.955, 0), (.69, 0)):
                m.box(*along(*a, t), z, .92, .92, 15.6 if t < .9 else 24.1, pale, bottom=False)
            if i % 2 == 0:
                m.box(*along(*a, .925), 24.4, .74, .74, 5.1, "ac393d")
            if i % 4 == 2:
                m.light(*along(*a, 1), 5, 14, "ffd293")
            # Blue fascias and recessed access portals above aisle landings.
            for t, h in ((.36, 10.2), (.59, 17.45)):
                lo, hi = pos(a, t-.003, h), pos(b, t-.003, h)
                m.quad(lo, hi, (*hi[:2], h-.65), (*lo[:2], h-.65), "214576")
            if i % 2 == 1:
                u, v = along(*a, .67), along(*b, .67)
                w = m.wall(u, v)
                w.box(w.length*.44, 17.6, 2.65, 2.15, 2.55, "102130")
                w.box(w.length*.44, 20.15, 2.8, 2.35, .23, "3c5878")
            if i in (3, 18):
                # Blue dugouts behind the protective rail.
                wall = m.wall(a[0], b[0])
                wall.box(wall.length/2, .3, wall.length+2, 3.25, 1.78, "143451", -.2)
                wall.box(wall.length/2, 2.08, wall.length+2.5, 3.56, .28, "576f80", -.2)
        e, f = pos(a, .893, 29.7), pos(b, .893, 29.7)
        m.quad(e, f, pos(b, 1, 30), pos(a, 1, 30), metal("426180"))
        if m.detail:
            for j in range(6):
                p, q = pos(a, 1.002, 28.7), pos(b, 1.002, 28.7)
                u, v = along(p, q, j/6), along(p, q, (j+.24)/6)
                m.quad(u, v, (*v[:2], 24.3), (*u[:2], 24.3), "adb6be")
            if i % 2 == 1:
                for h in (1, 7.4):
                    w = m.wall(along(*b, .886), along(*a, .886))
                    w.box(w.length*.5, h, w.length*.84, .35, .56, "134277")
                w.box(w.length*.5, 4, w.length*.8, 2.55, .36, "aab2bd", 1.2)
        m.quad(e, f, pos(b, .893, 29.14), pos(a, .893, 29.14), "a4bccd")
        if i not in (0, 21):
            # Floodlights are mounted high in the rear gallery.
            start, end = along(e, f, .24), along(e, f, .76)
            m.quad((*start[:2], 29.1), (*end[:2], 29.1),
                   (*end[:2], 28.45), (*start[:2], 28.45), lit("d5edff"))
        if i % 3 == 1:
            m.light(*along(*a, .73), 23, 34, "e2eeff")

def ramp(m, center, gate):
    # An open eye through the spiral and a pair of level bridges to the bowl.
    x, y = center
    count = 20 if m.detail else 12
    rose = "c6bfb3"
    link = m.wall(center, gate)
    for i in range(count*2):
        def at(k, r, offset=0):
            a = tau*k/count+link.angle
            return (x + r*cos(a), y + r*sin(a), offset + 7.1*k/count)

        for radius in (6.2, 15):
            m.quad(at(i, radius), at(i+1, radius), at(i+1, radius, 1.06),
                   at(i, radius, 1.06), rose)
        m.quad(at(i, 6.2, .24), at(i, 15, .24), at(i+1, 15, .24),
               at(i+1, 6.2, .24), "8e908c")
        if m.detail:
            m.quad(at(i, 15, 1.06), at(i+1, 15, 1.06),
                   at(i+1, 15, 1.26), at(i, 15, 1.26), "486176")
            m.quad(at(i, 6.2, .04), at(i+1, 6.2, .04),
                   at(i+1, 15, .04), at(i, 15, .04), "555f63")
        if i < count and i % (2 if m.detail else 3) == 0:
            u, v, _ = at(i, 12.5)
            m.box(u, v, 0, 1.05, 1.05, 7.1*(1+i/count)+.2, "a8a699", bottom=False)
    for h in (6.1, 13.25):
        link.box((link.length+11)/2, h, link.length-11, 7.25, 1.04, rose)
        if m.detail:
            for d in (-3.55, 3.55):
                link.box((link.length+11)/2, h+1.04, link.length-11, .22, .74, "80888a", d)


def scoreboard(m, start, end, h):
    wall = m.wall(start, end)
    c = wall.length/2
    wall.box(c, 7.4, wall.length, 1.2, h, "152637")
    wall.panel(c, 8.28, wall.length-3.5, h-2.5, display("335b89"), -.665)
    for i in range(4):
        wall.box(wall.length*i/3, 0, .68, .94, h+7.9, "99a1a3", 1.17)
    if m.detail:
        for i in range(3):
            a, b = wall.length*i/3, wall.length*(i+1)/3
            for side in (False, True):
                u, v = (a, b) if side else (b, a)
                m.beam(wall.pt(u, 4, 1.68), wall.pt(v, h+7.4, 1.68),
                       .15, metal("8499a4"), 4)
        if h > 12:
            for i in range(4):
                a, b = wall.length*i/4, wall.length*(i+1)/4
                m.beam(wall.pt(a, 7.6+h+sin(pi*i/4)*1.8), wall.pt(b, 7.6+h+sin(pi*(i+1)/4)*1.8),
                       .16, "2a3341", 4)
        wall.box(c, 7.23, wall.length+.4, 2.45, .42, "8b989c")
    m.light(*wall.xy(c, -3), 10.4, 19, "a6c8ff")


def outfield(m, sections):
    for i, ((a, b), (c, d)) in enumerate(zip(sections, sections[1:])):
        m.quad((*a, 0), (*c, 0), (*c, 2.1), (*a, 2.1), "194373")
        m.quad((*b, 0), (*d, 0), (*d, 5.95), (*b, 5.95), "465463")
        p, q, r, s = (*a, 2.1), (*c, 2.1), (*d, 5.95), (*b, 5.95)
        if i in (8, 9):
            m.quad(p, q, r, s, turf("235332"))
        else:
            rake(m, p, q, r, s, "2865a3" if i%2 else "477db4", .072)
        if m.detail:
            m.quad((*a, 2.1), (*c, 2.1), (*c, 2.3), (*a, 2.3), "edc464")
            rear = m.wall(b, d)
            rear.box(rear.length/2, 5.85, rear.length, .65, .52, "b4b7b8")
            if i in (2, 3, 4, 13, 14, 15):
                rear.box(rear.length/2, 6.3, rear.length, .66, 5.85, "2c4969")
                rear.box(0, 0, .8, 1.22, 12.25, "b2b8b5", .57)
        if i in (0, 16):
            u, v = (a, b) if i == 0 else (c, d)
            m.quad((*u, 0), (*v, 0), (*v, 5.95), (*u, 2.1), "425771")
        if i in (3, 7, 10, 14):
            edge = m.wall(b, d)
            x, y = edge.xy(edge.length*.5, -.93)
            m.column(x, y, 0, .57, 24, "8799a5", 7, .35)
            mid = edge.length*.5
            edge.box(mid, 23.8, 6.3, .78, 2.9, "3d4c58", -.93)
            for offset in (-1.95, 0, 1.95):
                edge.box(mid+offset, 24.1, 1.72, .18, 2.24, lit("e6f7ff"), -1.39)
            m.light(x, y, 26.35, 33, "d8f2ff", True)
    m.box(*xy(-31, -102), 0, 20, 3.9, 3.6, "26374b")
    m.box(*xy(-31, -102), 3.6, 20.2, 4.5, .26, "afbdc4")
    m.box(*xy(-20.3, -105.75), 0, 1.25, 4, 5.6, "1d344a")
    scoreboard(m, xy(110, -46), xy(105, -80), 11.7)
    scoreboard(m, xy(51, -132), xy(14, -135), 14.45)
    if m.detail:
        flags = m.wall(xy(89, -108), xy(64, -127))
        for i in range(9):
            x = flags.length*(i+.5)/9
            flags.box(x, 5.6, .16, .24, 10.3, "bfbdb8")
            flags.box(x, 8, 1.85, .2, 6.6, "eeeeeb", -.18)


def build(m):
    high, low = grandstand(), terraces()
    field(m, [a for a, b in high[:-1]+low[:-1]])
    stands(m, high)
    outfield(m, low)
    ramp(m, xy(-84, -46), xy(-55, -46))
    ramp(m, xy(-54, 49), xy(-36, 26))
    ramp(m, xy(44, 56), xy(44, 26))
