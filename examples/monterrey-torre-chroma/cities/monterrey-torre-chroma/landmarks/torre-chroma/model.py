"""Torre Chroma · folded glass office wings in Santa Engracia."""
from art import along, glass, glow, lit, metal, silvered, warm


PLACE = dict(
    name='Torre Chroma',
    at=[-100.35223778, 25.65210424],
    angle=0,
    group='building',
    view=[0.96, -3.39, 40.69, 18.67, 54, 123],
    detail=87,
    replace=[[[-26.4, -14.74], [20.7, -14.74], [20.7, -0.37], [26.93, -0.37], [26.93, 14.87],
      [-19.85, 14.87], [-19.85, 0.03], [-26.4, 0.03]]],
    lot={'ground': [[-28.76, -16.48], [22.58, -16.48], [22.58, -2.04], [28.66, -2.04],
                [28.66, 16.63], [-22.09, 16.63], [-22.09, 1.86], [-28.76, 1.86]],
     'surface': 'plaza'},
    anchor=[0.14, -1, 84.8],
)


# The two parallel office plates fold back and forth through the middle levels.
# Their different treatments continue around the narrow ends.
BASE, LEVEL, TOP = 6.7, 3.9, 80.8
BREAKS = [(0, .44, -.3), (5, .6, -.32), (7, .15, .07),
          (10, -1.45, 1.37), (13, -.48, .11), (15, .18, -.54), (19, .18, -.54)]
SCREEN = (0, 4, 5, 6, 14, 15)
BAYS = {0: 8, 4: 16, 5: 8, 6: 4, 7: 9, 8: 10, 12: 17, 13: 8, 14: 4, 15: 8}
RIB, DARK, TIN = "29383e", "253039", metal("637783")
MIRROR, PANEL = silvered("386880"), glass("365e70")
LOBBY, GLAZE = glass("274550"), glass("487681")
STONE, COPING, SOFFIT = "b5b9b4", "949fa0", "646f74"
ICE = (glow("68c7ef"), glow("4684d7"), glow("508fdc"), glow("71dce4"))
OFFICE = (warm("b6bdb5"), warm("c9b59c"), warm("c3bbb0"))


def section(i):
    for (lo, x0, y0), (hi, x1, y1) in zip(BREAKS, BREAKS[1:]):
        if i <= hi:
            dx, dy = along((x0, y0), (x1, y1), (i - lo) / (hi - lo))
            break
    low, high = -14.11 + dy, 14.2 + dy
    corners = [(-26, low), (-10.7, low), (-10.7, low + 1.7), (-7.34, low + 1.7),
               (-7.34, low), (19.82, low), (19.82, 0), (26.13, 0),
               (26.13, high), (9.84, high), (9.84, high - 1.68), (6.61, high - 1.68),
               (6.61, high), (-19.03, high), (-19.03, 0), (-26, 0)]
    return [(x + dx, y) for x, y in corners]


def podium(m):
    m.prism(section(0), 0, BASE, LOBBY, False)
    for idx, w in enumerate(m.walls(section(0))):
        if idx not in BAYS:
            continue
        width = w.length
        n = max(1, round(width / 3.71))
        for j in range(n):
            s = width * (j + .5) / n
            tint = warm("c7b897") if j % 5 == 1 and idx != 5 else GLAZE
            w.panel(s, .3, width / n - .18, 5.85, tint, .091)
            if m.detail:
                w.panel(s, .3, .093, 5.85, TIN, .17)
        w.box(width / 2, BASE - .36, width, .74, .33, TIN)
        w.panel(width / 2, 3.34, width, .15, COPING, .2)
    # The arrival is on the avenue side, west of the two staggered plates.
    w = m.walls(section(0))[15]
    mid = w.length / 2
    w.box(mid, 3.61, 10.74, 2.86, .35, SOFFIT, 1.44, top=STONE)
    for sign in (-1, 1):
        w.box(mid + sign * 1.58, .02, 3.11, .52, 3.57, warm("cab087"), .43)
        w.box(mid + sign * 5.13, 0, .26, .24, 3.61, TIN, 2.74)
    w.panel(mid, 3.59, 9.45, .12, glow("fff1cd"), 2.95)
    m.light(*w.pt(mid, 3.16, 2.22), 6.48, "ffdda5")


def ribbon(m, a, b, low, high, u, v, out, tint):
    m.quad(a.pt(a.length * u, low, out), a.pt(a.length * v, low, out),
           b.pt(b.length * v, high, out), b.pt(b.length * u, high, out), tint)


def accent(t, floor):
    # The sunshades slow their lateral drift at the ends of each glass wing.
    offset = {0: .12, 5: 1.1, 7: .52, 10: -1.1, 13: -.41, 15: .43, 19: .23}
    return t + offset[floor] * t * (1 - t) * .184


