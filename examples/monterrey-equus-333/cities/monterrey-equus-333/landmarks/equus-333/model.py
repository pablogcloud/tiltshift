"""Equus 333 · the office pair, residence and elevated garden in San Pedro Garza García."""
from art import along, circle, glass, glow, metal, scale, silvered, warm, water


PLACE = dict(
    name='Equus 333',
    at=[-100.351208, 25.64966096],
    angle=-1,
    group='building',
    view=[-0.05, -4.8, 36.78, 17.77, 54, -33],
    detail=110,
    replace=[[[-83.5, -28.9], [-75.7, -33.1], [-68.3, -35.7], [-59.4, -37.4], [-50.9, -37.57],
      [-44.9, -36.5], [-41.0, -34.3], [-37.9, -30.4], [-37.45, -24.65], [-39.5, -19.48],
      [-46.0, -15.25], [-51.7, -13.54], [-59.2, -12.52], [-67.9, -12.6], [-74.2, -13.55],
      [-80.4, -15.9]],
     [[-19.15, -6.84], [-14.8, -12.14], [-8.1, -16.91], [0.7, -19.17], [9.0, -19.72],
      [18.11, -18.05], [26.14, -13.99], [33.34, -7.36], [32.74, 3.33], [30.07, 7.02],
      [23.5, 9.73], [16.72, 10.37], [8.72, 10.74], [-0.43, 9.5], [-8.46, 6.45],
      [-14.62, 1.52], [-18.89, -3.08]],
     [[69.6, 10.7], [79.6, 15], [84.9, 23], [84.6, 43.9], [79, 49.4], [70.74, 49.3],
      [61.1, 40.9], [62.45, 23.35]],
     [[-110, -54.5], [-90, -56], [-52, -54], [-35, -47.6], [-25, -46], [-25, 30.9],
      [-61, 31], [-66, 21], [-69, 6.5], [-84, 3.7], [-98, 3.2], [-114, 6]],
     [[-25, -46], [-14, -43], [-4, -31.8], [24, -31.4], [38, -38.3], [38, 28], [18, 29],
      [-25, 30.9]],
     [[38, -38.3], [46, -39.5], [86.7, -35.2], [89, -24.5], [87, 14.5], [86.2, 43.7],
      [79.2, 50.7], [70.6, 50.2], [58.2, 38.4], [40.2, 36], [38, 28]]],
    lot={'ground': [[-34.62, -49.03], [-24.69, -47.44], [-13.19, -44.3], [-3.33, -33.26],
                [23.67, -32.87], [37.56, -39.72], [45.97, -40.98], [87.91, -36.55],
                [90.48, -24.62], [88.47, 14.56], [87.65, 44.33], [79.77, 52.21],
                [69.98, 51.64], [57.53, 39.79], [39.04, 37.33], [36.9, 29.53],
                [18.07, 30.47], [-24.97, 32.37], [-61.91, 32.47], [-67.4, 21.49],
                [-70.24, 7.76], [-84.16, 5.17], [-97.9, 4.67], [-115.59, 7.77],
                [-111.38, -55.87], [-90.02, -57.47], [-51.7, -55.46]],
     'surface': 'plaza'},
    anchor=[7, -5, 112.1],
)


PLAZA = 3.35
GARDEN = 7.42
LOBBY = 11.46
GLAZE = silvered("7796a5")
SHADE = glass("194458")
BRIGHT = metal("c6c9c6")
STONE = "d0c2a9"


