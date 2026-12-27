"""Micrópolis · Javier Sánchez (JSa), Monterrey, Nuevo León."""
from art import glass, metal, pavers, silvered, turf, warm, water


PLACE = dict(
    name='Micrópolis',
    at=[-100.2826375, 25.63395331],
    angle=-60.0,
    group='building',
    view=[4.0, 18.0, 48.0, 17.75, 57, 218],
    detail=120,
    replace=[[[-28.0, -10.8], [26.4, -10.8], [26.4, 10.8], [13.0, 10.8],
              [13.0, 18.0], [30.8, 18.0], [30.8, 53.8], [-28.0, 53.8]]],
    lot={'ground': [[-29.6, -12.4], [28.0, -12.4], [28.0, 12.4], [11.6, 12.4],
                    [11.6, 16.5], [32.4, 16.5], [32.4, 55.4], [-29.6, 55.4]],
         'surface': 'plaza'},
    anchor=[0.0, 0.0, 120.0],
)


# Palette: dark charcoal residential slab, crisp pale concrete Mondrian frames,
# frosted seafoam office curtain wall, dark anthracite SE wing, warm courtyard timber.
CHARCOAL, SLATE, DARK = "32363b", "454a50", "22262a"
FRAME, SLAB, ROOF = "b6b4ae", "d2d0c9", "8c8b85"
PAVE, TIMBER = pavers("bdb8af"), "6b4c36"
OFFICE_GL, FROST = silvered("859ea1"), silvered("9db3b1")
TOWER_GL = glass("1b2c38")
SHOP_GL = glass("23343e")
RAIL = silvered("536974")
MULLION = metal("4b5258")
# Dark blue-slate daytime tints inside warm() blend with curtain-wall glass by day and glow warm amber at night.
OCCUPIED = (warm("3d515e"), warm("50636e"))
SHOP_WARM = warm("8e7657")
BOLLARD_GLOW = warm("c8b28e")
POOL = water("399eb0")
POND = water("2d4c55")
GREEN = turf("4d6b47")

# Residential tower dimensions (120 m total, 51.2 x 20.0 m)
TW, TD = 51.2, 20.0
BASE_H = 7.6
STEP_H = 3.65
FLOORS = 30
TOP_SLAB = BASE_H + FLOORS * STEP_H  # 117.1 m


def res_occupied(floor, bay, side):
    h = (floor * 13 + bay * 7 + side * 11 + (floor * bay) * 5) % 29
    return h < 5