def ribs(m, walls):
    for (start, _, _), (stop, _, _) in zip(BREAKS, BREAKS[1:]):
        low, high = BASE + start * LEVEL, BASE + stop * LEVEL
        for k, count in BAYS.items():
            a, b = walls[start][k], walls[stop][k]
            screened = k in SCREEN
            if not screened and not m.detail:
                continue
            stride = 1 if m.detail else 2
            for j in range(0, count, stride):
                u, v = (j + .05) / count, (j + (.17 if m.detail else .26)) / count
                if not screened:
                    ribbon(m, a, b, low, high, u, v, .19, TIN)
                    continue
                depth = .64
                s0, t0 = a.length * accent(u, start), a.length * accent(v, start)
                s1, t1 = b.length * accent(u, stop), b.length * accent(v, stop)
                m.quad(a.pt(s0, low, depth), a.pt(t0, low, depth),
                       b.pt(t1, high, depth), b.pt(s1, high, depth), DARK)
                if not m.detail:
                    continue
                for s, t, reverse in ((s0, s1, False), (t0, t1, True)):
                    edge = (a.pt(s, low), a.pt(s, low, depth),
                            b.pt(t, high, depth), b.pt(t, high))
                    m.quad(*(edge[::-1] if reverse else edge), RIB)
                if j + 1 < count:
                    end = b.length * accent(u + 1 / count, stop)
                    m.quad(a.pt(t0, low, .53), a.pt(t0 + .095, low, .53),
                           b.pt(end, high, .53), b.pt(end - .095, high, .53), RIB)
    for k in (2, 10):
        for i in range(19):
            a, b = walls[i][k], walls[i + 1][k]
            z = BASE + LEVEL * i
            # A continuous illuminated reveal on the plain elevation. The fins
            # across the opposite face stop against a deeper unlit opening.
            active = 2 <= i <= 16 if k == 10 else 3 <= i <= 15
            if not active:
                ribbon(m, a, b, z, z + LEVEL, -.025, 1.025, 1.74, PANEL)
            else:
                ribbon(m, a, b, z, z + LEVEL, 0, 1, .12, glass("245872"))
                if k == 10:
                    light = ICE[(i // 2) % 4]
                    ribbon(m, a, b, z, z + LEVEL, .14, .86, .61, light)
                    a.box(a.length / 2, z, a.length, 1.77, .21, light, .87)
            if active and m.detail:
                a.panel(a.length / 2, z + .1, a.length, .28, TIN, .44)


def office(m):
    walls = [m.walls(section(j)) for j in range(20)]
    for i in range(19):
        z = BASE + LEVEL * i
        for k, a in enumerate(walls[i]):
            b = walls[i + 1][k]
            color = PANEL if k in SCREEN else MIRROR
            if k in (1, 3, 9, 11):
                color = DARK
            ribbon(m, a, b, z, z + LEVEL, 0, 1, 0, color)
            if k not in BAYS:
                continue
            if m.detail or i % 2 == 0:
                a.panel(a.length / 2, z, a.length, .14 if m.detail else .29,
                        RIB if k in SCREEN else TIN, .12)
            count = BAYS[k]
            for j in range(count):
                chance = (i * i + 15 * j + 3 * j * k + 5 * i + k * 7) % 73
                if chance >= 4:
                    continue
                if not m.detail and chance > 1:
                    continue
                tint = OFFICE[chance % 3]
                ribbon(m, a, b, z, z + LEVEL, (j + .18) / count, (j + .98) / count, .082, tint)
    m.cap(section(19), TOP, COPING)
    ribs(m, walls)


def roof(m):
    for w in m.walls(section(19)):
        w.box(w.length / 2, TOP - .18, w.length, .29, .32, TIN)
    # Raised center surrounded by service aisles on each side.
    m.box(0, -1.02, TOP, 20.36, 20.08, 3.71, SOFFIT, top=STONE)
    m.box(0, -1.02, 84.51, 21.49, 21.21, .45, COPING, top="7d8988")
    if not m.detail:
        return
    for side in (-1, 1):
        for i in range(3):
            x = side * (13.46 + 2.48 * i)
            y = side * 5.54
            m.box(x, y, TOP, 2.37, 4.57, .74, RIB, top=COPING)
            for v in (-.96, .96):
                m.column(x, y + v, TOP + .74, .73, .4, SOFFIT, 8, cap=RIB)
        m.box(side * 16.69, -side * 7.56, TOP, 4.47, 5.79, 1.58, SOFFIT, top=STONE)
        for j in range(3):
            m.box(-side * 16.69 + .98 * (j - 1), side * 7.56, TOP + 1.58,
                  .32, 4.07, .16, TIN)
        m.box(side * 10.31, -1.02 + side * 10.15, 84.79, .23, .23, .24, lit("ff835e"))


def build(m):
    podium(m)
    office(m)
    roof(m)