def office(m, east):
    # The projecting, horizontally banded wing changes sides across the court.
    outer = PLACE["replace"][int(east)]
    if east:
        x, y = 7.2, -5.3
        outer = outer[7:] + outer[:7]
        inset = [(30.2, -8.16), (29.67, .05), (26.6, 3.8), (21.85, 6.15),
                 (15.6, 6.87), (9.17, 7.22), (1.8, 6.64)]
    else:
        x, y = -59.7, -24.4
        inset = [(-79.88, -27.69), (-73.5, -30.48), (-67.11, -32.35),
                 (-59.2, -33.66), (-51.88, -33.63), (-46.36, -33.13)]
    n = len(inset)
    body = inset + outer[n:]
    lobby = scale(outer, .9, x, y)
    m.prism(lobby, PLAZA, LOBBY, silvered("7c9599"), False)
    m.prism(outer, LOBBY - .22, LOBBY, BRIGHT, False, bottom=True)
    for j, wall in enumerate(m.walls(lobby)):
        size = wall.length
        facing = (7 <= j <= 11) if not east else (8 <= j <= 12)
        if facing:
            m.column(*wall.xy(.42, .64), PLAZA, .49, LOBBY - PLAZA, "b9b5a9", 7)
            wall.panel(size * .5, PLAZA + .23, size * .86, 6.78,
                       warm("998e78") if j in (8, 10) else glass("576d73"))
            if j == 9:
                wall.box(size * .5, PLAZA, 3.26, .72, 4.87, "494d4c", .36)
                wall.panel(size * .5, PLAZA + .18, 2.98, 4.42, warm("b69f80"), .77)
                m.light(*wall.pt(size * .5, PLAZA + 4.66, 1.38), 7.44, "ffd085")
        if m.detail:
            for i in range(3):
                wall.panel((i + .5) * size / 3, PLAZA, .12, 7.9, "b7bcbc", .17)

    # The tall portion is a single folded screen with narrow full-height fins.
    wing_top, main_top = 99.56, 108.22
    storey = 4.21
    m.prism(outer, LOBBY, wing_top, GLAZE, False)
    m.cap(outer, wing_top, "848989")
    m.prism(body, wing_top, main_top, GLAZE, "656b70")
    for j, wall in enumerate(m.walls(outer)):
        size = wall.length
        wing = j < n - 1
        top = wing_top if wing else main_top
        cols = max(2, round(size / 1.51))
        bay = size / cols
        if wing:
            wall.panel(size * .5, LOBBY, size, wing_top - LOBBY, SHADE, .06)
        else:
            wall.panel(size * .5, LOBBY, size, main_top - LOBBY,
                       silvered(("638999", "7797a9", "658497")[j % 3]), .075)
        for col in range(0, cols, 1 if m.detail else 2):
            s = col * bay
            width = .11 if wing else .24
            if m.detail and not wing:
                wall.box(s, LOBBY, width, .32, top - LOBBY, BRIGHT, .22)
            else:
                wall.panel(s, LOBBY, width * (1 if m.detail else 2),
                           top - LOBBY, BRIGHT, .21)
        for level in range(21 if wing else 23):
            z = LOBBY + level * storey
            if not m.detail and level % 2:
                continue
            if wing:
                wall.panel(size * .5, z, size, .34 if m.detail else .63, BRIGHT, .27)
                if m.detail:
                    wall.panel(size * .5, z + .86, size, .21, "bec7cf", .26)
            elif m.detail:
                wall.panel(size * .5, z, size, .19, "445b68", .12)
            h = (83 * j + 41 * level + (19 if east else 0)) % 113
            if h < 31:
                a = (h + j) % cols
                wall.panel((a + .5) * bay, z + 1.02, bay * .9, 2.63,
                           warm("a4a496" if h % 3 else "798da0"), .145)
    for a, b in zip(inset, inset[1:]):
        w = m.wall(a, b)
        for k in range(3):
            w.panel(w.length * k / 3, wing_top, .19, main_top - wing_top, BRIGHT)
    # Round screened enclosures and the lower mechanical roof, seen from above.
    sides = 24 if m.detail else 12
    m.column(x, y, main_top, 8.33, 3.88, "aba18c", sides, cap="98958d")
    if m.detail:
        m.column(x, y, 112, 7.92, .1, "767a76", sides)
        for wall in m.walls(circle(x, y, 8.33, sides)):
            wall.panel(0, main_top, .13, 3.87, "dad1ba", .08)
        for dx in (-12.68, 12.68):
            m.box(x + dx, y, main_top, 4.9, 5.25, 2.05, "898d8c", top="b6b7ae")
            for dy in (-1.47, 1.47):
                m.box(x + dx, y + dy, main_top + 2.05, 3.6, 1.35, .2, "535859")