def residential_tower(m):
    # Solid dark glazed & charcoal structural core rising to 118.6 m + parapet & roof plant to 120 m.
    m.box(0, 0, 0, TW - 0.6, TD - 0.8, BASE_H, DARK, bottom=False)
    m.box(0, 0, BASE_H, TW - 0.4, TD - 0.6, TOP_SLAB - BASE_H, TOWER_GL, top=ROOF, bottom=False)
    # Parapet ring and central rooftop mechanical penthouse to 120.0 m.
    m.box(0, 0, TOP_SLAB, TW - 0.2, TD - 0.4, 1.5, CHARCOAL, top=ROOF)
    m.box(0, 0.2, TOP_SLAB + 1.5, 16.0, 9.2, 1.4, SLATE, top=ROOF)

    # Signature solid dark-charcoal central core spine slicing both broad facades.
    for sy in (-1, 1):
        m.box(0, sy * (TD / 2 - 0.15), 0, 5.8, 0.9, TOP_SLAB + 1.6, DARK, top=CHARCOAL, bottom=False)
        if m.detail:
            m.box(0, sy * (TD / 2 + 0.35), 0, 0.45, 0.35, TOP_SLAB + 1.5, SLATE, bottom=False)

    # Ground lobby entrance facing the courtyard (+Y) and service/parking face (-Y).
    for sy in (-1, 1):
        for side_x in (-1, 1):
            cx = side_x * 14.2
            m.box(cx, sy * (TD / 2 - 0.35), 0.2, 21.0, 0.3, BASE_H - 0.6, SHOP_GL, bottom=False)
            if sy > 0:
                m.box(cx, sy * (TD / 2 - 0.18), 0.35, 7.6, 0.15, 4.2, SHOP_WARM, bottom=False)
                m.light(cx, sy * (TD / 2 + 1.8), 3.4, 8.5, "ffc67c")

    # Broad facades (+Y northeast toward Garza Sada, -Y southwest toward Sierra Madre).
    bays_per_half = 6
    half_w = 22.7
    bw = half_w / bays_per_half
    for s_idx, sy in enumerate((1, -1)):
        y_face = sy * (TD / 2)
        for fl in range(FLOORS + 1):
            z = BASE_H + fl * STEP_H
            if m.detail or fl % 2 == 0 or fl == FLOORS:
                for side_x in (-1, 1):
                    cx = side_x * (2.9 + half_w / 2)
                    m.box(cx, y_face, z - 0.18, half_w + 0.2, 0.55, 0.34, FRAME)

        for side_x in (-1, 1):
            x_start = 2.9 if side_x > 0 else -25.6
            edge_x = 25.4 if side_x > 0 else -25.4
            m.box(edge_x, y_face, BASE_H, 0.55, 0.9, TOP_SLAB - BASE_H + 1.4, SLATE, bottom=False)

            for fl in range(FLOORS):
                z = BASE_H + fl * STEP_H
                for b in range(bays_per_half):
                    bx = x_start + (b + 0.5) * bw
                    gid = b + (6 if side_x > 0 else 0)
                    # Deterministic sparse warm apartment windows (identical in near & far LOD).
                    if res_occupied(fl, gid, s_idx):
                        m.box(bx, y_face - sy * 0.18, z + 0.35, bw - 0.85, 0.14, STEP_H - 0.78,
                              OCCUPIED[(fl + gid) % 2], bottom=False)

                    # Staggered Mondrian concrete L-frames & cantilevered balconies.
                    pattern = (fl * 5 + gid * 3 + s_idx * 7) % 11
                    if m.detail:
                        if pattern in (0, 4, 8):
                            m.box(x_start + b * bw, y_face + sy * 0.18, z, 0.34, 0.78, STEP_H, FRAME)
                        if pattern in (1, 5):
                            m.box(bx, y_face + sy * 0.72, z - 0.16, bw + 0.15, 1.45, 0.32, SLAB)
                            m.box(bx, y_face + sy * 1.38, z + 0.16, bw + 0.05, 0.12, 1.05, RAIL)
                        elif pattern in (2, 7):
                            m.box(bx, y_face + sy * 0.22, z + 0.16, bw - 0.35, 0.1, 1.02, RAIL)
                    else:
                        if fl % 3 == 0 and pattern in (1, 5) and b in (0, 5):
                            m.box(bx, y_face + sy * 0.68, z - 0.16, bw, 1.35, 0.42, SLAB)

    # Narrow end facades (X = -25.6 NW, X = +25.6 SE).
    for sx in (-1, 1):
        x_face = sx * (TW / 2)
        m.box(x_face, 0, BASE_H, 0.5, 4.8, TOP_SLAB - BASE_H + 1.4, CHARCOAL, bottom=False)
        for fl in range(0, FLOORS + 1, 1 if m.detail else 3):
            z = BASE_H + fl * STEP_H
            m.box(x_face, 0, z - 0.18, 0.7, TD, 0.34, FRAME)
        for fl in range(FLOORS):
            z = BASE_H + fl * STEP_H
            for by in (-6.0, 6.0):
                b_idx = 0 if by < 0 else 1
                if res_occupied(fl, b_idx + 14, 2 if sx > 0 else 3):
                    m.box(x_face - sx * 0.14, by, z + 0.4, 0.14, 5.2, STEP_H - 0.9,
                          OCCUPIED[(fl + b_idx) % 2], bottom=False)
                if m.detail and (fl + b_idx + (1 if sx > 0 else 0)) % 5 == 0:
                    m.box(x_face + sx * 0.55, by, z - 0.15, 1.15, 5.6, 0.3, SLAB)
                    m.box(x_face + sx * 1.06, by, z + 0.15, 0.12, 5.5, 1.02, RAIL)


