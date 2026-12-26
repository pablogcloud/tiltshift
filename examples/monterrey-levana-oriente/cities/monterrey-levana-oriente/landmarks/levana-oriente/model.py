"""Levana Oriente in Santa Engracia · twin terrace recesses and the brick service spine."""
from art import glass, metal, silvered, warm


PLACE = dict(
    name='Levana Sky Homes · Torre Oriente',
    at=[-100.35084749, 25.65233712],
    angle=-3.1,
    group='building',
    view=[-4.05, 3.86, 59.99, 18.33, 56, -26],
    detail=84,
    replace=[[[-23.27, -11.12], [23.27, -11.12], [23.27, 3.22], [15.0, 3.22], [15.0, 9.28],
      [5.1, 9.28], [5.1, 11.14], [-5.1, 11.14], [-5.1, 9.28], [-15, 9.28], [-15, 3.22],
      [-23.27, 3.22]]],
    lot={'ground': [[-24.81, -12.89], [24.81, -12.89], [24.81, 4.91], [16.74, 4.91],
                [16.74, 10.94], [6.74, 10.94], [6.74, 13.21], [-6.74, 13.21], [-6.74, 10.94],
                [-16.74, 10.94], [-16.74, 4.91], [-24.81, 4.91]],
     'surface': 'plaza'},
    anchor=[0, 5.4, 119.4],
)


# The residential front overlooks the trees. The service shoulders step back
# on the opposite side. The lobby and the lift room rise at different offsets.
SPAN, EAVE, LIFT = 23.27, 116.6, 119.38
SILL, PITCH = 7.56, (EAVE - 8.34) / 28
OFFSET, SEED = -.26, 5
LIGHT, SHELL, SHADE = "eee6d6", "e1d6be", "b6a68e"
SLATE, SHAFT = "535251", "42413d"
TILE, OCHRE, EDGE = "b26341", "cd8060", "8d523b"
BRONZE = metal("84725f")
RAIL = silvered("496466")
TINT = (glass("244546"), glass("225254"), glass("356260"), glass("264a4d"))
GOLD = (warm("d6b58d"), warm("c9ad8b"))
BODY = [(-SPAN, -8.59), (SPAN, -8.59), (SPAN, 3.03), (14.85, 3.03),
        (14.85, 9.13), (5, 9.13), (5, 11), (-5, 11), (-5, 9.13),
        (-14.85, 9.13), (-14.85, 3.03), (-SPAN, 3.03)]


def window(i, k):
    t = (i * i * 3 + i * (11 + k) + k * 7 + SEED * 6) % 43
    return GOLD[t % 2] if t < 5 else TINT[t % 4]


def arrival(m):
    # Pair of deep, shaded foyers connected around the lift core.
    m.prism(BODY, 0, SILL, TINT[0], False)
    for k, w in enumerate(m.walls(BODY)):
        count = max(1, round(w.length / 3.44))
        bay = w.length / count
        for j in range(count):
            x = (j + .5) * bay
            w.panel(x, .18, bay - .17, SILL - .24, window(3 + k, j), .08)
            if m.detail:
                w.panel(x, .2, .13, SILL - .29, SHAFT, .18)
        w.panel(w.length / 2, 4.35, w.length, .16, SHADE, .23)
    for i in (-2, -1, 0, 1, 2):
        m.box(i * (SPAN - 1.83) / 2, -8.84, 0, .78, 1.69, SILL, SHELL)
    # The entrance faces the internal forecourt on the service side.
    m.box(0, 11.7, 4.08, 10.9, 2.38, .33, SHADE, top=SHELL)
    m.box(0, 11.26, .07, 7.5, .54, 3.91, SLATE)
    for sign in (-1, 1):
        m.box(1.58 * sign, 11.55, .12, 2.95, .18, 3.55, GOLD[0])
        m.box(sign * 4.69, 12.38, 0, .33, .42, 4.12, BRONZE)
        m.light(sign * 3.41, 12.37, 3.75, 6.1, "ffca8e")
        if m.detail:
            m.box(1.58 * sign, 11.67, .1, .1, .09, 3.61, SLATE)
            m.box(13.83 * sign, 9.85, 0, 3.6, .97, .47, SHADE)
            m.box(13.83 * sign, 9.85, .47, 3.43, .85, .61, "5c7752")
    m.box(0, -10.24, SILL - .49, SPAN * 2, 3.51, .62, SHELL)
    m.light(OFFSET, -9.86, 4.19, 8, "ffcb94")


