"""Torre Vento · Club Sonoma Residencial, Monterrey, Nuevo León."""
from art import ashlar, circle, curtain, glass, lit, metal, pavers, silvered, warm


PLACE = dict(
    name='Torre Vento',
    at=[-100.30390688, 25.61859988],
    angle=26.0,
    group='building',
    view=[-12.0, 0.0, 58.0, 17.6, 58.0, -35.0],
    detail=90,
    replace=[[[-75.5, -10.5], [30.5, -10.5], [30.5, 10.2], [-75.5, 10.2]]],
    lot={'ground': [[-76.5, -11.2], [31.5, -11.2], [31.5, 10.8], [-76.5, 10.8]],
         'surface': 'plaza'},
    anchor=[-10.0, 0.0, 125.0],
)


STONE = ashlar("b5956b")
LIMESTONE = "ddd7cb"
WHITE = "e8e6df"
CONCRETE = "b9b6ae"
DARK = "2a3136"
LOUVER = metal("4b4f52")
STEEL = metal("363d42")
GLAZE = glass("264b5d")
CURTAIN = curtain("2e596d")
RAIL = silvered("6d8e9a")
TIMBER = "8f6b47"
LIGHTS = (warm("c6ae82"), warm("dfc99c"))
ROOMS = (glass("203c4d"), glass("294a5c"), glass("1e3544"), glass("305467"))

DECK = 12.8
FLOOR = 3.28


def podium(m):
    # Long golden split-stone parking podium and landscaped western terrace.
    m.box(-12.5, -0.3, 0, 84.0, 18.4, 10.1, STONE, top=CONCRETE)
    m.box(-12.5, -0.3, 10.1, 84.2, 18.6, 1.5, LOUVER, top=CONCRETE)
    m.box(-12.5, -0.3, 11.6, 84.5, 18.8, 1.2, WHITE, top=pavers("cac6bc"))

    # Recessed entry bays and vertical stone ventilation slits along the plinth.
    for side in (-1, 1):
        y = -0.3 + side * 9.28
        if m.detail:
            for i in range(28):
                x = -52.0 + i * 2.95
                if side == -1 and 1.0 < x < 17.5:
                    continue
                m.box(x, y, 4.4, 0.42, 0.25, 4.7, DARK)
        else:
            m.box(-12.5, y, 5.2, 80.0, 0.2, 3.2, DARK)

    # South downhill entry arcade and motor-lobby canopies.
    m.box(9.2, -9.5, 0, 16.5, 1.2, 4.2, DARK)
    m.box(9.2, -9.0, 0.2, 12.0, 0.4, 3.4, warm("b99c72"))
    for x in (3.0, 9.2, 15.4):
        m.box(x, -10.0, 3.8, 4.6, 2.2, 0.16, STEEL)
    m.light(9.2, -10.5, 3.4, 9.0, "ffd599")

    # Western landscaped terrace with planter strips, timber pergola, and trees.
    m.box(-38.0, -5.2, DECK, 30.0, 5.8, 0.45, WHITE, top="6d8657", bottom=False)
    m.box(-38.0, 4.8, DECK, 28.0, 4.6, 0.45, WHITE, top="657e52", bottom=False)
    m.box(-37.0, 0.2, DECK, 24.0, 4.2, 0.12, pavers("9c7c58"), bottom=False)
    # Timber pergola structure on the western terrace.
    for x in (-47.0, -41.5, -36.0, -30.5, -25.0):
        for y in (-2.0, 2.4):
            m.box(x, y, DECK, 0.28, 0.28, 3.2, STEEL)
    m.box(-36.0, 0.2, DECK + 3.15, 22.8, 4.8, 0.22, TIMBER)
    if m.detail:
        for i in range(11):
            m.box(-46.5 + i * 2.1, 0.2, DECK + 3.37, 0.16, 4.9, 0.14, TIMBER)
        for x, y in ((-50.0, -5.2), (-42.0, -5.2), (-31.0, -5.2), (-46.0, 5.0), (-33.0, 5.0)):
            m.tree(x, y, DECK + 0.45, 4.2)
    m.light(-36.0, 0.2, DECK + 2.7, 8.5, "ffcf8e")

    # Iconic western circular concrete helix ramp and golden stone cylinder.
    outer = circle(-64.5, 0.2, 9.5, 20 if m.detail else 12)
    m.prism(outer, 0, 10.6, CONCRETE, cap="c6c3ba")
    m.prism(circle(-64.5, 0.2, 9.65, 20 if m.detail else 12), 10.6, 11.3, WHITE, cap=False)
    m.prism(circle(-64.5, 0.2, 4.5, 18 if m.detail else 10), 0, 17.6, STONE, cap="a99a84")
    if m.detail:
        # Vertical concrete ramp slits on the curved concrete perimeter wall.
        for x in (-57.0, -55.2, -53.4):
            m.box(x, -9.1, 1.5, 0.48, 0.3, 6.2, DARK)

    # Eastern terraced entry wing (behind gate 159).
    m.box(24.8, -0.3, DECK, 9.2, 17.6, 2.6, STONE, top=pavers("c7c3b8"))
    if m.detail:
        m.box(24.8, -9.1, DECK + 2.6, 9.2, 0.12, 1.05, RAIL)
        m.box(29.4, -0.3, DECK + 2.6, 0.12, 17.6, 1.05, RAIL)