def office_wing_and_pool(m):
    # 9-floor frosted/serigraphed glass office building (X=[-27.6, -8.6], Y=[12.2, 45.6], Z=0..33.4 m)
    # plus elevator/stair neck (X=[-27.6, -18.2], Y=[12.2, 21.8], Z=33.4..38.8 m)
    ox, oy, ow, od = -18.1, 28.9, 19.0, 33.4
    base_h = 8.0
    off_top = 33.4
    off_floors = 7
    fh = (off_top - base_h) / off_floors

    # 2-level retail base with cantilevered pale walkways
    m.box(ox, oy, 0, ow - 1.6, od - 1.2, base_h, SHOP_GL, bottom=False)
    for z in (4.0, 7.8):
        m.box(ox + 0.35, oy, z, ow + 0.9, od + 0.9, 0.36, SLAB)
        if m.detail:
            m.box(ox + ow / 2 + 0.65, oy, z + 0.36, 0.1, od + 0.6, 1.05, RAIL)
            m.box(ox + 0.35, oy + od / 2 + 0.35, z + 0.36, ow + 0.6, 0.1, 1.05, RAIL)
    for j in range(4):
        sy = 16.5 + j * 7.8
        if j in (0, 2, 3):
            m.box(ox + ow / 2 - 0.65, sy, 0.25, 0.16, 5.2, 3.4, SHOP_WARM, bottom=False)
        if j in (1, 3):
            m.box(ox + ow / 2 - 0.65, sy, 4.4, 0.16, 4.8, 3.1, SHOP_WARM, bottom=False)
    m.light(ox + ow / 2 + 1.2, 24.0, 3.5, 9.0, "ffc97e")
    m.light(ox + ow / 2 + 1.2, 39.0, 3.5, 9.0, "ffc97e")

    # 7 frosted/serigraphed glass office levels
    m.box(ox, oy, base_h, ow, od, off_top - base_h, OFFICE_GL, top=SLAB, bottom=False)
    for fl in range(off_floors + 1):
        z = base_h + fl * fh
        m.box(ox, oy, z - 0.14, ow + 0.28, od + 0.28, 0.28, SLAB)
        if fl < off_floors:
            for j in range(4):
                if (fl * 7 + j * 5) % 13 < 2:
                    m.box(ox + ow / 2 + 0.08, 16.5 + j * 8.0, z + 0.35, 0.1, 5.4, fh - 0.75,
                          OCCUPIED[(fl + j) % 2], bottom=False)
                if (fl * 11 + j * 3) % 17 < 2:
                    m.box(ox - ow / 2 - 0.08, 16.5 + j * 8.0, z + 0.35, 0.1, 5.4, fh - 0.75,
                          OCCUPIED[(fl + j) % 2], bottom=False)
            if (fl * 5) % 7 == 2:
                m.box(ox + 2.5, oy + od / 2 + 0.08, z + 0.35, 6.2, 0.1, fh - 0.75, OCCUPIED[0], bottom=False)

    if m.detail:
        for j in range(11):
            my = oy - od / 2 + 1.5 + j * (od - 3.0) / 10
            for sx in (-1, 1):
                m.box(ox + sx * (ow / 2 + 0.06), my, base_h, 0.12, 0.14, off_top - base_h, MULLION)
        for j in range(6):
            mx = ox - ow / 2 + 1.5 + j * (ow - 3.0) / 5
            m.box(mx, oy + od / 2 + 0.06, base_h, 0.14, 0.12, off_top - base_h, MULLION)

    # Taller SW elevator/stair core neck connecting to residential tower
    m.box(-22.8, 17.0, off_top, 9.4, 9.4, 5.4, CHARCOAL, top=ROOF)
    # Rooftop lap pool terrace (30zz3pv6GTY & HalU8JmwUBE)
    m.box(ox, oy + 4.0, off_top, ow - 0.4, od - 9.0, 0.45, SLAB)
    m.box(ox + ow / 2 - 0.35, oy + 4.0, off_top, 0.45, od - 9.2, 1.3, SLATE)
    m.box(ox - ow / 2 + 0.35, oy + 4.0, off_top, 0.45, od - 9.2, 1.3, SLATE)
    m.box(ox, oy + od / 2 - 0.35, off_top, ow - 0.4, 0.45, 1.3, SLATE)
    m.box(ox + 1.2, oy + 5.5, off_top + 0.45, 12.2, 19.6, 0.14, TIMBER)
    m.box(ox + 1.2, oy + 5.5, off_top + 0.59, 6.2, 15.8, 0.08, POOL)
    m.light(ox + 1.2, oy + 5.5, off_top + 1.4, 7.5, "7be2ef")
    if m.detail:
        m.box(ox - 6.2, oy + 5.5, off_top + 0.45, 2.2, 17.5, 0.55, GREEN)


