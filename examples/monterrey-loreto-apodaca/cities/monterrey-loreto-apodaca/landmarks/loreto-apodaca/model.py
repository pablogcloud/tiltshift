"""Loreto Apodaca Tower · staggered glazing above the two-level Concordia arcade."""
from art import glass, lit, metal, silvered, warm, water


PLACE = dict(
    name='Loreto Apodaca Tower',
    at=[-100.19167238, 25.76788378],
    angle=-35.3,
    group='building',
    view=[6.52, -8.39, 25.44, 18.66, 56, 5.3],
    detail=85,
    replace=[[[-26.35, -25.66], [-8.88, -25.66], [-7.45, -2.68], [36.98, -4.25], [37.1, 13.44],
      [-24.24, 14.06]],
     [[-10.7, -39.42], [26.74, -39.42], [36.7, -33.27], [36.7, -5.45], [21.91, -5.0],
      [18.4, -17.95], [12.15, -21.18], [-10.7, -27.02]]],
    lot={'ground': [[-28.32, -26.63], [-12.31, -41.47], [27.86, -41.53], [38.83, -33.35],
                [40.21, -5.34], [39.3, 15.85], [-26.1, 16.25]],
     'surface': 'plaza'},
    anchor=[4, 6, 64.2],
)


HIGH, SHOPS = PLACE["replace"]
WHITE, PALE, CORE = "e7e6df", "d9d9d5", "4c4c4d"
STONE, MULLION, SILL = "afada6", "273039", "b3b6b4"
BASE = 9.72
RISE = 3.22
TOP = BASE + RISE * 16
SHOP = glass("223541")
BALUSTRADE = silvered("748688")
LIGHTS = (warm("c39f6e"), warm("e8d6a9"))
PANE = (glass("223447"), glass("19283a"), glass("263951"), silvered("415060"))


