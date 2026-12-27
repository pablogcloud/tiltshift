"""Torre Murano · San Jerónimo, Monterrey, Nuevo León (Vidal Arquitectos, 2009)."""
from art import glass, metal, pavers, rectangle, silvered, warm, water


PLACE = dict(
    name="Torre Murano",
    at=[-100.354906, 25.675493],
    angle=0.0,
    group="building",
    view=[0.0, -4.0, 44.0, 17.8, 54, 148.0],
    detail=88,
    replace=[rectangle(0, 0, 33.4, 19.2), rectangle(0, -14.0, 25.4, 9.2)],
    lot=dict(
        ground=[[-17.2, -10.0], [-13.2, -10.0], [-13.2, -19.0], [13.2, -19.0], [13.2, -10.0], [17.2, -10.0], [17.2, 10.0], [-17.2, 10.0]],
        surface="plaza",
    ),
    anchor=[0, 0, 95.0],
)

STONE = "ddd7cc"
TAUPE = "b9b1a5"
DARK = "3a4048"
COPING = "cbc4b8"
MULLION = metal("4b545c")
GLASS = silvered("436473")
GLASS_DK = glass("28404c")
RAIL = glass("6c8a94")
LIT = warm("f4cf91")
LIT_SOFT = warm("c0b395")
DECK = pavers("c9bfa9")
WOOD = "a3825d"
POOL = water("38a6b8")

W, D = 33.6, 19.4
POD_H = 6.6
MAIN_H = 90.4
TOP_H = 95.0


def podium_and_terrace(m):
    # Two-level south parking/amenity podium topped by resident pool terrace (6.6 m)
    m.box(0, -14.0, 0, 25.0, 8.8, POD_H, TAUPE, top=DECK)
    # Perimeter parapet wall on terrace
    for sx in (-1, 1):
        m.box(sx * 12.25, -14.0, POD_H, 0.5, 8.8, 1.05, STONE, top=COPING)
    m.box(0, -18.15, POD_H, 25.0, 0.5, 1.05, STONE, top=COPING)
    # Recessed garage louver slots on east/west/south podium walls
    if m.detail:
        for z in (1.4, 4.1):
            m.box(0, -18.45, z, 20.4, 0.16, 1.5, DARK)
            for sx in (-1, 1):
                m.box(sx * 12.55, -14.0, z, 0.16, 6.2, 1.5, DARK)
    # Rooftop amenity terrace: pool, timber sun deck, glass fitness pavilion
    m.box(-4.2, -14.1, POD_H + 0.04, 12.6, 5.4, 0.14, WOOD)
    m.box(-4.2, -14.1, POD_H + 0.12, 10.2, 3.8, 0.12, POOL)
    m.box(7.0, -14.0, POD_H, 7.6, 5.2, 3.6, GLASS_DK, top=COPING)
    m.box(7.0, -14.0, POD_H + 3.4, 8.0, 5.6, 0.35, STONE)
    if m.detail:
        m.light(-4.2, -14.1, POD_H + 1.2, 7.5, "9de6f0")
        m.light(7.0, -14.0, POD_H + 2.0, 5.5, "ffd79c")
        for px in (-9.6, -3.2, 3.2, 9.6):
            m.tree(px, -17.3, POD_H + 0.1, 2.8)

    # North drop-off entry canopy & glazed double-height lobby
    m.box(0, D / 2 + 1.0, 4.4, 12.0, 2.2, 0.38, MULLION, top=STONE)
    for sx in (-1, 1):
        m.box(sx * 5.4, D / 2 + 1.8, 0, 0.42, 0.42, 4.4, MULLION)
    m.light(0, D / 2 + 1.0, 3.8, 6.5, "ffd49a")


def shaft(m):
    # 26-level sleek loft tower (0 to 90.4 m) with crisp horizontal ledges & glass balconies
    m.box(0, 0, 0, W - 0.8, D - 0.9, MAIN_H, GLASS, top=COPING)
    # Corner solid stone architectural frames
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(sx * (W / 2 - 1.35), sy * (D / 2 - 0.9), 0, 2.7, 1.8, MAIN_H, STONE, top=COPING)
    # Mid-span vertical framing pilasters dividing the long facades into three loft bays
    for px in (-5.6, 5.6):
        for sy in (-1, 1):
            m.box(px, sy * (D / 2 - 0.45), 0, 1.05, 0.95, MAIN_H, TAUPE, top=COPING)

    # 24 residential levels above 5.8 m lobby/mezzanine base
    floors = 24
    fh = (MAIN_H - 5.8) / floors
    for fl in range(floors):
        z = 5.8 + fl * fh
        # Horizontal precast floor band
        m.box(0, 0, z, W + 0.12, D + 0.12, 0.42, STONE)
        # Projecting cantilevered loft balconies alternating across bays
        for sy in (-1, 1):
            by = sy * (D / 2 + 0.65)
            for b_i, bx in enumerate((-10.8, 0.0, 10.8)):
                bw = 7.4 if b_i == 1 else 6.2
                m.box(bx, by, z, bw, 1.35, 0.28, STONE)
                if m.detail:
                    m.box(bx, sy * (D / 2 + 1.25), z + 0.28, bw - 0.2, 0.12, 0.96, RAIL)
                    m.box(bx, sy * (D / 2 + 1.25), z + 1.24, bw - 0.2, 0.14, 0.08, MULLION)
                # Realistic warm residential lighting across individual lofts
                seed = fl * 11 + b_i * 5 + (3 if sy > 0 else 1)
                if seed % 6 in (0, 3):
                    m.box(bx, sy * (D / 2 - 0.42), z + 0.48, bw - 0.6, 0.12, fh - 0.72,
                          LIT if seed % 4 != 0 else LIT_SOFT)

    # East & west narrow elevations: solid taupe end walls split by a dark vertical glass slot
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(sx * (W / 2 - 0.45), sy * 5.6, 0, 0.95, 6.2, MAIN_H, TAUPE, top=COPING)
        m.box(sx * (W / 2 - 0.22), 0, 0, 0.28, 5.2, MAIN_H, GLASS_DK)
        if m.detail:
            for fl in range(0, floors, 2):
                z = 5.8 + fl * fh
                m.box(sx * (W / 2 - 0.12), 0, z, 0.32, 5.2, 0.34, MULLION)


def crown(m):
    # Stepped architectural roof frame & mechanical penthouse rising cleanly to 95.0 m
    for sy in (-1, 1):
        m.box(0, sy * (D / 2 - 0.35), MAIN_H, W + 0.2, 0.7, 2.2, STONE, top=COPING)
    for sx in (-1, 1):
        m.box(sx * (W / 2 - 0.35), 0, MAIN_H, 0.7, D + 0.2, 2.2, STONE, top=COPING)
    # Recessed mechanical penthouse & elevator overrun (90.4 to 95.0 m)
    m.box(0, 0, MAIN_H, 23.6, 11.4, TOP_H - MAIN_H, DARK, top=COPING)
    m.box(0, 0, TOP_H - 0.65, 24.4, 12.2, 0.65, STONE, top=COPING)
    if m.detail:
        for sy in (-1, 1):
            m.box(0, sy * 5.76, MAIN_H + 1.2, 18.0, 0.16, 2.2, MULLION)
        for lx in (-10.0, 10.0):
            m.light(lx, 0, MAIN_H + 1.6, 8.5, "ffdfb4")


def build(m):
    podium_and_terrace(m)
    shaft(m)
    crown(m)
