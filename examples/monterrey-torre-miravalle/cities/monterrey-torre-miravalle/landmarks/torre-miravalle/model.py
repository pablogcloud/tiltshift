"""Torre Miravalle · San Jerónimo, Monterrey, Nuevo León (GLR Arquitectos, 2007)."""
from art import glass, metal, pavers, rectangle, silvered, warm, water


PLACE = dict(
    name="Torre Miravalle",
    at=[-100.363963, 25.674113],
    angle=0.0,
    group="building",
    view=[0.0, -4.0, 44.0, 17.7, 54, 150.0],
    detail=90,
    replace=[rectangle(0, 0, 46.8, 26.8)],
    lot=dict(
        ground=[-26.5, -24.5, 26.5, 16.0],
        surface="lawn",
    ),
    anchor=[0, 0, 96.3],
)

WHITE = "e6e3dc"
GREY = "b6b4ad"
DARK = "56585b"
COPING = "d2cfc7"
LOUVER = metal("a4abb0")
ALUM = metal("889197")
GLASS = silvered("45626d")
RAIL = glass("5d7c86")
LIT = warm("f1cf95")
LIT_DIM = warm("b9aa8c")
DECK = pavers("cfc7b8")
POOL = water("3da7b5")

WING_W = 17.4
WING_D = 23.6
CORE_W = 10.4
CORE_D = 17.6
MAIN_H = 85.2
PH_H = 91.8
CORE_H = 96.3


def garden(m):
    # Entry motor court on north, landscaped walnut-tree park + pool + pavilion on south
    m.box(0, 13.6, 0, 26.0, 4.4, 0.16, DECK)
    m.box(0, 12.6, 4.2, 11.4, 3.8, 0.36, ALUM, top=WHITE)
    m.light(0, 12.6, 3.5, 6.5, "ffd49a")

    # South pool deck & low minimalist social pavilion nestled among preserved nogales
    m.box(-7.5, -17.6, 0, 19.5, 9.6, 0.22, DECK)
    m.box(-8.0, -17.6, 0.18, 14.5, 5.4, 0.12, POOL)
    m.box(10.5, -18.0, 0, 12.2, 7.6, 3.8, WHITE, top=COPING)
    m.box(10.5, -18.0, 0.3, 11.2, 6.8, 3.1, GLASS)
    if m.detail:
        m.light(-8.0, -17.6, 1.2, 7.5, "9ee8f2")
        m.light(10.5, -18.0, 2.2, 6.0, "ffd8a0")
    # Signature mature Monterrey walnut trees (nogales) preserved around the tower
    trees = [
        (-22.5, -18.5, 16.5), (-22.0, -7.0, 14.0), (-22.5, 11.5, 13.0),
        (22.5, -18.5, 15.5), (22.5, -6.5, 13.5), (21.5, 12.5, 12.5),
        (-16.0, -22.2, 13.5), (1.5, -22.0, 15.0), (18.5, -22.2, 14.0),
    ]
    for tx, ty, th in trees:
        m.tree(tx, ty, 0, th if m.detail else th * 0.9)


