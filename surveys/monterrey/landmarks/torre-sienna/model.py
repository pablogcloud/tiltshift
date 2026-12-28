"""Torre Sienna, Monterrey, Nuevo León."""
from art import curtain, glass, metal


PLACE = dict(
    name="Torre Sienna",
    at=[-100.3159705, 25.6377013],
    angle=-21.2,
    group="building",
    view=[0, 0, 39, 18.09, 53, 42],
    detail=90,
    replace=[[[-20, -11], [17, -11], [17, -2], [20, -2], [20, 10], [-20, 10]]],
    clear=[[[-21, -12], [18, -12], [18, -3], [20.6, -3], [20.6, 10.6], [-21, 10.6]]],
    anchor=[0, 0, 89.4],
)


PIER = "b9ad97"
SOFFIT = "807766"
DARK = metal("363338")
GLASS = curtain("304258")


def build(m):
    # The lower galleries recede behind two open ledges toward Fundadores.
    m.box(-1.8, -4.5, 0, 35.8, 9, 13, glass("355058"))
    m.box(18, -0.9, 0, 3.8, 1.8, 13, glass("355058"))
    for z in (0, 4.7, 8.8, 12.6):
        m.box(-2, -9.5, z, 36, 3, 0.42, PIER)
    for x in range(-17, 14, 6):
        m.box(x, -10.1, 0, 0.85, 0.95, 12.6, PIER)
        if m.detail:
            m.box(x + 1.1, -9.08, 0.4, 0.14, 0.18, 12.2, DARK)
            for z in (5.2, 9.3):
                m.box(x, -10.75, z, 5.9, 0.12, 1, glass("648383"))
    for x in (-12, 0, 12):
        m.light(x, -10, 4, 6, "ffdfa2")
    m.box(0, 4.8, 0, 39.2, 9.6, 13, SOFFIT)
    for z in (4, 7.5, 11):
        m.box(0, 9.64, z, 37, 0.18, 1.45, DARK)
    # Offset rear blade, with a narrower indigo box on the street side.
    m.box(0, 4.7, 13, 39.6, 9.8, 75.1, GLASS, top=SOFFIT)
    m.box(-0.7, -5.4, 13, 34.6, 10.4, 69.3, GLASS)
    for s in (-1, 1):
        m.box(s * 19.3, 3, 0, 1.35, 8.8, 89.4, PIER)
        m.box(-0.7 + s * 17, -6.2, 0, 1.15, 10.5, 83.2, PIER)
        m.box(s * 18.2, 2, 13, 0.45, 6, 75.6, DARK)
    for i in range(15):
        z = 13.3 + i * 4.56
        m.box(-0.7, -10.66, z, 33.2, 0.23, 0.64, DARK)
        m.box(0, 9.66, z, 38.5, 0.23, 0.64, DARK)
        if m.detail:
            for s in (-1, 1):
                m.box(19.84 * s, 8.38, z, 0.17, 2.48, 0.64, DARK)
    if m.detail:
        for i in range(-8, 9):
            m.box(i * 1.94 - 0.7, -10.68, 13, 0.1, 0.16, 69, metal("536174"))
            m.box(i * 2.15, 9.68, 13, 0.11, 0.16, 74, metal("475468"))
    # Projecting sun hood and the higher rear service screen.
    m.box(-0.7, -6.5, 82.3, 36, 13, 0.6, SOFFIT)
    m.box(-0.7, -6.5, 82.9, 36.2, 13.2, 2.2, DARK, top="827d76")
    m.box(0, 4.7, 88.1, 37, 9.8, 0.65, PIER)
    if m.detail:
        for x in (-9, -3, 3, 9):
            m.box(x, 5.3, 88.75, 4, 3, 0.64, metal("73726d"))
            m.box(x, 5.3, 89.39, 3.3, 2.4, 0.06, DARK)
