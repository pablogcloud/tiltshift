"""Edificio El Capitolio · Calle Monte Capitolio, Fuentes del Valle, San Pedro Garza García."""
from art import glass, glow, metal, silvered, warm


PLACE = dict(
    name='Edificio El Capitolio',
    at=[-100.352974, 25.664457],
    angle=5.0,
    group='building',
    view=[0.0, 0.0, 38.0, 16.7, 58, 28],
    detail=100,
    replace=[[[-16.0, -9.4], [3.5, -9.4], [3.5, -1.0], [15.6, -1.0],
              [15.6, 9.4], [-3.5, 9.4], [-3.5, 1.0], [-16.0, 1.0]]],
    lot={'ground': [[-17.0, -10.2], [4.5, -10.2], [16.8, -2.0],
                    [16.8, 10.6], [-4.5, 10.6], [-17.0, 2.0]],
         'surface': 'plaza'},
    anchor=[0.0, 0.0, 78.0],
)


# 1997 postmodernist residential landmark in warm travertine concrete, aluminum and tinted glass.
STONE, STONE_LIGHT, STONE_DARK = "d4c7b4", "e3d9c8", "b5a793"
PLINTH, ROOF, DARK = "9d9385", "5e5d5a", "34383d"
ALU, DARK_ALU, RAIL = metal("9aa0a6"), metal("495057"), metal("c0c4c8")
GLASS, GLASS_ALT = silvered("3b5360"), silvered("2d424e")
LOBBY_GLASS = glass("223540")
WARM_APT, WARM_SOFT, LOBBY_WARM = warm("425b68"), warm("384f5c"), warm("9e7f55")
CROWN_GLOW = glow("ffe6be")

PLINTH_H = 8.0
WEST_TOP = 62.0
EAST_TOP = 75.0
CORE_TOP = 78.0


def build_wing(m, cx, cy, w, d, z0, z1, seed_offset):
    # Postmodern residential wing with corner travertine pilasters, recessed glass bays and belt courses
    m.box(cx, cy, z0, w, d, z1 - z0, GLASS, top=ROOF)
    x0, x1 = cx - w / 2.0, cx + w / 2.0
    y0, y1 = cy - d / 2.0, cy + d / 2.0

    # Four sturdy postmodern corner pilasters
    for sx in (-1, 1):
        for sy in (-1, 1):
            px = (x1 - 0.9) if sx > 0 else (x0 + 0.9)
            py = (y1 - 0.9) if sy > 0 else (y0 + 0.9)
            m.box(px, py, z0, 2.0, 2.0, z1 - z0 + 0.9, STONE_LIGHT, top=STONE)

    # Central vertical pier dividing the long faces into twin panoramic window bays
    for py in (y0 - 0.12, y1 + 0.12):
        m.box(cx, py, z0, 1.5, 0.55, z1 - z0 + 0.6, STONE)

    floors = max(1, int(round((z1 - z0) / 3.2)))
    fh = (z1 - z0) / floors
    for i in range(floors):
        zf = z0 + i * fh
        is_belt = (i % 4 == 3)
        band_h = 0.92 if is_belt else 0.68
        tint = STONE_LIGHT if is_belt else STONE
        out = 0.28 if is_belt else 0.16
        m.box(cx, cy, zf + fh - band_h, w + out, d + out, band_h, tint, top=False, bottom=False)

        # Selective realistic residential night windows (approx 20% lit)
        for side_idx, py in enumerate((y0 - 0.12, y1 + 0.12)):
            for b, bx in enumerate((cx - w * 0.24, cx + w * 0.24)):
                hv = (i * 11 + b * 7 + side_idx * 5 + seed_offset) % 19
                if hv in (1, 6, 12):
                    wt = WARM_APT if hv == 1 else WARM_SOFT
                    m.box(bx, py, zf + 0.25, w * 0.32, 0.1, fh - band_h - 0.42, wt)
        for side_idx, px in enumerate((x0 - 0.12, x1 + 0.12)):
            hv = (i * 13 + side_idx * 9 + seed_offset) % 17
            if hv in (2, 9):
                m.box(px, cy, zf + 0.25, 0.1, d * 0.52, fh - band_h - 0.42, WARM_SOFT)

        # Recessed residential balcony guardrails in detail LOD
        if m.detail and i >= 1:
            for py in (y0 - 0.22, y1 + 0.22):
                m.box(cx - w * 0.24, py, zf + 0.08, w * 0.28, 0.08, 0.92, GLASS_ALT)
                m.box(cx + w * 0.24, py, zf + 0.08, w * 0.28, 0.08, 0.92, GLASS_ALT)

    # Postmodern stepped crown cornice parapet
    m.box(cx, cy, z1, w + 0.7, d + 0.7, 1.05, STONE_LIGHT, top=ROOF)
    m.box(cx, cy, z1 + 1.05, w - 1.2, d - 1.2, 0.55, STONE, top=ROOF)
    # Subtle warm architectural uplight band under cornice
    for py in (y0 - 0.38, y1 + 0.38):
        m.box(cx, py, z1 + 0.15, w - 2.6, 0.1, 0.18, CROWN_GLOW)


