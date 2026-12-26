"""Barrio W · Vidal Arquitectos, Centro, Monterrey, Nuevo León."""
from math import cos, pi, sin
from art import brick, circle, glass, metal, pavers, silvered, turf, warm, water


PLACE = dict(
    name='Barrio W',
    at=[-100.311385, 25.674635],
    angle=-7.0,
    group='building',
    view=[2.0, -2.0, 48.0, 17.6, 58, -42],
    detail=125,
    replace=[[[-16.8, -44.0], [22.1, -44.0], [22.1, 18.8], [23.6, 18.8],
              [23.6, 39.8], [-8.6, 39.8], [-8.6, -6.0], [-16.8, -6.0]]],
    lot={'ground': [[-17.4, -44.6], [22.5, -44.6], [22.5, 18.2], [24.0, 18.2],
                    [24.0, 40.4], [-9.2, 40.4], [-9.2, -5.2], [-17.4, -5.2]],
         'surface': 'plaza'},
    anchor=[-6.0, -25.5, 110.5],
)


# Palette from Vidal Arquitectos & BNAMX photography:
# raw pale-grey architectural concrete, warm terracotta-brown exposed brick,
# charcoal-black perforated parking screen, dark bronze-grey glazing.
CONCRETE, PALE, ROOF_C = "c5c2ba", "d8d5ce", "95928a"
BRICK, BRICK_D = brick("8c5d41"), brick("734b33")
CHARCOAL, DARK_SCREEN = "23262a", metal("2c3035")
STEEL, CANOPY_WOOD = metal("363b40"), "9c7c5c"
GLAZING = glass("1b2731")
RAIL = silvered("4b5c68")
PAVE = pavers("b6b1a8")
GREEN = turf("4d7045")
POOL = water("30a6c4")
OCCUPIED = (warm("4b5d68"), warm("5d6e74"))
SHOP_GLOW = warm("7e6a50")


def is_lit(fl, bay, salt):
    return (fl * 11 + bay * 7 + salt * 13 + fl * bay * 3) % 27 < 5