def skybridge_and_se_wing(m):
    # Elevated 2-level frosted channel-glass skybridge spanning the courtyard entry (Z=7.8..16.2 m)
    bx, by, bw, bd = 2.25, 49.2, 22.0, 7.4
    m.box(bx, by, 7.8, bw, bd, 0.45, SLAB)
    m.box(bx, by, 8.25, bw - 0.2, bd - 0.3, 7.6, FROST, top=ROOF)
    m.box(bx, by, 15.85, bw, bd, 0.38, SLAB)
    if m.detail:
        for sy in (-1, 1):
            m.box(bx, by + sy * (bd / 2 - 0.1), 16.23, bw - 0.4, 0.1, 1.05, RAIL)
            for j in range(13):
                fx = bx - bw / 2 + 0.8 + j * (bw - 1.6) / 12
                m.box(fx, by + sy * (bd / 2 - 0.05), 8.25, 0.12, 0.14, 7.6, MULLION)
        m.box(bx, by, 12.0, bw + 0.15, bd + 0.15, 0.24, SLAB)

    # Southeastern dark-clad commercial wing (X=[13.0, 30.6], Y=[18.4, 53.6], Z=0..23.8 m)
    sx, sy, sw, sd = 21.8, 36.0, 17.6, 35.2
    base_h = 8.0
    top_h = 23.8
    m.box(sx, sy, 0, sw - 1.6, sd - 1.4, base_h, SHOP_GL, bottom=False)
    for z in (4.0, 7.8):
        m.box(sx - 0.35, sy, z, sw + 0.9, sd + 0.9, 0.36, SLAB)
        if m.detail:
            m.box(sx - sw / 2 - 0.65, sy, z + 0.36, 0.1, sd + 0.5, 1.05, RAIL)
            m.box(sx - 0.35, sy + sd / 2 + 0.35, z + 0.36, sw + 0.5, 0.1, 1.05, RAIL)
    for j in range(4):
        py = 22.5 + j * 8.2
        if j in (0, 1, 3):
            m.box(sx - sw / 2 + 0.65, py, 0.25, 0.16, 5.2, 3.4, SHOP_WARM, bottom=False)
        if j in (1, 2):
            m.box(sx - sw / 2 + 0.65, py, 4.4, 0.16, 4.8, 3.1, SHOP_WARM, bottom=False)
    m.light(sx - sw / 2 - 1.2, 27.0, 3.5, 8.5, "ffc97e")
    m.light(sx - sw / 2 - 1.2, 42.0, 3.5, 8.5, "ffc97e")

    # Upper dark matte anthracite panel box (Z=8.0..23.8 m) with tall vertical recessed glass slots
    m.box(sx, sy, base_h, sw, sd, top_h - base_h, CHARCOAL, top=ROOF, bottom=False)
    m.box(sx, sy, top_h, sw + 0.2, sd + 0.2, 0.55, SLATE, top=ROOF)
    for j in range(5):
        wy = 22.5 + j * 6.8
        gw = 2.6 if j % 2 == 0 else 1.8
        m.box(sx - sw / 2 - 0.08, wy, base_h + 1.4, 0.14, gw, top_h - base_h - 2.4, OFFICE_GL, bottom=False)
        m.box(sx + sw / 2 + 0.08, wy, base_h + 1.4, 0.14, gw, top_h - base_h - 2.4, OFFICE_GL, bottom=False)
        if j in (1, 3):
            m.box(sx - sw / 2 - 0.12, wy, base_h + 6.0, 0.1, gw - 0.4, 3.2, OCCUPIED[j % 2], bottom=False)
    for gx in (16.5, 21.8, 27.0):
        m.box(gx, sy + sd / 2 + 0.08, base_h + 1.4, 2.4, 0.14, top_h - base_h - 2.4, OFFICE_GL, bottom=False)


def courtyard(m):
    # Flat stone plaza deck spanning the open central courtyard and street entry (under 15 cm high).
    m.box(2.2, 31.8, 0, 22.8, 44.0, 0.12, PAVE, bottom=False)
    # Linear cobblestone reflecting pool framed by warm timber boardwalk seating (p-micropolis-01.webp).
    m.box(2.2, 30.5, 0.12, 4.4, 27.0, 0.24, TIMBER)
    m.box(2.2, 30.5, 0.36, 2.1, 24.4, 0.06, POND)
    # Illuminated cylindrical plaza bollards + lush courtyard trees.
    for j in range(4):
        py = 19.5 + j * 7.6
        for sx in (-1, 1):
            if m.detail:
                m.column(2.2 + sx * 3.1, py, 0.12, 0.14, 3.2, DARK, 6)
                m.column(2.2 + sx * 3.1, py, 2.1, 0.16, 1.0, BOLLARD_GLOW, 6)
        if j in (0, 2):
            m.light(2.2, py, 2.4, 7.5, "ffd18c")
    for tx, ty, th in ((-3.5, 22.0, 6.2), (7.8, 26.5, 5.8), (-3.5, 36.0, 6.5), (7.8, 40.5, 5.5)):
        if m.detail:
            m.box(tx, ty, 0.12, 2.4, 2.4, 0.48, CHARCOAL, top=GREEN)
        m.tree(tx, ty, 0.55, th, "live oak")


def build(m):
    courtyard(m)
    residential_tower(m)
    office_wing_and_pool(m)
    skybridge_and_se_wing(m)
