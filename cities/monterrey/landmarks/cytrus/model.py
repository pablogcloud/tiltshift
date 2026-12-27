"""Torre Cytrus · Parque Arboleda, Avenida del Roble."""
from art import glass, metal, silvered, warm, room_window

# The long front looks north. The retail apron stops before the arcade.
FOOT = [[-23.1, -22.2], [-11, -22.2], [-9, -23.55], [13, -23.55],
        [23.8, -21.42], [24.2, 13.8], [7, 14.8], [3, 11.8],
        [-3, 11.8], [-6, 15.7], [-18, 13.9], [-23.1, 10]]
PLACE = dict(
    name="Torre Cytrus",
    at=[-100.3569167, 25.6496643],
    angle=180,
    group="building",
    view=[0, -3, 30, 18.67, 58, 148],
    detail=80,
    replace=[FOOT],
    clear=[[[-24.3, -23.5], [-11.5, -23.5], [-9.5, -24.8], [13.3, -24.8], [25.1, -22.5], [25.5, 15], [6.8, 16], [2.7, 13], [-2.4, 13], [-5.6, 17], [-18.4, 15.2], [-24.3, 10.6]]],
    anchor=[.4, -4, 61.6],
)

SPANDREL = "b7b6a9"
BLADE = metal("dedcd4")
GLAZE = glass("445966")
BAY = silvered("738891")
CROWN = "cccbc1"
DARK = "363f45"

# Folded glass corners along the inner passage frame the rear stair core.
BACK = [(23.8, -2), (21.54, .25), (21.54, 5.47), (23.8, 8.1),
        (23.8, 13.3), (17, 13.3), (9, 15), (5, 15), (4, 11.45),
        (-3.27, 11.45), (-4.55, 15.81), (-18, 13), (-22.32, 9.8)]
FRONT = [(-22.32, -21.72), (-11, -21.72), (-10.19, -23.34),
         (11.47, -23.34), (17, -22.82), (21, -22.06), (23.8, -21.3)]
TERRACE = [(-19.6, -18.84), (-9, -18.84), (-7, -20.02),
           (11, -20.02), (17, -19.56), (21.78, -18.5), (21.78, -3.57)]
PH = [(-22.32, -11.8), (-14, -11.8), (11, -10.78), (23.8, -11.8)]


def lobby(m):
    m.prism(FOOT, 0, 8.3, "635f56", "aca797")
    for i, w in enumerate(m.walls(FOOT)):
        n = max(1, round(w.length / 4.3))
        for j in range(n):
            s = (j + .5) * w.length / n
            w.panel(s, .19, w.length / n - .37, 7.86, GLAZE)
            w.panel(s, 4.13, w.length / n - .34, .49, DARK, .1)
            if m.detail:
                w.panel(s, .18, .09, 7.88, BLADE, .17)
        if i == 2:
            w.box(10.31, 4.21, 15.4, 3.12, .3, DARK, 1.55, top=CROWN)
            for x in (6, 8, 10, 12, 14):
                w.panel(x, .12, 1.85, 3.51, warm("928672"), .22)
                if m.detail:
                    w.panel(x, .16, .075, 3.48, BLADE, .28)
                    m.light(*w.pt(x, 3.8, 1.66), 2.22, "ffe3af")
            for x in (3, 17.6):
                m.column(*w.xy(x, 2.28), 0, .21, 4.21, SPANDREL, 8)


def curtain(m, ring, low, count, step):
    high = low + count * step
    m.prism(ring, low, high, BAY, "8c8c81")
    for index, w in enumerate(m.walls(ring)):
        width = w.length
        n = max(1, round(width / 1.7))
        # Extend the reflective glazing around the west notch. On the
        # upper terrace the horizontal shade becomes a parapet.
        for j in range(count):
            z = low + j * step
            w.panel(width / 2, z, width, 1.24, SPANDREL, .052)
            w.panel(width / 2, z + 1.23, width, step - 1.23, GLAZE, .061)
            if m.detail:
                w.panel(width / 2, z + 1.12, width, .086, BLADE, .124)
                for k in range(n):
                    s = (k + .5) * width / n
                    w.panel(s, z + 1.26, width / n - .079, step - 1.32,
                            room_window("566b75", *w.pt(s, z)), .092)
        if m.detail:
            for k in range(n):
                w.panel(k * width / n, low, .074, high - low, "39464e", .15)
        if width > 5 and index < 6:
            for k in range(1, n, 3):
                w.box(k * width / n, low, .16, .31, high - low, BLADE, .19)
        if m.detail or width > 4:
            w.panel(width / 2, high - .43, width, .43, CROWN, .2)


def build(m):
    lobby(m)
    curtain(m, FRONT + BACK, 8.3, 10, 4.16)
    curtain(m, TERRACE + BACK, 49.9, 1, 4.15)
    curtain(m, PH + BACK, 54.05, 1, 4.28)
    # Pale brows step twice toward the set-back mechanical deck.
    for y, z, w in [(-22.28, 49.9, 42.6), (-18.94, 54.05, 38.83)]:
        m.box(1, y, z, w, .18, .65, CROWN)
        if m.detail:
            for j in range(20):
                m.box(1 - w / 2 + (j + .5) * w / 20, y, z + .65,
                      w / 20 - .06, .095, .56, glass("83979a"))
    m.box(.45, -4.74, 58.33, 11.12, 10.42, 3.27, CROWN, top="aca694")
    for x in (-12.3, 13):
        m.box(x, 2.27, 58.33, 8.36, 7.5, 1.39, "8c897f", top="6c736d")
        if m.detail:
            for j in range(6):
                m.box(x, -.9 + 1.17 * j, 59.72, 8.45, .54, .21, BLADE)
    if m.detail:
        for j in range(8):
            m.box(.45, -10, 58.64 + .31 * j, 9.41, .13, .18, "747974")