def podium_and_plaza(m):
    # South commercial + dark-screened parking podium under Torre W & pool deck
    # X=[-16.5, +21.8], Y=[-43.6, -7.0], Z=0..18.5 m
    # Double-height covered public plaza carved at SW corner (Washington frontage)
    m.box(-6.0, -25.0, 6.2, 21.0, 37.2, 12.3, CONCRETE, top=PAVE, bottom=False)
    m.box(-6.0, -23.0, 0.0, 20.6, 31.2, 6.2, BRICK_D, bottom=False)
    # Recessed double-height Washington retail storefronts behind plaza
    m.box(-6.0, -38.7, 0.2, 18.0, 0.2, 5.4, GLAZING, bottom=False)
    m.box(-7.5, -38.8, 0.4, 9.5, 0.16, 4.2, SHOP_GLOW, bottom=False)
    m.light(-6.0, -40.8, 3.8, 10.5, "ffd088")

    # Sculptural V-branched dark steel tree-column supporting the SW Washington plaza soffit!
    base_pt = (-12.5, -41.6, 0.0)
    for top_pt in ((-15.2, -42.4, 6.3), (-9.6, -42.4, 6.3), (-12.5, -39.2, 6.3)):
        m.beam(base_pt, top_pt, 0.36, STEEL, n=6)
    if m.detail:
        m.box(-12.5, -41.6, 0.0, 3.2, 2.8, 0.55, CONCRETE, top=GREEN)

    # Eastern pool-terrace podium block: X=[+4.5, +21.8], Y=[-42.8, -7.2], Z=0..18.5 m
    px, py, pw, pd = 13.15, -25.0, 17.3, 35.6
    m.box(px, py, 0.0, pw, pd, 18.5, DARK_SCREEN, top=PAVE, bottom=False)
    # Horizontal concrete parking slab ribbons wrapping east & south podium
    for lv in range(1, 5):
        z = 4.2 + lv * 3.35
        m.box(px, py - pd / 2 - 0.08, z, pw + 0.2, 0.22, 0.34, PALE)
        m.box(px + pw / 2 + 0.08, py, z, 0.22, pd + 0.2, 0.34, PALE)
    # Ground-floor commercial glazing along Washington (-Y)
    m.box(px, py - pd / 2 - 0.1, 0.2, pw - 2.4, 0.16, 4.0, GLAZING, bottom=False)
    m.box(px - 2.0, py - pd / 2 - 0.14, 0.4, 7.5, 0.12, 3.3, SHOP_GLOW, bottom=False)
    m.light(px - 2.0, py - pd / 2 - 1.2, 3.0, 9.0, "ffcc82")

    # Elevated turquoise pool & pergola lounge deck on top of eastern podium (Z=18.5 m)!
    m.box(13.8, -14.5, 18.5, 11.2, 11.6, 0.22, PALE)
    m.box(13.8, -14.5, 18.72, 6.6, 8.8, 0.08, POOL)
    m.light(13.8, -14.5, 19.8, 8.0, "5fd8ef")
    # Pergola cabanas & landscaped planters south of pool
    m.box(13.2, -31.0, 18.5, 11.8, 18.0, 0.2, PAVE)
    for k in range(3):
        cy = -24.0 - k * 5.6
        m.box(13.0, cy, 21.3, 8.8, 3.8, 0.18, CANOPY_WOOD)
        if m.detail:
            for dx in (-4.0, 4.0):
                for dy in (-1.6, 1.6):
                    m.box(13.0 + dx, cy + dy, 18.5, 0.18, 0.18, 2.8, STEEL)
    # Perimeter glass railing & green planter strip on pool deck
    m.box(21.4, -25.0, 18.5, 0.8, 34.8, 0.55, CONCRETE, top=GREEN)
    m.box(13.15, -42.5, 18.5, 17.0, 0.14, 1.15, RAIL)
    m.box(21.7, -25.0, 18.5, 0.14, 35.4, 1.15, RAIL)
    m.light(13.0, -30.0, 20.6, 9.5, "ffd898")

    # Central connecting parking podium between Torre W & Torre A: X=[-7.8, +21.8], Y=[-7.2, +19.5], Z=0..15.2 m
    mx, my, mw, md = 7.0, 6.15, 29.6, 26.7
    m.box(mx, my, 0.0, mw, md, 15.2, CONCRETE, top=PAVE, bottom=False)
    for lv in range(1, 4):
        z = 3.2 + lv * 3.25
        m.box(mx + mw / 2 + 0.06, my, z, 0.16, md - 2.0, 1.85, CHARCOAL, bottom=False)
        m.box(mx - mw / 2 - 0.06, my, z, 0.16, md - 2.0, 1.85, CHARCOAL, bottom=False)
    # North terrace deck in front of Torre A (Z=15.2 m) with timber lounge canopy
    m.box(8.5, 13.5, 15.2, 22.0, 10.5, 0.2, PAVE)
    m.box(8.5, 14.5, 18.0, 18.0, 5.2, 0.22, CANOPY_WOOD)
    m.box(21.4, 6.15, 15.2, 0.7, 25.0, 0.5, CONCRETE, top=GREEN)
    m.light(8.5, 13.5, 17.5, 8.5, "ffd696")

    # North tower base under Torre A: X=[-8.2, +23.2], Y=[+19.5, +39.2], Z=0..15.2 m
    m.box(7.5, 29.35, 0.0, 31.4, 19.7, 15.2, CONCRETE, top=ROOF_C, bottom=False)
    for lv in range(1, 4):
        z = 3.2 + lv * 3.25
        m.box(7.5, 39.26, z, 28.0, 0.16, 1.85, CHARCOAL, bottom=False)
        m.box(23.26, 29.35, z, 0.16, 16.0, 1.85, CHARCOAL, bottom=False)
    m.box(7.5, 39.28, 0.2, 24.0, 0.16, 3.6, GLAZING, bottom=False)
    m.light(7.5, 40.6, 2.8, 8.0, "ffce86")