def plinth_and_core(m):
    # Stepped travertine hillside base plinth uniting both wings
    m.box(-6.0, -4.4, 0, 18.8, 9.6, PLINTH_H, PLINTH, top=STONE)
    m.box(6.0, 4.2, 0, 18.4, 9.6, PLINTH_H, PLINTH, top=STONE)
    m.box(0.0, 0.0, 0, 9.6, 10.6, PLINTH_H, STONE_DARK, top=STONE)

    # Glazed double-height residential entry lobby on south Monte Capitolio side
    m.box(-5.5, -9.25, 0.4, 11.2, 0.25, PLINTH_H - 1.6, LOBBY_GLASS)
    for bx in (-9.2, -5.5, -1.8):
        m.box(bx, -9.36, 0.8, 2.8, 0.12, PLINTH_H - 2.2, LOBBY_WARM)
    # Porte-cochère entry canopy
    m.box(-5.5, -9.9, 4.2, 8.8, 1.8, 0.38, STONE_LIGHT)
    if m.detail:
        for dx in (-3.6, 3.6):
            m.box(-5.5 + dx, -10.5, 0, 0.55, 0.55, 4.2, STONE_LIGHT)
        m.light(-5.5, -10.0, 3.8, 8.5, "ffd396")
        m.light(6.0, -1.5, 4.2, 7.5, "ffd396")

    # Central elevator & mechanical core (78.0 m crown, measured 708.5 m abs in G14C25C4)
    m.box(0.0, 0.0, PLINTH_H, 7.8, 8.8, CORE_TOP - PLINTH_H, STONE_DARK, top=ROOF)
    # Postmodern open crown frame & pediment pergola atop the central core
    m.box(0.0, 0.0, CORE_TOP, 8.4, 9.4, 0.95, STONE_LIGHT, top=ROOF)
    if m.detail:
        for sx in (-3.4, 3.4):
            for sy in (-3.8, 3.8):
                m.box(sx, sy, CORE_TOP + 0.95, 0.9, 0.9, 2.2, STONE_LIGHT)
        m.box(0.0, -3.8, CORE_TOP + 2.85, 7.8, 0.75, 0.55, STONE_LIGHT)
        m.box(0.0, 3.8, CORE_TOP + 2.85, 7.8, 0.75, 0.55, STONE_LIGHT)
        m.box(-3.4, 0.0, CORE_TOP + 2.85, 0.75, 8.4, 0.55, STONE_LIGHT)
        m.box(3.4, 0.0, CORE_TOP + 2.85, 0.75, 8.4, 0.55, STONE_LIGHT)
        # Vertical glass stairwell strip on core flanks
        m.box(0.0, -4.45, PLINTH_H + 2.0, 2.4, 0.16, CORE_TOP - PLINTH_H - 4.5, GLASS_ALT)
        m.box(0.0, 4.45, PLINTH_H + 2.0, 2.4, 0.16, CORE_TOP - PLINTH_H - 4.5, GLASS_ALT)
        m.light(0.0, 0.0, CORE_TOP + 3.8, 3.5, "ff4a3a", bulb=True)


def build(m):
    plinth_and_core(m)
    # SW Wing: x in [-15.2, 2.8], y in [-8.8, -0.2] (18.0 x 8.6 m), height 62.0 m
    build_wing(m, -6.2, -4.5, 18.0, 8.6, PLINTH_H, WEST_TOP, seed_offset=3)
    # NE Wing: x in [-2.6, 15.0], y in [0.2, 8.8] (17.6 x 8.6 m), height 75.0 m
    build_wing(m, 6.2, 4.5, 17.6, 8.6, PLINTH_H, EAST_TOP, seed_offset=11)