def wing(m, sx):
    # Symmetrical East/West residential wings (2 apartments per wing per floor = 4/floor)
    cx = sx * (CORE_W / 2 + WING_W / 2 - 0.3)
    # Recessed glazed body
    m.box(cx, 0, 0, WING_W - 0.8, WING_D - 1.2, MAIN_H, GLASS, top=COPING)
    # Crisp white & grey precast concrete vertical end & corner frames
    outer_x = cx + sx * (WING_W / 2 - 0.55)
    inner_x = cx - sx * (WING_W / 2 - 0.45)
    for sy in (-1, 1):
        m.box(outer_x, sy * (WING_D / 2 - 2.1), 0, 1.1, 4.2, MAIN_H, WHITE, top=COPING)
        m.box(inner_x, sy * (WING_D / 2 - 1.6), 0, 0.95, 3.2, MAIN_H, GREY, top=COPING)
    # Precast grey side shear band on the outer end wall
    m.box(outer_x, 0, 0, 1.05, 9.6, MAIN_H, GREY, top=COPING)

    # 24 typical residential floors + double-height lobby base
    floors = 24
    fh = (MAIN_H - 4.8) / floors
    for fl in range(floors):
        z = 4.8 + fl * fh
        # Projecting white precast floor slab bands
        m.box(cx, 0, z, WING_W + 0.15, WING_D, 0.46, WHITE)
        # Recessed balconies on north & south panoramic faces
        if m.detail:
            for sy in (-1, 1):
                y_bal = sy * (WING_D / 2 - 0.16)
                m.box(cx, y_bal, z + 0.46, WING_W - 2.6, 0.14, 1.02, RAIL)
                m.box(cx, y_bal, z + 1.48, WING_W - 2.6, 0.18, 0.08, ALUM)
        # Warm apartment lighting (varied residential occupancy at night)
        for sy in (-1, 1):
            for bay in (-1, 1):
                h_seed = fl * 13 + bay * 7 + (5 if sx > 0 else 2) + (3 if sy > 0 else 0)
                if h_seed % 7 in (0, 2, 5):
                    bx = cx + bay * 3.8
                    m.box(bx, sy * (WING_D / 2 - 0.55), z + 0.52, 6.2, 0.12, fh - 0.72,
                          LIT if h_seed % 3 != 0 else LIT_DIM)

    # Double-height glazed lobby piers at base
    m.box(cx, 0, 4.6, WING_W + 0.3, WING_D + 0.2, 0.52, WHITE)
    if m.detail:
        for sy in (-1, 1):
            m.box(cx, sy * (WING_D / 2 - 0.5), 0.3, WING_W - 3.0, 0.12, 4.0, LIT_DIM)

    # Stepped two-level luxury penthouse tier (85.2 m to 91.8 m)
    ph_x = cx - sx * 1.4
    m.box(ph_x, 0, MAIN_H, WING_W - 3.6, WING_D - 5.2, PH_H - MAIN_H, WHITE, top=COPING)
    m.box(ph_x, 0, MAIN_H + 0.5, WING_W - 3.3, WING_D - 5.8, PH_H - MAIN_H - 1.1, GLASS)
    m.box(ph_x, 0, MAIN_H + 3.3, WING_W - 3.0, WING_D - 4.8, 0.44, WHITE)
    m.box(ph_x, 0, PH_H - 0.55, WING_W - 3.0, WING_D - 4.8, 0.65, WHITE, top=COPING)
    if m.detail:
        for sy in (-1, 1):
            m.box(ph_x, sy * ((WING_D - 5.8) / 2 + 0.06), MAIN_H + 0.8, 8.6, 0.1, 2.2, LIT)


def louvered_core(m):
    # GLR's signature central vertical circulation spine wrapped in aluminum louvers (0 to 96.3 m)
    m.box(0, 0, 0, CORE_W, CORE_D, CORE_H, DARK, top=COPING)
    # Flanking precast concrete spine piers
    for sx in (-1, 1):
        m.box(sx * (CORE_W / 2 - 0.55), 0, 0, 1.15, CORE_D + 0.35, CORE_H, GREY, top=COPING)
    # Horizontal anodized-aluminum louver screen on N and S core faces
    step = 1.65 if m.detail else 4.2
    z = 5.4
    while z < CORE_H - 1.8:
        for sy in (-1, 1):
            m.box(0, sy * (CORE_D / 2 + 0.14), z, CORE_W - 1.8, 0.34, 0.24 if m.detail else 0.65, LOUVER)
        z += step
    # Subtle vertical warm stair-core glow behind the aluminum louvers
    for sy in (-1, 1):
        for seg in range(6):
            m.box(0, sy * (CORE_D / 2 - 0.02), 10.0 + seg * 14.0, CORE_W - 3.6, 0.08, 9.5, LIT_DIM)
    # Crisp roof parapet frame around core crown
    m.box(0, 0, CORE_H - 1.2, CORE_W + 0.3, CORE_D + 0.4, 1.2, WHITE, top=COPING)
    m.light(0, 0, CORE_H + 0.4, 8.0, "ffe0b5")


def build(m):
    garden(m)
    wing(m, -1)
    wing(m, 1)
    louvered_core(m)