def torre_w(m):
    # South Tower (Torre W): N-S slab, X=[-15.8, +4.2] (20.0 m), Y=[-43.2, -7.6] (35.6 m)
    # 25 residential floors above 18.5 m podium -> Z=18.5..106.0 m + rooftop pergola to 110.5 m
    tx, ty, tw, td = -5.8, -25.4, 20.0, 35.6
    z0 = 18.5
    floors = 25
    step = 3.50
    top = z0 + floors * step  # 106.0 m

    # Dark glazed core volume
    m.box(tx, ty, z0, tw - 0.6, td - 0.6, top - z0, GLAZING, top=ROOF_C, bottom=False)

    # Broad East (+X = +4.2) and West (-X = -15.8) facades:
    # Vertical exposed-brick strips alternating with recessed glass balconies & raw concrete piers!
    bays = 6
    by_w = (td - 4.4) / bays
    y_start = ty - td / 2 + 2.2
    for s_idx, sx in enumerate((-1, 1)):
        xf = tx + sx * (tw / 2)
        # Bold raw concrete corner vertical piers
        m.box(xf, ty - td / 2 + 1.1, z0, 0.65, 2.2, top - z0, CONCRETE, bottom=False)
        m.box(xf, ty + td / 2 - 1.1, z0, 0.65, 2.2, top - z0, CONCRETE, bottom=False)
        # Central concrete spine pier
        m.box(xf, ty, z0, 0.55, 1.6, top - z0, CONCRETE, bottom=False)
        # Horizontal raw-concrete slab ribbons (every floor in near, every 3rd in far)
        for fl in range(floors + 1):
            z = z0 + fl * step
            if m.detail or fl % 3 == 0 or fl == floors:
                m.box(xf, ty, z - 0.14, 0.58, td + 0.15, 0.28, PALE if fl % 5 == 0 else CONCRETE)
        # Alternating exposed-brick piers & apartment windows
        for b in range(bays):
            cy = y_start + (b + 0.5) * by_w
            m.box(xf + sx * 0.04, cy - by_w * 0.25, z0, 0.34, by_w * 0.42, top - z0,
                  BRICK if (b + s_idx) % 2 == 0 else BRICK_D, bottom=False)
            for fl in range(floors):
                if is_lit(fl, b, s_idx + 1):
                    z = z0 + fl * step
                    m.box(xf + sx * 0.12, cy + by_w * 0.18, z + 0.3, 0.1, by_w * 0.38, step - 0.65,
                          OCCUPIED[(fl + b) % 2], bottom=False)

    # Signature cantilevered/staggered dark glass & concrete corner modules on East (+X) face (barrio_w_1.jpg!)
    for (y_c, y_l, z_a, z_b) in (
        (-36.5, 10.5, z0 + 16 * step, z0 + 23 * step),
        (-24.0, 11.5, z0 + 8 * step, z0 + 16 * step),
        (-13.5, 9.5, z0 + 1 * step, z0 + 9 * step),
        (-13.5, 8.5, z0 + 22 * step, top),
    ):
        m.box(tx + tw / 2 + 0.7, y_c, z_a, 1.5, y_l, z_b - z_a, GLAZING, top=CONCRETE, bottom=True)
        m.box(tx + tw / 2 + 1.45, y_c - y_l / 2 + 0.2, z_a, 0.22, 0.42, z_b - z_a, CONCRETE, bottom=False)
        m.box(tx + tw / 2 + 1.45, y_c + y_l / 2 - 0.2, z_a, 0.22, 0.42, z_b - z_a, CONCRETE, bottom=False)

    # Narrow South (-Y = -43.2, Washington face) and North (+Y = -7.6) facades:
    # Thick vertical raw-concrete framing walls with recessed brick & glazed central slot
    for s_idx, sy in enumerate((-1, 1)):
        yf = ty + sy * (td / 2)
        m.box(tx - tw / 2 + 2.4, yf, z0, 4.8, 0.65, top - z0, CONCRETE, bottom=False)
        m.box(tx + tw / 2 - 2.4, yf, z0, 4.8, 0.65, top - z0, CONCRETE, bottom=False)
        # Central brick strip & windows
        m.box(tx, yf + sy * 0.04, z0, 4.6, 0.34, top - z0, BRICK, bottom=False)
        for fl in range(0, floors + 1, 1 if m.detail else 3):
            z = z0 + fl * step
            m.box(tx, yf, z - 0.14, tw + 0.1, 0.56, 0.28, CONCRETE)
        for fl in range(floors):
            if is_lit(fl, 3, s_idx + 5):
                z = z0 + fl * step
                m.box(tx - 4.4, yf + sy * 0.12, z + 0.35, 3.0, 0.1, step - 0.7, OCCUPIED[fl % 2], bottom=False)

    # Iconic open raw-concrete rooftop pergola beam frame (Z=106.0..110.5 m, barrio_w_3.jpg!)
    perg_h = 4.5
    for xf in (tx - tw / 2 + 0.55, tx + tw / 2 - 0.55):
        m.box(xf, ty, top + perg_h - 0.75, 1.1, td, 0.75, PALE)
        for ky in range(5):
            py_c = ty - td / 2 + 0.6 + ky * (td - 1.2) / 4
            m.box(xf, py_c, top, 1.1, 1.1, perg_h - 0.75, CONCRETE, bottom=False)
    for ky in range(5):
        py_c = ty - td / 2 + 0.6 + ky * (td - 1.2) / 4
        m.box(tx, py_c, top + perg_h - 0.75, tw, 0.9, 0.75, PALE)
    # Recessed rooftop mechanical core & warm terrace glow
    m.box(tx, ty + 2.0, top, 11.5, 18.0, 3.2, CONCRETE, top=ROOF_C, bottom=False)
    m.light(tx, ty - 10.0, top + 2.4, 9.5, "ffd89a")


