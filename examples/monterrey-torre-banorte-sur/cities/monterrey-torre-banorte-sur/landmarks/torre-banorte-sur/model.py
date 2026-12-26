"""Torre Banorte del Sur · Av. Revolución 3000, Monterrey, Nuevo León."""
from art import glass, metal, pavers, rectangle, silvered, warm


PLACE = dict(
    name="Torre Banorte del Sur",
    at=[-100.277519, 25.65231],
    angle=0.0,
    group="building",
    view=[4.0, -2.0, 32.0, 17.6, 54, 140.0],
    detail=85,
    replace=[
        rectangle(3.0, 2.0, 31.6, 40.0),
        rectangle(5.0, 28.0, 26.0, 14.0),
        rectangle(16.0, -21.0, 21.5, 35.0),
    ],
    lot=dict(
        ground=[
            [-13.5, -18.5], [4.5, -18.5], [4.5, -39.5], [28.0, -39.5],
            [28.0, 0.0], [20.5, 36.5], [-13.5, 36.5],
        ],
        surface="plaza",
    ),
    anchor=[0, 0, 65.8],
)

STONE = "cfc7bb"
STONE_DK = "a59d92"
COPING = "bcb4a8"
BAND = "8d857b"
CRIMSON = "9e2330"
BRONZE = metal("4b4744")
GLASS = silvered("405862")
GLASS_DK = glass("283942")
LIT = warm("ecd09a")
LIT_SOFT = warm("adb5a8")
PLAZA = pavers("c2bbb0")


def tier(m, cx, cy, z0, z1, w, d, floors, seed=0):
    # Stepped corporate office tier with warm granite spandrels & ribbon glazing
    m.box(cx, cy, z0, w - 0.5, d - 0.5, z1 - z0, GLASS, top=COPING)
    # Corner solid granite pilasters
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(cx + sx * (w / 2 - 1.15), cy + sy * (d / 2 - 1.15), z0, 2.3, 2.3, z1 - z0, STONE, top=COPING)
    fh = (z1 - z0) / floors
    for fl in range(floors):
        z = z0 + fl * fh
        # Horizontal stone spandrel band
        m.box(cx, cy, z, w + 0.12, d + 0.12, fh * 0.42, STONE)
        if m.detail:
            # Fine dark horizontal louver/reveal strip beneath each spandrel
            m.box(cx, cy, z + fh * 0.42, w + 0.04, d + 0.04, 0.14, BRONZE)
            # Vertical mullions on long faces
            nx = max(3, round(w / 5.5))
            for i in range(1, nx):
                mx = cx - w / 2 + i * w / nx
                for sy in (-1, 1):
                    m.box(mx, cy + sy * (d / 2 - 0.16), z + fh * 0.42, 0.24, 0.24, fh * 0.58, BRONZE)
        # Believable corporate night lighting along ribbon bands
        for sy in (-1, 1):
            if (fl * 5 + seed + (2 if sy > 0 else 0)) % 4 in (0, 2):
                m.box(cx, cy + sy * (d / 2 - 0.2), z + fh * 0.46, w - 5.2, 0.1, fh * 0.48,
                      LIT if (fl + seed) % 3 != 0 else LIT_SOFT)
        for sx in (-1, 1):
            if (fl * 7 + seed + (1 if sx > 0 else 3)) % 5 in (0, 3):
                m.box(cx + sx * (w / 2 - 0.2), cy, z + fh * 0.46, 0.1, d - 5.2, fh * 0.48, LIT_SOFT)
    # Roof parapet cap
    m.box(cx, cy, z1 - 0.65, w + 0.25, d + 0.25, 0.85, STONE, top=COPING)


def podium_wings(m):
    # North 16 m corporate wing & Southeast 15.5 m operational wing verified from G14C26A4
    tier(m, 5.0, 28.0, 0, 16.0, 25.4, 14.0, 4, seed=1)
    tier(m, 16.0, -21.0, 0, 15.6, 20.8, 34.0, 4, seed=3)

    # Double-height glazed corporate entrance portico facing east toward Av. Revolución
    m.box(19.5, 6.0, 0, 5.0, 15.5, 7.2, GLASS_DK, top=COPING)
    m.box(22.0, 6.0, 5.4, 3.6, 14.2, 0.55, STONE, top=COPING)
    # Institutional Banorte crimson fascia accent along entry canopy
    m.box(23.85, 6.0, 5.48, 0.22, 14.3, 0.42, CRIMSON)
    m.light(22.3, 6.0, 4.5, 7.5, "ffd49c")
    if m.detail:
        for py in (-0.5, 12.5):
            m.box(23.2, py, 0, 0.55, 0.55, 5.4, BRONZE)
        for tx, ty in ((-11.5, -16.5), (25.0, -37.0), (17.0, 34.5), (-11.0, 34.5)):
            m.tree(tx, ty, 0, 6.2)


def stepped_tower(m):
    # Signature terraced corporate tower stepping cleanly from 0 m to 65.8 m (15 levels + crown)
    tier(m, 3.0, 1.0, 0.0, 24.5, 31.2, 39.6, 6, seed=2)
    tier(m, 2.2, 0.0, 24.5, 39.5, 28.4, 33.6, 4, seed=4)
    tier(m, 1.5, -1.0, 39.5, 51.5, 24.6, 27.4, 3, seed=6)
    tier(m, 1.0, -1.5, 51.5, 60.8, 20.6, 21.6, 2, seed=8)

    # Mechanical penthouse & crimson corporate crown accent band (60.8 to 65.8 m)
    m.box(1.0, -1.5, 60.8, 16.0, 16.4, 5.0, STONE_DK, top=COPING)
    m.box(1.0, -1.5, 64.9, 16.6, 17.0, 0.9, STONE, top=COPING)
    m.box(1.0, -1.5, 64.35, 16.3, 16.7, 0.42, CRIMSON)
    if m.detail:
        for sy in (-1, 1):
            for k in range(3):
                m.box(1.0, -1.5 + sy * 8.26, 61.5 + k * 0.85, 12.6, 0.16, 0.34, BRONZE)
        m.light(1.0, -1.5, 66.2, 9.0, "ffdcb0")


def build(m):
    podium_wings(m)
    stepped_tower(m)