def south_and_north_shaft(m):
    # U-plan two-wing residential shaft: WSW wing (x=-21..-4.2) and ENE wing (x=+4.2..+19.8)
    # linked by the northern elevator/circulation core (x=-4.2..+4.2, y=-1.4..+8.0).
    top_w = DECK + 30 * FLOOR   # 111.2 m (30 residential stories above deck)
    top_e = DECK + 29 * FLOOR   # 107.92 m (ENE wing steps slightly lower)

    # Core bridge connecting the two wings behind the deep south vertical notch.
    m.box(0.0, 3.3, DECK, 8.8, 9.4, top_e - DECK, GLAZE, top="6f787c")
    # Pale framing piers flanking the deep central south notch.
    m.box(-4.2, -4.6, DECK, 1.15, 7.2, top_w - DECK, LIMESTONE, top=WHITE)
    m.box(4.2, -4.6, DECK, 1.15, 7.2, top_e - DECK, LIMESTONE, top=WHITE)

    # West-southwest wing (x=-21.0..-4.2, y=-8.2..+8.0).
    m.box(-12.6, -0.1, DECK, 16.8, 16.2, top_w - DECK, GLAZE, top="858e91")
    # Pale limestone outer frame on the south face of the WSW wing.
    m.box(-19.9, -8.15, DECK, 2.2, 0.8, top_w - DECK + 7.6, LIMESTONE)
    # West-southwest sheer limestone end wall (facing gate 158, vento_gate.jpg).
    m.box(-20.85, 0.4, DECK, 0.7, 15.6, 125.0 - DECK, LIMESTONE, top=WHITE)
    # Full-height narrow recessed glazed reveal near the south corner of the WSW end.
    m.box(-21.18, -5.6, DECK, 0.25, 0.95, 118.6 - DECK, DARK)
    # Vertical stack of horizontal slit windows down the WSW sheer wall.
    for f in range(30):
        z = DECK + f * FLOOR + 1.45
        if m.detail or f % 2 == 0:
            m.box(-21.22, -0.8, z, 0.16, 2.2, 0.62, DARK)

    # 11 projecting cantilevered concrete balconies on the south face of the WSW wing (L2..L12).
    for f in range(1, 12):
        z = DECK + f * FLOOR
        m.box(-11.8, -9.45, z, 13.6, 2.55, 0.36, CONCRETE)
        if m.detail:
            m.box(-11.8, -10.68, z + 0.36, 13.6, 0.1, 1.05, RAIL)
            m.box(-18.55, -9.45, z + 0.36, 0.1, 2.5, 1.05, RAIL)
            m.box(-5.05, -9.45, z + 0.36, 0.1, 2.5, 1.05, RAIL)

    # East-northeast wing (x=+4.2..+19.8, y=-8.2..+8.0).
    m.box(12.0, -0.1, DECK, 15.6, 16.2, top_e - DECK, CURTAIN, top="7a868c")
    # Lower stepped glazed shoulder on the south-east corner (vento_portada.jpg).
    m.box(14.5, -8.8, DECK, 10.8, 1.4, 8 * FLOOR, CURTAIN, top=WHITE)
    m.box(15.6, -9.4, DECK, 8.4, 1.0, 4 * FLOOR, CURTAIN, top=WHITE)

    # Window bays, floor bands, and sparse varied warm residential lighting.
    for f in range(30):
        z = DECK + f * FLOOR
        # South WSW glazed wall between limestone piers.
        if m.detail:
            m.box(-11.8, -8.24, z, 13.8, 0.26, 0.36, CONCRETE)
            if f < 29:
                m.box(12.0, -8.24, z, 14.4, 0.28, 0.38, LIMESTONE)
                m.box(0.0, -1.44, z, 7.6, 0.22, 0.34, CONCRETE)
                m.box(-12.6, 8.06, z, 16.4, 0.24, 0.34, LIMESTONE)
                m.box(12.0, 8.06, z, 15.2, 0.24, 0.34, LIMESTONE)
        # Sparse varied apartment lights (low-density luxury residences).
        for bay, bx, bw, by, side_y in (
            (0, -14.8, 5.2, -8.26, -1),
            (1, -8.4, 5.2, -8.26, -1),
            (2, 8.8, 5.6, -8.26, -1),
            (3, 15.6, 5.6, -8.26, -1),
            (4, -13.0, 6.2, 8.08, 1),
            (5, 11.0, 6.2, 8.08, 1),
        ):
            if f >= 29 and bay >= 2:
                continue
            q = (f * 19 + bay * 31 + f * bay * 7) % 41
            if q < 6:
                m.box(bx, by, z + 0.42, bw, 0.14, FLOOR - 0.56, LIGHTS[q % 2])
            elif m.detail and q % 3 == 0:
                m.box(bx, by, z + 0.42, bw, 0.12, FLOOR - 0.56, ROOMS[q % 4])

    # North facade vertical pale elevator core spine (vento_2.jpg).
    m.box(-1.5, 8.15, DECK, 6.8, 0.55, top_w - DECK + 7.2, LIMESTONE)
    if m.detail:
        for f in range(31):
            m.box(-1.5, 8.44, DECK + f * FLOOR + 1.2, 1.8, 0.14, 0.75, DARK)