def torre_a(m):
    # North Tower (Torre A): E-W slab, X=[-8.0, +23.2] (31.2 m), Y=[+19.6, +39.0] (19.4 m)
    # 22 residential floors above 15.2 m base -> Z=15.2..92.2 m + slanted 3-oculi roof canopy to 98.2 m
    tx, ty, tw, td = 7.6, 29.3, 31.2, 19.4
    z0 = 15.2
    floors = 22
    step = 3.50
    top = z0 + floors * step  # 92.2 m

    # Dark glazed core
    m.box(tx, ty, z0, tw - 0.6, td - 0.6, top - z0, GLAZING, top=ROOF_C, bottom=False)

    # Broad South (-Y = +19.6) and North (+Y = +39.0) facades:
    # Rhythmic vertical stripes of warm terracotta brick & dark vertical window slots framed by concrete outer piers!
    bays = 7
    bx_w = (tw - 5.2) / bays
    x_start = tx - tw / 2 + 2.6
    for s_idx, sy in enumerate((-1, 1)):
        yf = ty + sy * (td / 2)
        m.box(tx - tw / 2 + 1.3, yf, z0, 2.6, 0.65, top - z0, CONCRETE, bottom=False)
        m.box(tx + tw / 2 - 1.3, yf, z0, 2.6, 0.65, top - z0, CONCRETE, bottom=False)
        for fl in range(floors + 1):
            z = z0 + fl * step
            if m.detail or fl % 3 == 0 or fl == floors:
                m.box(tx, yf, z - 0.13, tw + 0.15, 0.54, 0.26, CONCRETE)
        for b in range(bays):
            cx = x_start + (b + 0.5) * bx_w
            m.box(cx - bx_w * 0.22, yf + sy * 0.05, z0, bx_w * 0.48, 0.36, top - z0,
                  BRICK if b % 2 == 0 else BRICK_D, bottom=False)
            for fl in range(floors):
                if is_lit(fl, b, s_idx + 11):
                    z = z0 + fl * step
                    m.box(cx + bx_w * 0.22, yf + sy * 0.12, z + 0.3, bx_w * 0.36, 0.1, step - 0.65,
                          OCCUPIED[(fl + b) % 2], bottom=False)

    # Narrow West (-X = -8.0) and East (+X = +23.2) end walls: crisp concrete frames & brick accents
    for s_idx, sx in enumerate((-1, 1)):
        xf = tx + sx * (tw / 2)
        m.box(xf, ty - td / 2 + 1.6, z0, 0.65, 3.2, top - z0, CONCRETE, bottom=False)
        m.box(xf, ty + td / 2 - 1.6, z0, 0.65, 3.2, top - z0, CONCRETE, bottom=False)
        m.box(xf + sx * 0.04, ty, z0, 0.34, 4.4, top - z0, BRICK, bottom=False)
        for fl in range(0, floors + 1, 1 if m.detail else 3):
            m.box(xf, ty, z0 + fl * step - 0.13, 0.54, td + 0.1, 0.26, CONCRETE)

    # Iconic angled concrete roof crown with THREE CIRCULAR OCULI (barrio_w_3.jpg!)
    # Raised concrete perimeter frame rising slightly higher on the south-west corner (Z=92.2..97.6 m)
    crown_z = top + 5.2
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(tx + sx * (tw / 2 - 1.0), ty + sy * (td / 2 - 1.0), top, 2.0, 2.0, 5.2, CONCRETE, bottom=False)
    m.box(tx, ty + td / 2 - 0.5, top, tw, 1.0, 4.6, CONCRETE, bottom=False)
    # Perforated concrete roof slab with 3 circular oculi cutouts!
    outer = [
        (tx - tw / 2 + 0.6, ty - td / 2 + 0.6),
        (tx + tw / 2 - 0.6, ty - td / 2 + 0.6),
        (tx + tw / 2 - 0.6, ty + td / 2 - 0.6),
        (tx - tw / 2 + 0.6, ty + td / 2 - 0.6),
    ]
    holes = [circle(tx + ox, ty, 3.2, 12)[::-1] for ox in (-8.2, 0.0, 8.2)]
    m.cap(outer, crown_z, PALE, holes=holes)
    m.cap(outer[::-1], crown_z - 0.55, CONCRETE, holes=[h[::-1] for h in holes])
    m.sides(outer, crown_z - 0.55, outer, crown_z, CONCRETE)
    # Mechanical penthouse tucked under north side + warm rooftop amenity glow
    m.box(tx, ty + 3.2, top, 14.0, 8.5, 3.4, CONCRETE, top=ROOF_C, bottom=False)
    m.light(tx, ty - 2.0, top + 2.6, 9.0, "ffd89a")


def build(m):
    podium_and_plaza(m)
    torre_w(m)
    torre_a(m)