def canopy(m):
    # Two gently bowed edge chords narrow above the drop-off. A shallow
    # transverse web joins them, keeping the ground below the canopy open.
    steel = metal("aab9bc")
    near = [(-47, -15, 11.6), (-39, -21, 11.6), (-34, -28, 11.21),
            (-29, -29.88, 10.84), (-22, -28.7, 10.69), (-13, -24.5, 11.3),
            (-6, -19, 11.7), (1.9, -17.92, 11.7)]
    far = [(-48, -14.61, 11.65), (-38, -11.6, 11.85), (-32, -10.12, 11.42),
           (-26.7, -10.03, 11.22), (-20, -8, 11), (-15, 1.86, 11.46),
           (-7, 6.06, 11.75), (2.8, 8.98, 11.6)]
    for chord in (near, far):
        m.rail(chord, .19, steel, 5 if m.detail else 3)
    for i in range(len(near) - 1):
        a, b, c, d = near[i], near[i + 1], far[i + 1], far[i]
        m.quad(a, b, c, d, silvered("9db2b5"))
        if m.detail:
            for j in range(6):
                t = j / 6
                left, right = along(a, b, t), along(d, c, t)
                m.beam(left, right, .079, steel, 3)
                for u, v in ((a, b), (d, c)):
                    p, q = along(u, v, t), along(u, v, t + 1/6)
                    r = (q[0], q[1], q[2] - .81)
                    m.beam(p, r, .057, "74868b", 3)
    if m.detail:
        for chord in (near, far):
            m.rail([(x, y, z - .81) for x, y, z in chord], .11, steel, 4)
        m.light(-26, -20, 8.8, 5.9, "efd6ad")
        m.light(-27, -13, 6.4, 8.6, "efcb91")


def apartments(m):
    # Deep cream window reveals on the entrance side give way to a stack of
    # bowed turquoise balcony fronts overlooking the water to the south.
    ring = [(64.4, 19.3), (68.4, 15.87), (73.7, 16.1), (77.13, 17.3),
            (81.6, 20.04), (83.6, 25.41), (83.22, 42.52), (78.4, 48.1),
            (70.7, 48.62), (62.03, 40.49), (62.6, 23.96)]
    ledge = [(62.6, 22), (64.3, 14.15), (68.5, 11.48), (73.81, 12.12),
             (78.13, 13.94), (82.18, 17.4), (84.7, 22.98), (84.86, 40.66)]
    inner = [(64.8, 22.5), (66.7, 17.01), (69.16, 15.44), (73.53, 15.97),
             (77, 17.57), (80, 20.66), (81.55, 24.2), (81.43, 40.72)]
    ivory = "dfd4c1"
    m.prism(ring, GARDEN, 94.06, ivory, "adab9f")
    for j, wall in enumerate(m.walls(ring)):
        if j < 6:
            wall.panel(wall.length / 2, GARDEN, wall.length, 83.27, glass("44555c"), .06)
            continue
        n = max(1, round(wall.length / 7.56))
        step = wall.length / n
        for i in range(n):
            s = step * (i + .5)
            for f in range(5):
                z = 11.82 + f * 16.18
                width = (3.55 if i % 2 == 0 else 1.93)
                wall.panel(s, z, width + .51, 14.07, "877e70")
                wall.panel(s, z + .33, width, 13.6, glass("586568"), .095)
                if m.detail:
                    wall.panel(s - width * .75, z + .28, .27, 13.58, "706d66", .13)
                    for k in range(1, 4):
                        wall.panel(s, z + k * 3.4, width, .36, "bbb4a9", .17)
                if (j + f + i) % 9 == 0:
                    wall.panel(s, z + 3.7, width, 2.95, warm("938674"), .14)
    step = 4.02
    for f in range(0, 20, 1 if m.detail else 2):
        z = GARDEN + 4.15 + f * step
        for a, b in zip(ledge, ledge[1:]):
            m.quad((*a, z), (*b, z), (*b, z + .64), (*a, z + .64), "86b8af")
            m.quad((*a, z + .64), (*b, z + .64), (*b, z + 1.47),
                   (*a, z + 1.47), silvered("709da1"))
        if m.detail:
            for j in range(len(ledge) - 1):
                p, q, v, u = ledge[j], ledge[j+1], inner[j+1], inner[j]
                m.quad((*p, z), (*q, z), (*v, z), (*u, z), "905e41")
                m.quad((*p, z + .52), (*q, z + .52), (*v, z + .52),
                       (*u, z + .52), "dacdba")
            if f % 7 == 1:
                m.wall(ring[2], ring[3]).panel(1.74, z + .74, 1.88, 2.74,
                                               warm("8e8774"), .19)
    m.prism(scale(ring, .88, 73, 31), 94.06, 95.4, ivory, "b3aea1")
    m.box(73, 30.2, 95.4, 10.21, 12.5, .9, "b5b2aa")
    m.prism([(50.2, 28.1), (63.91, 23.3), (65.23, 37.32), (55, 36.73)],
            GARDEN, 15.62, "d0c5ae", "b8b1a2")
    m.box(56.5, 25.76, GARDEN, 6.94, 1.1, 6.5, glass("474f51"), -.34)
    m.box(56.5, 24.48, 10.51, 8.58, 3.4, .26, metal("67605a"), -.34)
    if m.detail:
        m.box(56.26, 25.05, GARDEN, 2.76, .39, 3.14, warm("a99169"), -.34)
    m.light(55.96, 23.88, 9.82, 4.26, "ffcb87")