def apartment(m, wall, k):
    # Stagger the white infills horizontally within each structural bay.
    # At distance pair the storeys, keeping the broken vertical rhythm.
    length = wall.length
    cut = (3.49, .22, .23, .23, .17, .26)[k]
    end = (.26, .09, .24, 3.47, .21, .18)[k]
    if k in (0, 3):
        w = cut if k == 0 else end
        s = w / 2 if k == 0 else length - w / 2
        wall.box(s, 8.82, w, .42, TOP - 8.51, CORE, .15)
    count = round((length - cut - end) / (3.02 if m.detail else 4.55))
    pitch = (length - cut - end) / count
    step = 1 if m.detail else 2
    for j in range(0, 16, step):
        z = BASE + j * RISE + .14
        h = RISE * step - (.33 if m.detail else .69)
        for i in range(count):
            q = i * 43 + j * 29 + i * j * 7 + k * 11
            variant = (q + (q // 17) * 5 + j * j * 3 + i * 31) % 13
            width = pitch * (.857 if variant < 2 else .398 if variant < 8 else .562)
            offset = (pitch - width) * (.39 if variant % 2 else -.39)
            pos = cut + pitch * (i + .5) + offset
            lamp = (q * 11 + i * 17 + 3 * j * j) % 29
            color = LIGHTS[lamp % 2] if lamp < 4 else PANE[(q // 11) % 4]
            wall.panel(pos, z, width, h, color, .08)
            if m.detail:
                wall.panel(pos, z + .87, width, .083, MULLION, .15)
                if width > 1.64:
                    wall.panel(pos + .11, z, .109, h, MULLION, .17)
        if m.detail:
            wall.panel(length / 2, z + h, length, .083, SILL, .06)


def tower(m):
    m.prism(HIGH, BASE - .52, TOP + .69, WHITE, "b4b5ae", bottom=True)
    for k, wall in enumerate(m.walls(HIGH)):
        apartment(m, wall, k)
        n = wall.length
        wall.box(n / 2, TOP + .65, n, .47, .25, WHITE)
        if m.detail:
            wall.panel(n / 2, BASE - .59, n, .19, SILL, .06)
    # Rooftop stair heads and lift equipment lie behind the low perimeter rim.
    for x, y, w, d, a in ((-16.7, -12.1, 8.3, 15.12, -.055),
                          (-9.9, 6.2, 9.12, 6.21, -.011),
                          (23.5, 5.9, 14.1, 8.2, -.011)):
        m.box(x, y, TOP + .67, w, d, 1.89 if x < 0 else 2.29, "c4c4be", a, PALE)
        if m.detail and x < 0:
            for r in (-1, 1):
                m.box(x + 1.81 * r, y, TOP + 2.56, 2.3, 3.13, .34, "878886", a)
    if m.detail:
        # Photovoltaic rows behind the parapet, clear of the lift screens.
        for x, y, n in ((4.6, 7.21, 6), (-16.75, -.42, 4), (27.5, -1, 6)):
            for j in range(n):
                for r in (0, 1):
                    t = x + (j - (n - 1) / 2) * 2.03
                    m.box(t, y + r * 1.55, TOP + .69, 1.92, 1.43, .38, "374353")
        for x in (-18, 10, 34):
            m.box(x, 10.15, TOP + .64, .38, .38, 1.79, SILL)
            m.box(x, 10.15, TOP + 2.42, .28, .28, .24, lit("da6743"))
        for x in (-2.3, 3.6, 9.5, 15.4):
            m.box(x, 2.78, TOP + .68, 4.26, 2.12, .74, "858689", top=STONE)
            for j in (-1, 1):
                m.column(x + j, 2.78, TOP + 1.42, .71, .14, MULLION, 8)


def storefront(m, wall, z, h, n, entry=False):
    width = wall.length / n
    for i in range(n):
        mid = (i + .5) * width
        door = entry and i == 1
        wall.panel(mid, z, width - .23, h, warm("ad9978") if door else SHOP, .055)
        if m.detail:
            wall.panel(mid, z + h - .67, width - .31, .13, MULLION, .15)
            for x in (-.25, 0, .25):
                wall.panel(mid + x * width, z, .13, h, MULLION, .14)
            if door:
                for side in (-1, 1):
                    wall.panel(mid + side * .25, z + .82, .06, 1.16, SILL, .19)
        if door:
            m.light(*wall.pt(mid, z + h - .5, .57), 6.67, "ffbd89")


def gallery(m):
    # The shopfronts sit behind deep open galleries facing the forecourt.
    inset = [(-24.01, -23.17), (-11.08, -23.17), (-9.57, -.28),
             (34.61, -1.94), (34.74, 13.37), (-21.98, 13.93)]
    m.prism(inset, 0, BASE - .51, STONE, False)
    m.prism(HIGH, 4.17, 4.69, WHITE, PALE, bottom=True)
    m.prism(HIGH, 0, .18, STONE, "c1bfb9")
    for k, (rear, wall) in enumerate(zip(m.walls(inset), m.walls(HIGH))):
        n = (2, 4, 7, 3, 9, 6)[k]
        w = wall.length / n
        if k == 4:
            rear.panel(rear.length * .5, .18, rear.length - 1.13, 3.65, CORE, .09)
            rear.row(n, 5.02, 3.71, 4.84, SHOP, out=.085)
            if m.detail:
                for i in range(5):
                    rear.panel(.67 * rear.length, .51 + i * .68, 23.4, .28, "686866", .22)
        else:
            storefront(m, rear, .18, 3.96, n, k in (1, 3))
            storefront(m, rear, 4.7, 4.13, n)
            wall.box(wall.length / 2, 4.69, wall.length, .14, 1.03, BALUSTRADE, -.16)
            if m.detail:
                wall.box(wall.length / 2, 5.7, wall.length, .17, .084, MULLION, -.16)
        for i in range(n):
            wall.box(.51 + i * w, .18, .76, .91, 9.08, STONE, -.57)
            if m.detail and i % 2 == 0 and k < 4:
                wall.box(w * (i + .5), 4.06, .61, .26, .14, lit("ffe4ba"), -1.08)
                wall.box(w * (i + .5), 9.08, .61, .26, .14, lit("ffe4ba"), -1.08)

def forecourt(m):
    m.prism(PLACE["lot"]["ground"], 0, .09, "c1bdb5")
    m.prism(SHOPS, 0, 4.46, "8b8a85", False)
    m.prism(SHOPS, 4.45, 5.27, WHITE, "c6c1ae")
    for j, wall in enumerate(m.walls(SHOPS)):
        n = round(wall.length / 6.42)
        if j != 3:
            storefront(m, wall, .13, 3.87, n, j == 0)
            wall.box(wall.length / 2, 3.93, wall.length, 1.17, .41, PALE, .38)
        if j in (0, 1, 2, 7):
            wall.box(wall.length / 2, 5.26, wall.length, .19, .91, BALUSTRADE, -.23)
            if m.detail:
                for i in range(n):
                    wall.box((i + .5) * wall.length / n, 5.27,
                             .86 * wall.length / n, 1.23, .4, "8e8a7c", -1.55)
                    wall.box((i + .5) * wall.length / n, 5.65,
                             .81 * wall.length / n, 1.03, .41, "6e8255", -1.55)
    # Garden pergola above the street shops. Keep the recessed entry clear.
    m.box(3.8, -32.31, 5.27, 17.2, 4.97, .13, PALE)
    m.box(3.8, -32.31, 5.4, 16.63, 4.45, .05, water("54a1a0"))
    m.light(3.8, -32.31, 5.49, 8.42, "69bcba")
    if m.detail:
        for i in range(6):
            x = -1.17 + i * 2.16
            m.box(x, -36.43, 5.27, 1.18, 2.13, .22, "9d8b70", top=PALE)
            m.box(x, -37.16, 5.48, 1.18, .58, .33, WHITE)
    for dx in (-3, 3):
        for dy in (-3, 3):
            m.box(28.5 + dx, -20 + dy, 5.27, .26, .26, 3.13, CORE)
    if m.detail:
        for j in range(10):
            m.box(25.08 + j * .76, -20, 8.37, .4, 7.18, .29, "9c856c")
    else:
        m.box(28.5, -20, 8.37, 7.2, 7.2, .29, "9c856c")
    for x, y in ((-5.1, -34.9), (13.2, -33.5), (21.6, -24.7), (31.5, -12.2)):
        m.box(x, y, 5.22, 2.84, 2.25, .53, "817c72", top="818459")
        m.tree(x, y, 5.72, 3.24)
    m.box(5.2, -13.6, .095, 8.33, 3.86, .31, "a9a8a1")
    m.box(5.2, -13.6, .38, 7.64, 3.24, .14, "6d7a7b")
    m.box(4.3, -13.6, .48, 3.81, 1.42, .76, PALE)
    m.light(4.3, -13.6, 1.44, 6.87, "ffe1ab")
    if m.detail:
        for y in (-9.34, -19.03):
            for x in (-2.4, 13.4):
                m.box(x, y, .09, 2.37, 2.37, .49, STONE, top="7c815a")
                m.tree(x, y, .54, 4.64)


def build(m):
    forecourt(m)
    gallery(m)
    tower(m)
