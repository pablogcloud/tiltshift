"""Torre Levita, Monterrey, Nuevo León."""
from art import curtain, glass, metal, rectangle


PLACE = dict(
    name="Torre Levita",
    at=[-100.3581371, 25.6759049],
    angle=0.6,
    group="building",
    view=[0, 0, 29, 18.48, 53, 135],
    detail=90,
    replace=[rectangle(0.0, -0.5, 22, 19)],
    clear=[[(-12, -11), (12, -11), (12, 10), (-12, 10)]],
    anchor=[0, 0, 64.6],
)


PANEL = "dee2e0"
SHADE = "a6b4bc"
BAND = "788f9f"
RAIL = metal("45525e")
LOBBY = glass("34505e")


def build(m):
    # North side on Dr. Antonio de la Vera, retail and parking below apartments.
    m.box(0, -1.9, 0, 21.6, 16, 5.1, LOBBY)
    m.box(0, -0.5, 5.1, 21.6, 18.6, 11.9, RAIL)
    for z in (5.1, 8.9, 12.7, 16.55):
        m.box(0, -0.5, z, 22, 19, 0.45, SHADE)
    for i in range(6):
        x = -10 + 4 * i
        m.box(x, 7.2, 0, 0.8, 1.1, 16.5, PANEL)
        if m.detail:
            for j in range(3):
                for s in (-1, 1):
                    m.box(x, -0.5 + s * 9.35, 6 + 3.8 * j, 0.23, 0.2, 2.64, BAND)
    m.box(1, 7.5, 4.1, 8.5, 2.8, 0.45, RAIL)
    m.light(1, 7.6, 3.8, 6, "ffdea4")
    # Recessed north and south window bays. A stepped penthouse tops the north.
    m.box(0, -1, 17, 20.6, 15.9, 43.6, curtain("405562"))
    m.box(0, 3.9, 60.6, 20.6, 9, 4, SHADE, top="939895")
    for s in (-1, 1):
        for i in range(13):
            z = 17 + 3.35 * i
            y = -1 + s * 8.2
            m.box(0, y, z, 21.4, 1.4, 0.36, PANEL)
            if m.detail:
                m.box(0, y + s * 0.55, z + 0.36, 20.6, 0.13, 0.86, glass("627c89"))
        for x in (-6.6, 0, 6.6):
            m.box(x, -1 + s * 8.4, 17, 0.65, 1.1, 43.6, PANEL)
        # Insulated end walls carry a staggered field of contrasting panels.
        for i in range(13):
            z = 17 + 3.35 * i
            m.box(10.57 * s, -1, z, 0.58, 17.6, 3.35, SHADE if i % 3 == 0 else PANEL)
            for j in range(4):
                y = -7.8 + j * 4.2 + ((i + j * 3) % 4) * 0.38
                if (j + i * 2) % 5 == 0:
                    m.box(10.89 * s, y, z + 0.02, 0.08, 3.8, 3.31, BAND)
                elif (i + j) % 4 == 1:
                    continue
                m.box(10.97 * s, y, z + 0.33, 0.12, 0.88, 2.72, LOBBY)
                if m.detail:
                    m.box(11.05 * s, y, z + 0.31, 0.18, 1.03, 0.13, RAIL)
    m.box(0, -1, 60.55, 21.8, 18, 0.4, PANEL, top="999b98")
    m.box(0, 4, 64.2, 21.4, 9.1, 0.4, PANEL, top="92958e")
    if m.detail:
        for x in (-7, 0, 7):
            m.box(x, -3.8, 60.95, 3.4, 2, 0.95, SHADE, top=RAIL)