def east_stacked_boxes(m):
    # Three iconic stacked, cantilevered white precast rectangular volumes on the ENE end
    # (facing gate 159, seen in vento_1.jpg, vento_2.jpg, vento_3.jpg).
    boxes = [
        (DECK + 0.4, 28.5, 1.35, -0.8, 11.8),   # Lower box
        (DECK + 31.8, 28.0, 1.85, 0.5, 11.2),   # Middle cantilevered box
        (DECK + 62.6, 26.8, 1.55, 0.9, 10.8),   # Upper cantilevered box
    ]
    for z0, h, out, yc, d in boxes:
        m.box(19.8 + out * 0.5, yc, z0, out + 0.6, d, h, WHITE, top="d2cfc7")
        # Dark recessed shadow band above each box.
        m.box(19.85, yc, z0 + h, 0.4, d - 0.4, 2.8, GLAZE)
        if m.detail:
            # Twin columns of small square punched windows on the east box faces.
            rows = int(h / FLOOR)
            for r in range(1, rows):
                wz = z0 + r * FLOOR + 0.9
                for dy in (-2.4, 2.4):
                    m.box(19.8 + out + 0.32, yc + dy, wz, 0.14, 1.05, 1.05, DARK)
            # Wrap-around punched windows on north return of the boxes (vento_2.jpg).
            for r in range(1, rows):
                wz = z0 + r * FLOOR + 0.9
                m.box(17.8, 8.12, wz, 1.15, 0.16, 1.05, DARK)


def crown(m):
    # Sky-bridge penthouse and iconic pale limestone open portal frame crown (vento_7.jpg).
    z_base = DECK + 29 * FLOOR   # 107.92 m
    z_ph = DECK + 30 * FLOOR     # 111.2 m

    # Bridge slab closing the top of the central south notch.
    m.box(0.0, -4.8, z_base, 8.8, 6.8, 3.28, WHITE, top="949b9e")
    # Two-story glazed sky-penthouse spanning the WSW & center sections.
    m.box(-7.0, -0.4, z_ph, 26.5, 15.2, 6.8, CURTAIN, top="7a868b")
    m.box(-7.0, -8.1, z_ph + 3.4, 26.6, 0.25, 0.35, WHITE)
    m.box(-7.0, -8.1, z_ph + 6.7, 26.8, 0.35, 0.45, WHITE)
    # Subtle warm sky-penthouse glow.
    m.box(-10.0, -8.08, z_ph + 0.5, 9.0, 0.14, 2.6, LIGHTS[0])
    m.box(1.5, -8.08, z_ph + 3.8, 7.5, 0.14, 2.5, LIGHTS[1])

    # Tall asymmetric limestone portal frame rising on the WSW crown to 125.0 m.
    z_top = z_ph + 6.8           # 118.0 m
    m.box(-20.4, 0.4, z_top, 1.6, 15.6, 125.0 - z_top, LIMESTONE, top=WHITE)
    m.box(-1.8, 0.4, z_top, 2.2, 15.6, 123.6 - z_top, LIMESTONE, top=WHITE)
    m.box(-11.1, 7.5, z_top, 19.8, 1.4, 124.4 - z_top, LIMESTONE, top=WHITE)
    # Top lintel beam spanning the portal void.
    m.box(-11.1, -6.5, 123.3, 19.6, 1.8, 1.7, LIMESTONE, top=WHITE)
    if m.detail:
        # Slatted open crown pergola bars across the portal opening.
        for i in range(6):
            m.box(-11.1, -4.6 + i * 2.1, 123.6, 17.6, 0.45, 0.55, LOUVER)
        # Mechanical roof penthouse tucked behind the crown.
        m.box(-10.5, 1.2, z_top, 13.0, 8.0, 4.2, CONCRETE, top="94989a")
        m.box(12.0, 0.5, z_base, 11.0, 9.5, 3.0, CONCRETE, top="94989a")

    # Subtle red aviation obstruction lights at the crown corners.
    for x, y, z in ((-20.6, -7.2, 125.1), (19.0, 7.6, 111.5)):
        m.light(x, y, z, 2.0, "ff5a44", True)


def build(m):
    podium(m)
    south_and_north_shaft(m)
    east_stacked_boxes(m)
    crown(m)