def front(m):
    w = m.wall((-SPAN, -8.59), (SPAN, -8.59))
    size = w.length
    # Broad outer panes alternate with two long, shaded balcony slots.
    marks = [-SPAN + 2.36, -.537 * SPAN, -.11 * SPAN, .11 * SPAN, .537 * SPAN, SPAN - 2.36]
    for idx, (a, b) in enumerate(zip(marks, marks[1:])):
        terrace = idx in (1, 3)
        start, width = a + SPAN, b - a
        center = start + width / 2
        full = EAVE - SILL - .55
        if not terrace:
            w.box(center, SILL, width, 1.73, full, TINT[1], .84)
        for i in range(0, 28, 1 if m.detail else 2):
            z = SILL + i * PITCH
            h = PITCH * (1 if m.detail else 2)
            depth = .07 if terrace else 1.79
            w.panel(center, z + .25, width - .27, h - .33, window(i, idx), depth)
            if terrace:
                w.panel(center, z + .24, width - .24, 1.21, RAIL, 2.49)
                if m.detail:
                    w.box(center, z, width, 2.8, .24, OCHRE, 1.35, top=SHADE)
                    w.panel(center, z + 1.43, width - .22, .08, BRONZE, 2.62)
                    for part in (-1, 1):
                        w.panel(center + part * width * .28, z + .25, .12, 1.17, BRONZE, 2.59)
                else:
                    w.panel(center, z, width, .48, OCHRE, 2.63)
            else:
                w.panel(center, z, width, .27 if m.detail else .54, SHAFT, 1.86)
                if m.detail:
                    w.panel(center, z + .33, width - .12, .61, RAIL, 1.94)
            if m.detail:
                w.panel(center, z + .26, .1, h - .46, SLATE, depth + .09)
                if idx in (0, 4):
                    w.panel(center + width * .26, z + .29, .084, h - .32, SHAFT, depth + .11)

    for j, x in enumerate(marks):
        if j in (0, 5):
            continue
        m.box(x, -10.08, SILL, .94, 3.29, EAVE - SILL, TILE)
        if m.detail:
            m.box(x - .35, -11.74, SILL, .19, .15, EAVE - SILL, OCHRE)
    for sign in (-1, 1):
        m.box(sign * (SPAN - 1.1), -10.13, SILL - .12, 2.41, 3.27, EAVE - SILL + .12, SHELL)
    m.box(0, -10.32, EAVE - .87, 2 * SPAN, 3.53, .87, LIGHT)


def back(m):
    # The slender brick service tower at center faces the internal access.
    height = EAVE - SILL
    m.box(0, 10.1, SILL, 10.41, 2.36, height, TILE, top=EDGE)
    for side in (-1, 1):
        m.box(5.02 * side, 10.17, SILL, .68, 2.34, height, OCHRE)
        m.box(9.58 * side, 9.25, SILL, .27, .38, height, LIGHT)
    for i in range(0, 28, 1 if m.detail else 2):
        z = SILL + i * PITCH
        h = PITCH * (1 if m.detail else 2)
        m.box(0, 11.33, z + .53 * h, 10.32, .22, .21 * h, SHAFT)
        for side in (-1, 1):
            m.box(side * 5.24, 10.23, z + .53 * h, .36, 2.49, .21 * h, TINT[0])
            m.box(side * 6.42, 9.23, z + .53 * h, 2.39, .17, .21 * h, TINT[0])
            m.box(side * 11.85, 9.16, z + .63, 3.28, .18, h - .8, window(i, side + 6))
            if m.detail:
                m.box(side * 11.85, 9.23, z + .56, 3.84, .46, .19, LIGHT)
                m.box(side * 11.85, 9.36, z + .65, .18, .09, h - .87, SHELL)
                m.box(side * 16.43, 3.09, z + .63, 1.42, .14, h - .85, TINT[0])
                m.box(side * 14.87, 5.71, z + .62, .12, 3.83, h - .78, TINT[2])
                m.box(side * 14.83, 5.71, z + .53, .36, 4.12, .12, LIGHT)


def roof(m):
    # A flush residential parapet and the short overrun of the service spine.
    for wall in m.walls(BODY):
        wall.box(wall.length / 2, EAVE - .39, wall.length, .22, .64, SHELL)
    m.box(OFFSET, 5.25, EAVE, 10.34, 10.46, LIFT - EAVE, TILE, top=SHADE)
    m.box(OFFSET, 4.47, LIFT - .02, 7.65, 4.84, .14, SHAFT)
    if not m.detail:
        return
    for side in (-1, 1):
        x = side * 10.05 + OFFSET
        m.box(x, 3.08, EAVE, 4.71, 7.93, 1.09, SHADE, top=SLATE)
        for j in range(3):
            m.column(x, .62 + j * 2.55, EAVE + 1.09, 1.01, .34, SHADE, 8, cap=SHAFT)
        m.box(OFFSET + side * 5.18, 5.24, EAVE + .72, .18, 6.75, 1.68, EDGE)
        for y in (3.27, 4.9, 6.53):
            m.box(OFFSET + side * 5.28, y, EAVE + .86, .18, 1.22, 1.38, SLATE)


def build(m):
    arrival(m)
    m.prism(BODY, SILL, EAVE, SHELL, SHADE)
    front(m)
    back(m)
    roof(m)