def park(m):
    # The west drive climbs to the main slab. The pool terrace is another
    # four metres higher. The two levels retain their exposed south edges.
    west, center, east = PLACE["replace"][3:]
    lawn, paving = "809657", "c2bbae"
    # Trim a wedge from the retaining wall for the sloping entry ramp.
    low = [(-113, -9.125), (-113.8, 2.975)]
    high = [(-91, -6.64), (-91, 1.72)]
    m.prism(west + [low[1], high[1], high[0], low[0]], 0, PLAZA, STONE, lawn)
    m.quad((*low[0], .05), (*high[0], PLAZA + .06), (*high[1], PLAZA + .06),
           (*low[1], .05), paving)
    m.prism(center, 0, PLAZA, STONE, lawn)
    m.prism(east, 0, GARDEN, STONE, "9ca367")
    forecourt = [high[0], (-81.8, -7.2), (-62, -8), (-49, -10),
                 (-40, -15.6), (-35, -21.24), (-30.1, -25.7), (-15.7, -24.6),
                 (-9, -11.7), (-20.5, .54), (-38.34, 6.4), (-54, 4.19),
                 (-75.94, .75), high[1]]
    m.cap(forecourt, PLAZA + .06, paving)
    # Tree-lined upper approach to the separate residential lobby.
    m.cap([(-33, 2), (-26, -1), (-11, 7.4), (6, 14.7), (25, 17.1),
           (30, 18.41), (30, 22.78), (5, 20.2), (-16, 13.22)], PLAZA + .084, paving)
    for i in range(18):
        m.box(30.22 + (i + .5) * .439, 20.66, PLAZA, .439, 4.38,
              (GARDEN - PLAZA) * (i + 1) / 18 + .086, "bcb39d")
    m.cap([(38, 18.45), (52, 17.29), (60.2, 21.35), (53.84, 28.5), (40.4, 25.94)],
          GARDEN + .138, paving)
    m.column(-30, -11.6, PLAZA + .06, 4.26, .12, "aaa399", 14, cap=water("4f878f"))
    for x, y, w, d in [(-91, -2, 6.3, 1.04), (-82, -2.79, 6.2, 1.22),
                        (-73, -3.21, 6.11, 1.26)]:
        m.box(x, y, PLAZA + .06, w, d, .1, "988a73", -.066, top=water("537878"))
    # Reflecting basin and the two rows of oaks above the retaining wall.
    m.prism([(-43, -39.7), (-30, -39.82), (-15, -32.2), (-20, -27.22),
             (-33.62, -29.6)], PLAZA, PLAZA + .16, "817d68", water("46635e"))
    for j in range(2):
        for i in range(7):
            x = -37.2 + i * 3.36
            y = -37.64 + i * 1.04 + 3.22 * j
            if m.detail:
                m.column(x, y, PLAZA, 1.14, .24, "948973", 8, cap="66573c")
            m.tree(x, y, PLAZA + .24, 5.5 + (i * 3 + j) % 4, "oak")
            if i % 3 == 0 and j == 0:
                m.light(x, y, PLAZA + 1.12, 4.83, "ffbf68")
    if m.detail:
        # Pale paths follow the upper face of the garden's buttressed wall.
        walk = [(-106, -10), (-96, -21), (-90, -35), (-82, -46),
                (-59, -45), (-42, -41), (-33, -41), (-21, -37),
                (-12, -29), (6, -26), (20, -25), (27, -23),
                (33, -16), (35.7, -6), (35.63, 15), (30.3, 21.14)]
        for a, b in zip(walk, walk[1:]):
            w = m.wall(a, b)
            w.box(w.length / 2, PLAZA, w.length + .41, 1.89, .08,
                  "b0a990", top="c0b699")
        for x, y in [(-94, -14), (-86, -42), (-54, -43), (-11, -25), (9, -23)]:
            m.light(x, y, PLAZA + .91, 3.01, "ddbe86")
        m.light(66.5, -6.1, GARDEN + .86, 7.3, "67adcf")
    m.prism([(-52, 17.6), (-41.63, 8.66), (-26, 8.83), (-17.5, 12.03),
             (1.5, 17.32), (13.2, 24.65), (-10, 24.44), (-34, 20.74)],
            PLAZA, PLAZA + .21, "9e9178", "8b9d5b")
    m.prism([(42.2, -27.92), (72.62, -29.5), (82.13, -19.96), (82.9, 18.7),
             (48.01, 24.41), (42.12, 11.32)], GARDEN, GARDEN + .09, STONE)
    pool = [(61, -21), (73, -23), (79.6, -15.7), (79.57, 13.83),
            (65.01, 14.1), (62.96, 7.83), (59.72, 3.01), (56.32, .24),
            (55.3, -5.73), (57, -14.1)]
    m.prism(pool, GARDEN + .09, GARDEN + .2, "e1d3ba", water("3c99b6"))
    for i in range(4):
        m.box(48.8, -15.4 + i * 7.4, GARDEN + .09, 4.12, 5.81, .27,
              "ad9f85", top="8b7f6a")
    if not m.detail:
        return
    for i in range(7):
        m.box(51.8, -15 + i * 4.24, GARDEN + .09, 2.26, .9, .49, "d1c4a6")
    # The walls on the golf side retain the garden with repeated buttresses.
    for wall in m.walls(west)[:4] + m.walls(center)[:4] + m.walls(east)[:2]:
        n = max(1, round(wall.length / 6.51))
        for i in range(n):
            u = (i + .5) * wall.length / n
            h = GARDEN if wall.a[0] >= 38 else PLAZA
            m.beam(wall.pt(u, .2, 1.04), wall.pt(u, h, .11), .35, "bbb29d", 4)
    for x, y in [(-99, -35), (-97, -24), (-74, -44), (-49, -45), (-50, 14),
                 (-42, 23), (-12, 18), (-2, 24), (18, 19), (29, 17), (27, -24)]:
        m.tree(x, y, PLAZA, 6.17, "oak")
    for x, y in [(46, -29), (53, -24), (69, -31), (48, 18), (43, -14)]:
        m.tree(x, y, GARDEN, 6.64, "oak")


def build(m):
    park(m)
    office(m, False)
    office(m, True)
    canopy(m)
    apartments(m)
